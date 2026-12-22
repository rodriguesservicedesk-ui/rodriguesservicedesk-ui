import csv, json, re, tempfile, unittest
from xml.etree import ElementTree
from pathlib import Path
from build_portal import build, ROOT, safe_url, review_flags
from audit_urls import classify, public_url
from curate_urls import metadata, target

class TestPortal(unittest.TestCase):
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
