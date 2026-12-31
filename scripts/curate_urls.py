"""Curadoria técnica por URL, sem executar JavaScript nem guardar HTML.

Idioma declarado em HTML é idioma da página, não necessariamente do recurso.
Somente metadados estruturados de uma entidade inequivocamente identificada
permitem propor idioma/custo do conteúdo; não substituem revisão editorial.
"""
import csv, datetime, http.client, ipaddress, json, re, socket, ssl, threading, time, urllib.parse
from collections import defaultdict, deque
from contextlib import contextmanager, nullcontext
from email.utils import parsedate_to_datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from audit_urls import classify, ROOT

LIMIT=384*1024
LANGS={"pt":"Português","en":"Inglês","es":"Espanhol","fr":"Francês","de":"Alemão","it":"Italiano","ja":"Japonês","zh":"Chinês","ru":"Russo","ar":"Árabe","ko":"Coreano","nl":"Holandês","hi":"Hindi","tr":"Turco","pl":"Polonês"}
TYPES={"Course","LearningResource","SoftwareApplication","VideoObject","Book","PodcastEpisode"}
RETRY_CODES={301,302,400,404,405,410,500,502,503,504,520,530}

def language(value):
    if isinstance(value,list):
        langs=list(dict.fromkeys(filter(None,map(language,value))))
        return "Multilíngue ("+", ".join(langs)+")" if len(langs)>1 else (langs[0] if langs else None)
    if isinstance(value,dict):value=value.get("alternateName") or value.get("name")
    if not isinstance(value,str):return None
    v=value.strip().lower().replace("_","-")
    if v.split("-")[0] in LANGS:return LANGS[v.split("-")[0]]
    return next((name for name in LANGS.values() if v==name.lower()),None)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang=None;self.jsonld=[];self.buf=None
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=="html":self.lang=language(attrs.get("lang"))
        if tag=="script" and (attrs.get("type") or "").lower()=="application/ld+json":self.buf=[]
    def handle_data(self,data):
        if self.buf is not None:self.buf.append(data)
    def handle_endtag(self,tag):
        if tag=="script" and self.buf is not None:
            try:self.jsonld.append(json.loads("".join(self.buf)))
            except (ValueError,RecursionError):pass
            self.buf=None

def entities(obj,depth=0):
    if depth>8:return []
    if isinstance(obj,list):return [x for child in obj[:100] for x in entities(child,depth+1)]
    if not isinstance(obj,dict):return []
    t=obj.get("@type",[]);t=[t] if isinstance(t,str) else t
    found=[obj] if isinstance(t,list) and any(isinstance(s,str) and s.rsplit("/",1)[-1] in TYPES for s in t) else []
    for key in ("@graph","mainEntity"):found+=entities(obj.get(key),depth+1)
    return found

def metadata(html,header=""):
    parser=Page();parser.feed(html)
    out={"pageLanguage":parser.lang or language(header),"contentLanguage":None,"declaredCost":None}
    found=entities(parser.jsonld)
    if len(found)!=1:return out
    item=found[0];out["contentLanguage"]=language(item.get("inLanguage"))
    free=item.get("isAccessibleForFree")
    if free is True or free=="true":out["declaredCost"]="Gratuito (metadado do recurso; verificar condições)"
    elif free is False or free=="false":out["declaredCost"]="Acesso não livre declarado (consultar condições)"
    return out

def target(url):
    p=urllib.parse.urlsplit(url)
    if p.scheme not in ("http","https") or not p.hostname or p.username or p.password or p.port not in (None,80,443) or p.hostname.lower()=="localhost" or p.hostname.lower().endswith((".local",".internal",".localhost")):
        raise ValueError("URL fora da política")
    port=p.port or (443 if p.scheme=="https" else 80)
    addresses=socket.getaddrinfo(p.hostname,port,type=socket.SOCK_STREAM)
    if not addresses or any(not ipaddress.ip_address(a[4][0]).is_global for a in addresses):raise ValueError("Rede não pública")
    return p,port,addresses[0][4][0]

class PinnedHTTP(http.client.HTTPConnection):
    def __init__(self,host,port,ip,secure):
        # HTTPConnection otherwise serializes HTTPS authority as host:443.
        # Match the URL scheme so canonical-host redirects do not loop.
        self.default_port=443 if secure else 80
        super().__init__(host,port,timeout=8);self.ip=ip;self.secure=secure
    def connect(self):
        self.sock=socket.create_connection((self.ip,self.port),timeout=self.timeout)
        if self.secure:
            try:
                context=ssl.create_default_context()
                context.minimum_version=ssl.TLSVersion.TLSv1_2
                self.sock=context.wrap_socket(self.sock,server_hostname=self.host)
            except BaseException:self.sock.close();raise

