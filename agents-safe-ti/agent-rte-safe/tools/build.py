#!/usr/bin/env python3
"""Générateur/validateur d'agent déclaratif M365 Copilot piloté par agent.json.
Usage : python tools/build.py   (depuis le dossier de l'agent ; Python 3 + pillow + jsonschema)"""
import json, shutil, zipfile, sys, re
from pathlib import Path
from PIL import Image, ImageDraw
from jsonschema import validators

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "appPackage"
SCH = ROOT / "_schemas"
CFG = json.load(open(ROOT / "agent.json", encoding="utf-8"))
ZIP_MAIN = f"{CFG['slug']}.zip"
ZIP_VAR = f"{CFG['slug']}-avec-actions.zip"

# ---------------------------------------------------------------- contenu JSON
def instructions():
    return (ROOT / "instructions.md").read_text(encoding="utf-8").strip()

def starters_json():
    out = []
    for t, x, dep in CFG["starters"]:
        o = {"title": t, "text": x}
        if dep: o["depends_on"] = [{"name": "capabilities", "id": dep}]
        out.append(o)
    return out

def capabilities(with_actions=False):
    caps = [json.loads(json.dumps(c)) for c in CFG["capabilities"]]
    if with_actions:
        caps += [{"name": n} for n in CFG["variant_actions"]]
    return caps

def da(with_actions=False):
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json",
        "version": "v1.9", "name": CFG["name"], "description": CFG["desc"],
        "instructions": instructions(), "capabilities": capabilities(with_actions),
        "conversation_starters": starters_json(), "disclaimer": {"text": CFG["disclaimer"]},
        "agent_skills": [{"folder": f"./skills/{p.name}"} for p in sorted((ROOT / "skills").iterdir()) if p.is_dir()],
    }

def manifest():
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.29/MicrosoftTeams.schema.json",
        "manifestVersion": "1.29", "version": "1.0.0", "id": CFG["app_id"],
        "developer": {"name": "Votre organisation", "websiteUrl": "https://www.example.com",
                      "privacyUrl": "https://www.example.com/confidentialite", "termsOfUseUrl": "https://www.example.com/conditions"},
        "name": {"short": CFG["name"], "full": CFG["full_name"]},
        "description": {"short": CFG["short_desc"], "full": CFG["desc"]},
        "icons": {"color": "color.png", "outline": "outline.png"},
        "accentColor": CFG["accent"],
        "copilotAgents": {"declarativeAgents": [{"id": CFG["agent_id"], "file": "declarativeAgent.json"}]},
    }

# ---------------------------------------------------------------- icônes
def _hex(h, a=255): h = h.lstrip("#"); return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)

