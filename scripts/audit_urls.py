"""Read-only HTTP audit. No cookies, credentials, scripts or response-body storage."""
import argparse, csv, datetime, ipaddress, json, socket, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def public_url(url):
    p=urllib.parse.urlsplit(url)
    if p.scheme not in ("http","https") or not p.hostname or p.username or p.password or p.port not in (None,80,443):
        raise ValueError("URL outside audit policy")
    if p.hostname.endswith((".local",".internal",".localhost")) or p.hostname.lower()=="localhost":
        raise ValueError("Nonpublic hostname")
    for address in socket.getaddrinfo(p.hostname,p.port or (443 if p.scheme=="https" else 80),type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(address[4][0]).is_global:
            raise ValueError("Nonpublic network")
    return url

class PublicRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections=5
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        public_url(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def classify(code):
    if 200<=code<300:return "HTTP 2xx"
    if code in (404,410):return "HTTP "+str(code)+" — confirmar"
    if code in (401,403,429):return "Acesso restrito / inconclusivo"
    return "HTTP "+str(code)+" — inconclusivo"

def check(url):
    ts=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    out={"date":ts,"status":"Inconclusivo"}
    try:
        public_url(url)
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),PublicRedirect())
        for method in ("HEAD","GET"):
            req=urllib.request.Request(url,method=method,headers={"User-Agent":"CyberKnowledgeHub-LinkAudit/4.0 (public link availability)","Accept":"*/*"})
            try:
                with opener.open(req,timeout=9) as response:
                    code=response.status;out.update(status=classify(code),code=code,redirected=response.geturl()!=url)
                    return url,out
            except urllib.error.HTTPError as e:
                if method=="HEAD" and e.code in (400,403,404,405,410,501):
                    e.close();continue
                out.update(status=classify(e.code),code=e.code);e.close();return url,out
    except (ValueError,OverflowError):
        out["status"]="Excluído por política de segurança"
    except (TimeoutError,socket.timeout):
        out["status"]="Timeout — inconclusivo"
    except (urllib.error.URLError,OSError):
        out["status"]="Falha de conexão — inconclusivo"
    return url,out

def audit(output,workers):
    with (ROOT/"catalogo"/"indice-recursos.csv").open(encoding="utf-8-sig",newline="") as fh:
        urls=list(dict.fromkeys(r["URL"] for r in csv.DictReader(fh)))
    results={}
    with ThreadPoolExecutor(max_workers=max(1,min(workers,12))) as pool:
        tasks=[pool.submit(check,u) for u in urls]
        for i,f in enumerate(as_completed(tasks),1):
            u,item=f.result();results[u]=item
            if i%100==0:print(f"{i}/{len(urls)}",flush=True)
    output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps({"results":results},ensure_ascii=False),encoding="utf-8")
    print(f"Audited {len(results)} URLs. Technical availability only.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",default="audit/results.json");p.add_argument("--workers",type=int,default=10);a=p.parse_args();audit(a.out,a.workers)