class HostGate:
    """Serialize each host and defer its remaining requests after a rate limit."""
    def __init__(self,min_interval=0.25):
        self.locks=defaultdict(threading.Lock);self.blocked=set();self.last={};self.resume_after={}
        self.min_interval=min_interval
    @contextmanager
    def slot(self,host):
        with self.locks[host]:
            if host in self.blocked:
                yield False
                return
            delay=self.min_interval-(time.monotonic()-self.last.get(host,0))
            if delay>0:time.sleep(delay)
            self.last[host]=time.monotonic()
            yield True

def retry_deadline(value,observed):
    try:
        if value and str(value).strip().isdigit():return observed+datetime.timedelta(seconds=int(value))
        if value:
            parsed=parsedate_to_datetime(str(value))
            return parsed.replace(tzinfo=datetime.timezone.utc) if parsed.tzinfo is None else parsed
    except (ValueError,TypeError,OverflowError):pass
    return observed+datetime.timedelta(minutes=15)

def restore_limits(gate,previous,urls,now=None):
    now=now or datetime.datetime.now(datetime.timezone.utc)
    records=previous.get("results",{}) if isinstance(previous,dict) else {}
    if not isinstance(records,dict):return
    current_urls=set(urls)
    for url,record in records.items():
        if not isinstance(record,dict) or not isinstance(url,str):continue
        try:
            if url not in current_urls:continue
            host=record.get("rateLimitHost") or urllib.parse.urlsplit(url).hostname
            if not isinstance(host,str) or not host:continue
            if record.get("resumeAfter"):
                deadline=datetime.datetime.fromisoformat(record["resumeAfter"])
            elif record.get("code")==429:
                observed=datetime.datetime.fromisoformat(record["date"])
                deadline=retry_deadline(record.get("retryAfter"),observed)
            else:continue
            if deadline.tzinfo is None:deadline=deadline.replace(tzinfo=datetime.timezone.utc)
            if deadline>now:
                gate.blocked.add(host)
                gate.resume_after[host]=max(deadline,gate.resume_after.get(host,deadline))
        except (ValueError,TypeError,KeyError,OverflowError):continue

def observe(url,gate=None):
    ts=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    out={"date":ts,"status":"Inconclusivo","metadata":{"date":ts,"source":url,"state":"Não foi possível ler a página","pageLanguage":None,"contentLanguage":None,"declaredCost":None}}
    current=url
    try:
        for _ in range(6):
            host=(urllib.parse.urlsplit(current).hostname or "").lower()
            with gate.slot(host) if gate else nullcontext(True) as allowed:
                ts=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
                out["date"]=ts;out["metadata"]["date"]=ts
                if not allowed:
                    out.update(status="Consulta adiada após HTTP 429 no domínio — inconclusivo",deferred=True,rateLimitHost=host)
                    if host in gate.resume_after:out["resumeAfter"]=gate.resume_after[host].isoformat(timespec="seconds")
                    out["metadata"]["state"]="Domínio limitado; nenhuma nova requisição enviada"
                    return out
                p,port,ip=target(current)
                conn=PinnedHTTP(p.hostname,port,ip,p.scheme=="https")
                try:
                    path=urllib.parse.urlunsplit(("","",p.path or "/",p.query,""))
                    conn.request("GET",path,headers={"User-Agent":"CyberKnowledgeHub-Curation/4.1","Accept":"text/html,application/xhtml+xml,*/*;q=0.1","Accept-Encoding":"identity"})
                    response=conn.getresponse();code=response.status
                    if code==429 and gate:
                        gate.blocked.add(host)
                        out["rateLimitHost"]=host
                        if response.getheader("Retry-After"):out["retryAfter"]=response.getheader("Retry-After")
                        gate.resume_after[host]=retry_deadline(response.getheader("Retry-After"),datetime.datetime.now(datetime.timezone.utc))
                        out["resumeAfter"]=gate.resume_after[host].isoformat(timespec="seconds")
                    if code in (301,302,303,307,308) and response.getheader("Location"):
                        current=urllib.parse.urljoin(current,response.getheader("Location"));continue
                    out.update(status=classify(code),code=code,redirected=current!=url)
                    if not 200<=code<300:return out
                    mime=(response.getheader("Content-Type") or "").lower()
                    if "text/html" not in mime and "application/xhtml+xml" not in mime:
                        out["metadata"]["state"]="Recurso não HTML; metadados não verificados";return out
                    if response.getheader("Content-Encoding","identity").lower() not in ("","identity"):
                        out["metadata"]["state"]="Conteúdo comprimido não analisado";return out
                    try:
                        raw=response.read(LIMIT)
                        charset=re.search(r"charset\s*=\s*([a-z0-9_-]+)",mime)
                        html=raw.decode(charset.group(1) if charset else "utf-8",errors="replace")
                        out["metadata"].update(metadata(html,response.getheader("Content-Language","")),state="Página lida; declarações estruturadas quando disponíveis")
                    except (ValueError,LookupError,UnicodeError,RecursionError,OSError,http.client.HTTPException):
                        out["metadata"]["state"]="Conteúdo não analisável dentro dos limites"
                    return out
                finally:conn.close()
        out["status"]="Limite de redirecionamentos — inconclusivo"
    except ssl.SSLError:out["status"]="Falha TLS — inconclusivo"
    except (ValueError,OverflowError):out["status"]="Consulta bloqueada pela política de rede — inconclusivo"
    except (TimeoutError,socket.timeout):out["status"]="Timeout — inconclusivo"
    except (OSError,http.client.HTTPException,UnicodeError):out["status"]="Falha de conexão — inconclusivo"
    return out

