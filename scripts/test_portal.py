import csv, datetime, json, re, ssl, tempfile, unittest
from unittest.mock import Mock, patch
from urllib.parse import urlsplit
from xml.etree import ElementTree
from pathlib import Path
from build_portal import build, ROOT, safe_url, review_flags
from audit_urls import classify, public_url
from curate_urls import metadata, target, PinnedHTTP, HostGate, observe, audit_order, retry_deadline, restore_limits

class TestPortal(unittest.TestCase):
    def test_redirected_rate_limit_restores_the_responding_host(self):
        origin="https://origin.example/resource"
        redirect=Mock(status=302)
        redirect.getheader.side_effect=lambda name,default=None:"https://limited.example/check" if name=="Location" else default
        limited=Mock(status=429)
        limited.getheader.side_effect=lambda name,default=None:"120" if name=="Retry-After" else default
        connection=Mock();connection.getresponse.side_effect=[redirect,limited]
        with patch("curate_urls.target",side_effect=lambda url:(urlsplit(url),443,"93.184.216.34")),patch("curate_urls.PinnedHTTP",return_value=connection):
            result=observe(origin,HostGate(min_interval=0))
        self.assertEqual(result["rateLimitHost"],"limited.example")
        restored=HostGate(min_interval=0)
        deadline=datetime.datetime.fromisoformat(result["resumeAfter"])
        restore_limits(restored,{"results":{origin:result}},[origin],deadline-datetime.timedelta(seconds=30))
        self.assertIn("limited.example",restored.blocked)
        self.assertNotIn("origin.example",restored.blocked)
        with patch("curate_urls.target") as dns:
            deferred=observe("https://limited.example/another",restored)
        dns.assert_not_called()
        self.assertEqual(deferred["rateLimitHost"],"limited.example")
        self.assertTrue(deferred["deferred"])
    def test_cooldown_survives_audit_runs_and_expires(self):
        observed=datetime.datetime(2026,1,1,tzinfo=datetime.timezone.utc)
        url="https://example.com/limited"
        previous={"results":{url:{"code":429,"date":observed.isoformat(),"retryAfter":"120"}}}
        gate=HostGate(min_interval=0)
        restore_limits(gate,previous,[url],observed+datetime.timedelta(seconds=30))
        with patch("curate_urls.target") as dns:
            result=observe(url,gate)
        dns.assert_not_called()
        self.assertTrue(result["deferred"])
        deadline=observed+datetime.timedelta(seconds=120)
        self.assertEqual(datetime.datetime.fromisoformat(result["resumeAfter"]),deadline)
        carried={"results":{url:result}}
        fresh=HostGate(min_interval=0)
        restore_limits(fresh,carried,[url],observed+datetime.timedelta(seconds=121))
        self.assertNotIn("example.com",fresh.blocked)
        self.assertEqual(retry_deadline("Thu, 01 Jan 2026 00:02:00 GMT",observed),deadline)
        self.assertEqual(retry_deadline(None,observed),observed+datetime.timedelta(minutes=15))
    def test_resume_rotates_deferred_without_dropping_or_reusing_other_urls(self):
        urls=["https://a.example/checked","https://a.example/deferred","https://b.example/new"]
        previous={"results":{urls[1]:{"deferred":True},"https://removed.example/":{"deferred":True}}}
        order=audit_order(urls,previous)
        self.assertEqual(set(order),set(urls))
        self.assertEqual(len(order),len(urls))
        self.assertLess(order.index(urls[1]),order.index(urls[0]))
        self.assertEqual(order[:2],[urls[1],urls[2]])
        self.assertEqual(set(audit_order(urls,{"results":[]})),set(urls))
        self.assertEqual(set(audit_order(urls,{"results":{urls[0]:None}})),set(urls))
    def test_certificate_failure_is_not_a_resource_exclusion(self):
        with patch("curate_urls.target",return_value=(urlsplit("https://example.com/"),443,"93.184.216.34")),patch("curate_urls.PinnedHTTP",side_effect=ssl.SSLCertVerificationError("invalid certificate")):
            result=observe("https://example.com/")
        self.assertEqual(result["status"],"Falha TLS — inconclusivo")
        self.assertNotIn("code",result)
    def test_audit_summary_distinguishes_deferred_requests_from_read_pages(self):
        with (ROOT/"catalogo"/"indice-recursos.csv").open(encoding="utf-8-sig",newline="") as file:
            urls=[row["URL"] for row in csv.DictReader(file)][:2]
        with tempfile.TemporaryDirectory() as tmp:
            audit=Path(tmp)/"audit.json"
            audit.write_text(json.dumps({"results":{urls[0]:{"status":"Consulta adiada após HTTP 429 no domínio — inconclusivo","deferred":True},urls[1]:{"status":"HTTP 2xx","metadata":{"state":"Página lida; declarações estruturadas quando disponíveis"}}}}),encoding="utf-8")
            data=build(Path(tmp)/"site",audit)
        self.assertEqual(len(data["resources"]),3176)
        self.assertTrue(next(r for r in data["resources"] if r["url"]==urls[0])["audit"]["deferred"])
        self.assertIn("incluindo 1 consultas adiadas",data["auditMessage"])
        self.assertIn("Páginas lidas para metadados: 1 de 3176",data["auditMessage"])
    def test_rate_limit_defers_same_host_without_hiding_other_hosts(self):
        limited=Mock(status=429)
        limited.getheader.side_effect=lambda name,default=None:"120" if name=="Retry-After" else default
        success=Mock(status=200)
        success.getheader.side_effect=lambda name,default=None:"application/octet-stream" if name=="Content-Type" else default
        connection=Mock();connection.getresponse.side_effect=[limited,success]
        gate=HostGate(min_interval=0)
        with patch("curate_urls.target",side_effect=lambda url:(urlsplit(url),443,"93.184.216.34")) as dns,patch("curate_urls.PinnedHTTP",return_value=connection) as transport:
            first=observe("https://example.com/first",gate)
            deferred=observe("https://example.com/second",gate)
            other=observe("https://other.example/",gate)
        self.assertEqual(first["code"],429)
        self.assertEqual(first["retryAfter"],"120")
        self.assertTrue(deferred["deferred"])
        self.assertNotIn("code",deferred)
        self.assertIn("inconclusivo",deferred["status"])
        self.assertEqual(other["code"],200)
        self.assertEqual(dns.call_count,2)
        self.assertEqual(transport.call_count,2)
    def test_audit_host_header_matches_url_authority(self):
        class CaptureSocket:
            def __init__(self):self.data=b""
            def sendall(self,data):self.data+=data
        for secure,port,authority in ((True,443,"example.com"),(False,80,"example.com"),(True,80,"example.com:80"),(False,443,"example.com:443")):
            with self.subTest(secure=secure,port=port):
                connection=PinnedHTTP("example.com",port,"93.184.216.34",secure)
                capture=CaptureSocket();connection.sock=capture
                connection.request("GET","/")
                headers=capture.data.decode("ascii").split("\r\n")
                self.assertIn("Host: "+authority,headers)
                self.assertEqual(sum(h.startswith("Host:") for h in headers),1)
    def test_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            data=build(tmp)
            with (ROOT/"catalogo"/"indice-recursos.csv").open(encoding="utf-8-sig",newline="") as file:
                expected=list(csv.DictReader(file))
            self.assertEqual(len(data["resources"]),len(expected))
            self.assertEqual(len({r["url"] for r in data["resources"]}),len(expected))
            self.assertGreaterEqual(len(data["modules"]),29)
            required={"biblioteca-visual","trilha-iniciantes","oportunidades-temporais","cti-avancado","osint-por-tarefa","cloud-cenarios-defensivos","comunidades-participacao","prompts-aplicados","appsec-progressao","engenharia-appsec","adversary-awareness","api-security","mobile-security","palestras-conferencias","mapa-funcoes-cyber","pesquisa-responsavel","estante-tecnica"}
            self.assertTrue(required.issubset({m["id"] for m in data["modules"]}))
            self.assertTrue(all((ROOT/"assets"/f"hub-{module_id}.svg").exists() for module_id in required))
            self.assertTrue(all((ROOT/"catalogo"/f"{module_id}.md").exists() for module_id in required))
            self.assertTrue(all("audit" not in r for r in data["resources"]))
            self.assertEqual(len(json.loads((Path(tmp)/"data.json").read_text(encoding="utf-8"))["resources"]),len(expected))
            self.assertTrue((Path(tmp)/"index.html").exists())
            self.assertTrue(all(r["language"] and r["cost"] and r["level"] for r in data["resources"]))
            with (Path(tmp)/"cyber-hub-recursos.csv").open(encoding="utf-8-sig",newline="") as f:
                export=list(csv.DictReader(f))
            self.assertEqual(len(export),len(expected))
            self.assertEqual({r["url"] for r in export},{r["URL"] for r in expected})
            self.assertEqual(len(json.loads((Path(tmp)/"cyber-hub-recursos.json").read_text(encoding="utf-8"))),len(expected))
            with (Path(tmp)/"curadoria-pendente.csv").open(encoding="utf-8-sig",newline="") as f:
                pending=list(csv.DictReader(f))
            self.assertEqual({r["url"] for r in pending},{r["url"] for r in data["resources"] if review_flags(r)})
            self.assertEqual(len(pending),len({r["url"] for r in pending}))
    def test_review_flags(self):
        r=dict(language="Inglês (título)",cost="A confirmar",status="Revisão necessária",audit={"status":"HTTP 404 — confirmar"})
        self.assertEqual(set(review_flags(r)),{"idioma","custo","evidência editorial","HTTP inconclusivo","destino"})
        r=dict(language="Inglês (documentação consultada)",cost="Consulta pública",status="Fonte consultada",audit={"status":"HTTP 2xx"},evidence={"source":"https://example.org"})
        self.assertEqual(review_flags(r),[])
        r["status"]="Destino em revisão: finalidade original não confirmada"
        self.assertEqual(review_flags(r),["destino"])
    def test_metadata(self):
        m=metadata('<html lang="en"><script type="application/ld+json">{"@type":"Course","inLanguage":"pt-BR","isAccessibleForFree":true}</script></html>')
        self.assertEqual(m["pageLanguage"],"Inglês")
        self.assertEqual(m["contentLanguage"],"Português")
        self.assertTrue(m["declaredCost"].startswith("Gratuito"))
        self.assertIsNone(metadata('<html lang="en">Free!</html>')["declaredCost"])
        self.assertIsNone(metadata('<html lang="en">Free!</html>')["contentLanguage"])
        self.assertIsNone(metadata('<script type="application/ld+json">[{"@type":"Course","inLanguage":"pt"},{"@type":"Course","inLanguage":"en"}]</script>')["contentLanguage"])
        with self.assertRaises(ValueError):target("http://127.0.0.1/")
    def test_url_policy(self):
        self.assertFalse(safe_url("javascript:alert(1)"))
        self.assertFalse(safe_url("https://user:secret@example.com"))
        with self.assertRaises(ValueError):public_url("http://127.0.0.1/")
        with self.assertRaises(ValueError):public_url("http://localhost/")
    def test_status(self):
        self.assertEqual(classify(200),"HTTP 2xx")
        self.assertIn("inconclusivo",classify(403))
        self.assertIn("confirmar",classify(404))
    def test_hub5_assets_and_navigation(self):
        required={"biblioteca-visual","trilha-iniciantes","oportunidades-temporais","cti-avancado","osint-por-tarefa","cloud-cenarios-defensivos","comunidades-participacao","prompts-aplicados","appsec-progressao","engenharia-appsec","adversary-awareness","api-security","mobile-security","palestras-conferencias","mapa-funcoes-cyber","pesquisa-responsavel","estante-tecnica"}
        for module_id in required:
            ElementTree.parse(ROOT/"assets"/f"hub-{module_id}.svg")
            page=ROOT/"catalogo"/f"{module_id}.md"
            text=page.read_text(encoding="utf-8")
            for href in re.findall(r"\[[^]]+\]\(([^)]+)\)",text):
                if "://" not in href and not href.startswith("#"):
                    self.assertTrue((page.parent/href).resolve().exists(),f"Broken local link in {page.name}: {href}")
    def test_cover_grids_use_two_visual_cards_per_row(self):
        for path in (ROOT/"README.md",ROOT/"catalogo"/"README.md"):
            text=path.read_text(encoding="utf-8")
            rows=[line for line in text.splitlines() if line.startswith("|") and "hub-" in line]
            self.assertTrue(rows,f"Cover grid not found in {path}")
            self.assertTrue(all(row.count("![")==2 for row in rows),f"Text-only cell in cover grid: {path}")
            self.assertNotIn("5 novas centrais com modelos reutilizáveis",text)
            self.assertNotIn("11 áreas, progresso e fontes legais",text)
            self.assertNotIn("Código, ameaças, esteira, cultura e maturidade**",text)
if __name__=="__main__":unittest.main()
