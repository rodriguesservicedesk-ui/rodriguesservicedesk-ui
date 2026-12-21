"""Build a static, self-contained site from the versioned catalogue. No network."""
import argparse, csv, json, re, shutil
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/"catalogo"

def read_json(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default

def safe_url(url):
    try:
        p=urlsplit(url)
        return p.scheme in ("http","https") and p.hostname and not p.username and not p.password
    except ValueError:
        return False

def clean(text):
    return re.sub(r"\s+", " ", text).strip().replace("**","")

def descriptions():
    out={}
    # Existing source lines supply descriptions where available. Do not invent
    # a description for rows whose source has none.
    for path in sorted(CAT.glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("- [") and "](" in line and ") — " in line:
                label, sep, rest=line.partition("](")
                url, sep, desc=rest.partition(") — ")
                if sep and safe_url(url):
                    out[url]=clean(desc.split(" · ")[0])
    return out

def build(output, audit_path=None):
    output=Path(output)
    output.mkdir(parents=True,exist_ok=True)
    for name in ("index.html","style.css","app.js"):
        shutil.copy2(ROOT/"portal"/name,output/name)
    (output/"assets").mkdir(exist_ok=True)
    shutil.copy2(ROOT/"assets"/"cyber-hub-cover.png",output/"assets"/"cyber-hub-cover.png")
    for pic in (ROOT/"assets").glob("hub-*.svg"):
        shutil.copy2(pic,output/"assets"/pic.name)
    modules=read_json(CAT/"hub-modules.json",[])
    opportunities=read_json(CAT/"oportunidades.json",[])
    evidence=read_json(CAT/"evidencias-v4.json",{})
    audit=read_json(Path(audit_path),{}) if audit_path else {}
    desc=descriptions()
    for m in modules:
        for r in m["resources"]:
            desc[r["url"]]=r["description"]
    result=[]; seen=set()
    with (CAT/"indice-recursos.csv").open(encoding="utf-8-sig",newline="") as fh:
        reader=csv.DictReader(fh)
        for row in reader:
            url=row["URL"]
            if not safe_url(url):
                raise ValueError("Unsafe or malformed URL in index: "+repr(url))
            if url in seen: raise ValueError("Duplicate URL: "+url)
            seen.add(url)
            item=dict(title=row["Recurso"],url=url,description=desc.get(url,""),module=row["Módulo"],category=row["Categoria"],level=row["Nível sugerido"],language=row["Idioma (evidência)"],cost=row["Custo (escopo/evidência)"],status=row["Situação"],editorialDate=row["Data da triagem"])
            if url in evidence: item["evidence"]=evidence[url]
            if url in audit.get("results",{}):
                item["audit"]=audit["results"][url]
                meta=item["audit"].get("metadata",{})
                if meta:
                    item["metadata"]=meta
                    if item["language"]=="A confirmar" and meta.get("contentLanguage"):
                        item["language"]=meta["contentLanguage"]+" (metadado declarado; revisão editorial pendente)"
                    if item["cost"]=="A confirmar" and meta.get("declaredCost"):
                        item["cost"]=meta["declaredCost"]+"; confirmar escopo e acesso"
            result.append(item)
    for m in modules:
        if not re.fullmatch(r"[a-z0-9-]+",m["id"]):raise ValueError("Invalid module ID")
        if not (CAT/(m["id"]+".md")).exists():raise ValueError("Missing module file")
        if not (output/"assets"/("hub-"+m["id"]+".svg")).exists():raise ValueError("Missing cover")
        for r in m["resources"]:
            if r["url"] not in seen:raise ValueError("Unindexed module resource: "+r["url"])
    checked=sum(1 for x in result if "audit" in x)
    result.sort(key=lambda r:r["title"].casefold())
    message=f"Auditoria HTTP desta compilação: {checked} de {len(result)} recursos. Curadoria técnica de metadados: {sum(bool(r.get('metadata')) for r in result)} de {len(result)}. Dados declarados, quando disponíveis, não equivalem à validação editorial do conteúdo, idioma ou preço."
    data=dict(resources=result,modules=modules,opportunities=opportunities,auditMessage=message)
    (output/"data.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    # Downloads completos estáticos, mesmo quando Blob é bloqueado pelo navegador.
    fields=["title","url","description","module","category","level","language","cost","status","editorialDate","httpStatus","httpDate","curationDate","pageLanguage","contentLanguage","declaredCost","curationState","evidence"]
    def sanitized(value):
        value=str(value if value is not None else "")
        return "'"+value if re.match(r"^\s*[=+\-@\t\r]",value) else value
    with (output/"cyber-hub-recursos.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for r in result:
            a=r.get("audit",{});m=r.get("metadata",{});e=r.get("evidence",{})
            values={**r,"httpStatus":a.get("status"),"httpDate":a.get("date"),"curationDate":m.get("date"),"pageLanguage":m.get("pageLanguage"),"contentLanguage":m.get("contentLanguage"),"declaredCost":m.get("declaredCost"),"curationState":m.get("state"),"evidence":e.get("source")}
            writer.writerow({k:sanitized(values.get(k)) for k in fields})
    (output/"cyber-hub-recursos.json").write_text(json.dumps(result,ensure_ascii=False),encoding="utf-8")
    (output/".nojekyll").touch()
    print(f"Built {len(result)} resources, {len(modules)} specialist modules and {len(opportunities)} opportunities; {checked} HTTP observations.")
    return data

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",default="_site")
    parser.add_argument("--audit",default=None)
    args=parser.parse_args()
    build(args.out,args.audit)