def audit_order(urls,previous=None):
    """Rotate previously deferred URLs to the front of each host's queue."""
    records=previous.get("results",{}) if isinstance(previous,dict) else {}
    if not isinstance(records,dict):records={}
    def deferred(url):
        record=records.get(url)
        return isinstance(record,dict) and record.get("deferred") is True
    urls=sorted(dict.fromkeys(urls),key=lambda url:not deferred(url))
    buckets=defaultdict(deque)
    for url in urls:buckets[urllib.parse.urlsplit(url).hostname].append(url)
    order=[]
    while any(buckets.values()):
        for bucket in buckets.values():
            if bucket:order.append(bucket.popleft())
    return order

def audit(output,workers=12,previous_path=None):
    with (ROOT/"catalogo"/"indice-recursos.csv").open(encoding="utf-8-sig",newline="") as f:
        urls=list(dict.fromkeys(row["URL"] for row in csv.DictReader(f)))
    previous={}
    if previous_path and Path(previous_path).is_file():
        try:previous=json.loads(Path(previous_path).read_text(encoding="utf-8"))
        except (OSError,ValueError):print("Previous audit unreadable; use the complete current inventory.",flush=True)
    order=audit_order(urls,previous)
    previous_records=previous.get("results",{}) if isinstance(previous,dict) else {}
    if not isinstance(previous_records,dict):previous_records={}
    prioritized=sum(isinstance(previous_records.get(url),dict) and previous_records[url].get("deferred") is True for url in urls)
    print(f"Retomada: {prioritized} URLs anteriormente adiadas priorizadas; {len(urls)} URLs atuais preservadas.",flush=True)
    results={};gate=HostGate();restore_limits(gate,previous,urls)
    with ThreadPoolExecutor(max_workers=max(1,min(workers,12))) as pool:
        first={pool.submit(observe,u,gate):u for u in order}
        for i,f in enumerate(as_completed(first),1):
            results[first[f]]=f.result()
            if i%100==0:print(f"Curadoria: {i}/{len(urls)}",flush=True)
        retry={pool.submit(observe,u,gate):u for u,r in results.items() if r.get("code") in RETRY_CODES or r["status"].startswith(("Timeout","Falha de conexão","Limite de redirecionamentos"))}
        for f in as_completed(retry):
            u=retry[f];old=results[u];new=f.result()
            new["previousAttempt"]={k:old[k] for k in ("date","status","code") if k in old}
            results[u]=new
    out=Path(output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps({"results":results,"resume":{"prioritizedDeferred":prioritized,"inventorySize":len(urls)}},ensure_ascii=False),encoding="utf-8")
    print(f"Curadoria: {len(results)}/{len(urls)} registros; {len(retry)} retentativas; {sum(r['status']=='HTTP 2xx' for r in results.values())} respostas 2xx; {sum(bool(r.get('deferred')) for r in results.values())} consultas adiadas após 429; {sum(bool(r['metadata']['contentLanguage']) for r in results.values())} idiomas estruturados; {sum(bool(r['metadata']['declaredCost']) for r in results.values())} declarações de custo.",flush=True)

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--out",default="audit/results.json");p.add_argument("--workers",type=int,default=12);p.add_argument("--previous");a=p.parse_args();audit(a.out,a.workers,a.previous)