def icons():
    ic = CFG["icon"]; bg = _hex(ic["bg"]); fg = _hex(ic["fg"]); hi = _hex(ic["hi"])
    S = 192 * 4; u = S / 192
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, S-1, S-1], radius=S//5, fill=bg)
    grad = Image.new("RGBA", (S, S), (0,0,0,0)); gd = ImageDraw.Draw(grad)
    for y in range(S): gd.line([(0,y),(S,y)], fill=(255,255,255,int(60*(1-y/S))))
    mask = Image.new("L", (S, S), 0); ImageDraw.Draw(mask).rounded_rectangle([0,0,S-1,S-1], radius=S//5, fill=255)
    im = Image.composite(Image.alpha_composite(im, grad), im, mask); d = ImageDraw.Draw(im)
    kind = ic["kind"]
    if kind == "cycle":      # boucle d'itération (flèches circulaires) + crochet
        box = [38*u, 38*u, 154*u, 154*u]
        d.arc(box, start=200, end=340, fill=fg, width=int(14*u))
        d.arc(box, start=20, end=160, fill=fg, width=int(14*u))
        for (cx, cy, pts) in [(150, 96, [(132,70),(160,70),(146,92)]), (42, 96, [(60,122),(32,122),(46,100)])]:
            d.polygon([(x*u, y*u) for x, y in pts], fill=hi)
        d.line([(76*u,98*u),(92*u,114*u),(118*u,82*u)], fill=hi, width=int(11*u), joint="curve")
    elif kind == "train":    # avant de train + rails
        d.rounded_rectangle([54*u, 40*u, 138*u, 128*u], radius=18*u, fill=fg)
        d.rounded_rectangle([66*u, 54*u, 126*u, 90*u], radius=8*u, fill=bg)
        for x in (82, 110): d.ellipse([(x-6)*u, 102*u, (x+6)*u, 114*u], fill=hi)
        d.rectangle([60*u, 128*u, 132*u, 136*u], fill=fg)
        for x in (44, 66, 88, 110, 132, 148): d.rectangle([x*u, 150*u, (x+10)*u, 156*u], fill=fg)
        d.rectangle([34*u, 142*u, 158*u, 147*u], fill=hi)
    elif kind == "backlog":  # backlog : barres empilées + étoile de priorité
        for i, (w, c) in enumerate([(104, hi), (88, fg), (72, fg), (56, fg)]):
            y = 44 + i*26
            d.rounded_rectangle([36*u, y*u, (36+w)*u, (y+16)*u], radius=8*u, fill=c)
        cx, cy, r = 146*u, 54*u, 20*u
        import math
        pts = []
        for k in range(10):
            ang = math.pi/2 + k*math.pi/5; rr = r if k % 2 == 0 else r*0.45
            pts.append((cx + rr*math.cos(ang), cy - rr*math.sin(ang)))
        d.polygon(pts, fill=hi)
    im.resize((192,192), Image.LANCZOS).save(APP / "color.png", optimize=True)
    # contour 32x32 : blanc sur transparent
    S2 = 256; k = S2/32; w = int(2*k)
    o = Image.new("RGBA", (S2,S2), (0,0,0,0)); d = ImageDraw.Draw(o); W = (255,255,255,255)
    if kind == "cycle":
        d.arc([5*k,5*k,27*k,27*k], 200, 340, fill=W, width=w); d.arc([5*k,5*k,27*k,27*k], 20, 160, fill=W, width=w)
        d.line([(12*k,16*k),(15*k,19*k),(20*k,13*k)], fill=W, width=w, joint="curve")
    elif kind == "train":
        d.rounded_rectangle([9*k,5*k,23*k,22*k], radius=3*k, outline=W, width=w)
        d.line([(9*k,13*k),(23*k,13*k)], fill=W, width=w)
        d.line([(5*k,27*k),(27*k,27*k)], fill=W, width=w); d.line([(11*k,22*k),(11*k,27*k)], fill=W, width=w); d.line([(21*k,22*k),(21*k,27*k)], fill=W, width=w)
    elif kind == "backlog":
        for i, wd in enumerate([18, 15, 12]):
            y = (7 + i*7)*k; d.line([(5*k,y),((5+wd)*k,y)], fill=W, width=w)
        d.line([(24*k,5*k),(24*k,12*k)], fill=W, width=w); d.line([(20.5*k,8.5*k),(27.5*k,8.5*k)], fill=W, width=w)
    o.resize((32,32), Image.LANCZOS).save(APP / "outline.png", optimize=True)

# ---------------------------------------------------------------- fichiers
def write(path, obj): path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def zip_dir(src: Path, dst: Path):
    if dst.exists(): dst.unlink()
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file(): z.write(f, f.relative_to(src).as_posix())

# ---------------------------------------------------------------- documents générés
def sub(tpl, **kw):
    for k, v in kw.items(): tpl = tpl.replace(f"@@{k}@@", str(v))
    return tpl

def starters_md():
    L = ["# Suggestions de démarrage (conversation starters)", "",
         f"Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **{len(CFG['starters'])}**.", "",
         "Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).",
         "Manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).", "",
         "| # | Titre | Message | Dépend de |", "|---|-------|---------|-----------|"]
    for i, (t, x, dep) in enumerate(CFG["starters"], 1): L.append(f"| {i} | {t} | {x} | {dep or '—'} |")
    L += ["", "Les crochets `[...]` sont à remplacer par l'utilisateur avant l'envoi.",
          "« Dépend de » : le starter n'est affiché que si la capacité est présente dans l'agent."]
    return "\n".join(L) + "\n"

def skills_table():
    rows = ["| Skill | Rôle |", "|---|---|"]
    for p in sorted((ROOT / "skills").iterdir()):
        if p.is_dir():
            t = (p / "SKILL.md").read_text(encoding="utf-8")
            m = re.search(r"^description:\s*(.*)$", t, re.M)
            first = m.group(1).split(".")[0] if m else ""
            rows.append(f"| `{p.name}` | {first} |")
    return "\n".join(rows)

KNOW = open(Path(__file__).with_name("tpl_knowledge.md"), encoding="utf-8").read() if (Path(__file__).with_name("tpl_knowledge.md")).exists() else None
GUIDE = open(Path(__file__).with_name("tpl_guide.md"), encoding="utf-8").read() if (Path(__file__).with_name("tpl_guide.md")).exists() else None

def docs():
    n_inst = len(instructions())
    common = dict(NAME=CFG["name"], ROLE=CFG["role_label"], SLUG=CFG["slug"], N_INST=f"{n_inst:,}".replace(",", " "),
                  N_START=len(CFG["starters"]), N_SKILLS=len([p for p in (ROOT/'skills').iterdir() if p.is_dir()]),
                  FOLDER=CFG["folder"], ZIP=ZIP_MAIN, ZIPVAR=ZIP_VAR, SHAREPOINT_TREE=CFG["sharepoint_tree"],
                  SOURCE_USAGE_ROWS="\n".join(f"| {a} | {b} |" for a, b in CFG["source_usage"]),
                  TESTS="\n".join(f"| {i} | {t} | {r} |" for i, (t, r) in enumerate(CFG["tests"], 1)),
                  CUSTOM="\n".join(f"- **{a}** : {b}" for a, b in CFG["custom"]),
                  SKILLS_TABLE=skills_table(), VARIANT_NOTE=CFG["variant_note"], STUDIO_NOTE=CFG["studio_note"],
                  SCOPE_NOTE=CFG["scope_note"], DESC_SHORT=CFG["short_desc"])
    if KNOW: (ROOT / "knowledge.md").write_text(sub(KNOW, **common), encoding="utf-8")
    if GUIDE: (ROOT / "GUIDE-INSTALLATION.md").write_text(sub(GUIDE, **common), encoding="utf-8")
    (ROOT / "conversation-starters.md").write_text(starters_md(), encoding="utf-8")
    readme = f"""# Agent « {CFG['name']} » (Microsoft 365 Copilot / Copilot Studio)

{CFG['desc']}

Agent déclaratif en français, prêt à importer, pour une organisation TI qui construit des API (SAFe 6.0). Commencer par **GUIDE-INSTALLATION.md**.

| Fichier / dossier | Rôle |
|---|---|
| `instructions.md` | Instructions à coller ({common['N_INST']} caractères, limite 8 000) |
| `skills/` | {common['N_SKILLS']} skills (dossier + SKILL.md + modèles) : source |
| `skills-zips/` | Un .zip par skill pour Agent Builder (SKILL.md à la racine du zip) |
| `conversation-starters.md` | {common['N_START']} suggestions de démarrage (limite 12) |
| `knowledge.md` | Sources à connecter, connecteurs Jira / Azure DevOps / Confluence, licences |
| `appPackage/` | Paquet d'application : manifest.json, declarativeAgent.json, icônes, skills |
| `{ZIP_MAIN}` | Paquet à téléverser (administrateur, Teams, Agents Toolkit) |
| `variantes/` | Variante avec `{'` et `'.join(CFG['variant_actions'])}` |
| `agent.json` | Configuration source (noms, capacités, suggestions) lue par le script |
| `tools/build.py` | Régénère le paquet et le valide (schémas officiels + contrôle strict) |
| `_schemas/` | Schémas JSON officiels pour la validation hors ligne |

## Skills
{skills_table()}
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")

# ---------------------------------------------------------------- validation
CAP_KEYS = {"WebSearch":{"name","sites"},"OneDriveAndSharePoint":{"name","items_by_sharepoint_ids","items_by_url"},"GraphConnectors":{"name","connections"},"GraphicArt":{"name"},"CodeInterpreter":{"name"},"Dataverse":{"name","knowledge_sources"},"TeamsMessages":{"name","urls"},"Email":{"name","shared_mailbox","group_mailboxes","folders"},"EmailActions":{"name"},"People":{"name","include_related_content"},"ScenarioModels":{"name","models"},"Meetings":{"name","items_by_id"},"MeetingActions":{"name"},"Fabric":{"name"},"EmbeddedKnowledge":{"name","files"}}
ROOT_KEYS = {"$schema","version","id","name","description","instructions","capabilities","conversation_starters","actions","agent_skills","behavior_overrides","disclaimer","sensitivity_label","editorial_answers","worker_agents","user_overrides"}

def validate():
    errs = []
    load = lambda n: json.load(open(SCH / n, encoding="utf-8"))
    def chk(obj, schema, label):
        cls = validators.validator_for(schema); es = sorted(cls(schema).iter_errors(obj), key=lambda e: list(e.path))
        for e in es: errs.append(f"{label}: {list(e.path)} {e.message[:200]}")
        print(f"[{'OK' if not es else 'ERREUR'}] {label}")
    chk(json.load(open(APP/"manifest.json", encoding="utf-8")), load("teams_v1.29.json"), "manifest.json vs Teams v1.29")
    chk(json.load(open(APP/"declarativeAgent.json", encoding="utf-8")), load("copilot_declarative-agent_v1.9_schema.json"), "declarativeAgent.json vs DA v1.9")
    var = ROOT/"variantes"/"declarativeAgent.avec-actions.json"
    chk(json.load(open(var, encoding="utf-8")), load("copilot_declarative-agent_v1.9_schema.json"), "variante avec actions vs DA v1.9")
    for label, path in (("declarativeAgent.json", APP/"declarativeAgent.json"), ("variante", var)):
        dd = json.load(open(path, encoding="utf-8"))
        bad = set(dd) - ROOT_KEYS
        if bad: errs.append(f"{label}: clés racine inconnues {bad}")
        seen = []
        for c in dd["capabilities"]:
            if c["name"] not in CAP_KEYS: errs.append(f"{label}: capacité inconnue {c['name']}")
            elif set(c) - CAP_KEYS[c["name"]]: errs.append(f"{label}: clés inconnues dans {c['name']}")
            seen.append(c["name"])
        if len(seen) != len(set(seen)): errs.append(f"{label}: capacité en double")
        for st in dd["conversation_starters"]:
            if set(st) - {"title","text","depends_on"}: errs.append(f"{label}: clé inconnue dans starter")
            for dep in st.get("depends_on", []):
                if dep["id"] not in seen: errs.append(f"{label}: depends_on {dep['id']} absent")
        print(f"[OK] contrôle strict des clés: {label}")
    d = json.load(open(APP/"declarativeAgent.json", encoding="utf-8"))
    n = len(d["instructions"]); print(f"instructions: {n} caractères (max 8000)")
    if n > 8000: errs.append("instructions > 8000")
    if len(d["description"]) > 1000: errs.append("description > 1000")
    if not (7 <= len(d["agent_skills"]) <= 8): errs.append(f"nombre de skills hors 7-8 : {len(d['agent_skills'])}")
    if len(d["conversation_starters"]) > 12: errs.append("starters > 12")
    titles = [s["title"] for s in d["conversation_starters"]]
    if len(set(titles)) != len(titles): errs.append("titres de starters non uniques")
    m = json.load(open(APP/"manifest.json", encoding="utf-8"))
    if len(m["name"]["short"]) > 30 or len(m["description"]["short"]) > 80: errs.append("name/description short trop long")
    total = 0
    for s in d["agent_skills"]:
        folder = APP / s["folder"]; md = folder / "SKILL.md"
        if not md.exists(): errs.append(f"SKILL.md manquant: {folder}"); continue
        txt = md.read_text(encoding="utf-8"); mm = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
        if not mm: errs.append(f"front matter invalide: {folder}"); continue
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", mm.group(1), re.M)); nm, ds = fm.get("name",""), fm.get("description","")
        if nm != folder.name: errs.append(f"name != dossier: {nm}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm) or len(nm) > 64: errs.append(f"name invalide: {nm}")
        if not 1 <= len(ds) <= 1024: errs.append(f"description hors limites ({len(ds)}): {nm}")
        if len(mm.group(2)) >= 20000: errs.append(f"SKILL.md >= 20000: {nm}")
        files = [f for f in folder.rglob("*") if f.is_file()]; total += len(files)
        depth = max(len(f.relative_to(folder).parts) for f in files)
        if depth > 3: errs.append(f"profondeur > 3: {nm}")
        # chaque fichier référencé existe
        for ref in re.findall(r"`(references/[^`]+)`", txt):
            if not (folder / ref).exists(): errs.append(f"référence manquante dans {nm}: {ref}")
        print(f"  skill {nm}: desc {len(ds)} car., corps {len(mm.group(2))} car., {len(files)} fichiers, profondeur {depth}")
    print(f"fichiers de skills: {total} (max 350)")
    if total > 350: errs.append("> 350 fichiers")
    size = (ROOT / ZIP_MAIN).stat().st_size; print(f"{ZIP_MAIN}: {size/1024:.1f} Ko (max 10 Mo)")
    for f, sz in (("color.png",(192,192)),("outline.png",(32,32))):
        im = Image.open(APP/f); print(f"  {f}: {im.size} {im.mode}")
        if im.size != sz: errs.append(f"taille icône {f}")
    with zipfile.ZipFile(ROOT / ZIP_MAIN) as z:
        names = z.namelist(); assert all(x in names for x in ("manifest.json","declarativeAgent.json","color.png","outline.png"))
        assert not any(".." in x or "\\" in x for x in names)
    for p in sorted((ROOT/"skills-zips").glob("*.zip")):
        with zipfile.ZipFile(p) as z:
            if "SKILL.md" not in z.namelist(): errs.append(f"SKILL.md pas à la racine: {p.name}")
    # cohérence : les skills nommés dans les instructions existent
    ins = instructions()
    for s in d["agent_skills"]:
        nm = Path(s["folder"]).name
        if nm not in ins: errs.append(f"skill non cité dans les instructions: {nm}")
    return errs

def main():
    APP.mkdir(exist_ok=True)
    dst = APP / "skills"
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(ROOT / "skills", dst)
    icons()
    write(APP/"manifest.json", manifest()); write(APP/"declarativeAgent.json", da(False))
    (ROOT/"variantes").mkdir(exist_ok=True); write(ROOT/"variantes"/"declarativeAgent.avec-actions.json", da(True))
    docs()
    zip_dir(APP, ROOT/ZIP_MAIN)
    tmp = ROOT/"tools"/"_tmp_variante"
    if tmp.exists(): shutil.rmtree(tmp)
    shutil.copytree(APP, tmp); shutil.copy(ROOT/"variantes"/"declarativeAgent.avec-actions.json", tmp/"declarativeAgent.json")
    zip_dir(tmp, ROOT/"variantes"/ZIP_VAR); shutil.rmtree(tmp)
    zdir = ROOT/"skills-zips"; zdir.mkdir(exist_ok=True)
    for p in sorted((ROOT/"skills").iterdir()):
        if p.is_dir(): zip_dir(p, zdir/f"{p.name}.zip")
    errs = validate()
    if errs:
        print("\nERREURS:"); [print(" -", e) for e in errs]; sys.exit(1)
    print("\nTout est valide.")

if __name__ == "__main__": main()
