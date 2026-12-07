#!/usr/bin/env python3
"""Génère appPackage/, conversation-starters.md, icônes, zips, et valide le tout."""
import json, shutil, zipfile, os, sys, uuid, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from jsonschema import Draft7Validator, Draft202012Validator, validators

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "appPackage"
SCH = ROOT / "_schemas"
APP_ID = "3f6c2c1e-8b6d-4a53-9c1a-7d2e5f0a9b41"  # GUID fixe de l'app (à régénérer si vous publiez plusieurs copies)

STARTERS = [
 ("Briefing du jour", "Prépare mon briefing d'aujourd'hui : agenda, courriels prioritaires et actions en retard.", None),
 ("Trier mes courriels", "Trie mes courriels reçus depuis hier et indique ce qui est urgent, à déléguer ou à planifier.", "Email"),
 ("Préparer une réunion", "Prépare ma prochaine réunion : participants, contexte, documents à lire et questions à poser.", None),
 ("Trouver un créneau", "Propose trois créneaux pour une réunion d'une heure cette semaine avec [nom].", None),
 ("Compte rendu", "Fais le compte rendu de ma dernière réunion Teams avec les décisions et les actions.", None),
 ("Relances", "Quelles actions sont en retard ou en attente d'une réponse ? Prépare les brouillons de relance.", None),
 ("Préparer un déplacement", "Prépare un déplacement à [ville] du [date] au [date] : options de vols, hôtels, itinéraire et budget.", "WebSearch"),
 ("Brouillon de réponse", "Rédige un brouillon de réponse au dernier courriel de [nom].", "Email"),
 ("Note de service", "Rédige une note de service sur [sujet] destinée à [public].", None),
 ("Conseil d'administration", "Prépare l'ordre du jour et la trousse de documents du prochain conseil d'administration.", None),
]

NAME = "Assistante de direction"
SHORT_DESC = "Agenda, courriels, réunions, voyages et suivis : votre adjointe de direction."
DESC = ("Assistante de direction : l'adjointe numérique qui prépare votre agenda, trie et rédige des brouillons de courriels, "
        "produit comptes rendus et suivis d'actions, organise les déplacements, livre le briefing du matin, rédige notes de service "
        "et prépare les conseils d'administration. Elle propose, vous validez : aucun envoi sans votre accord.")
DISCLAIMER = "Les réponses sont des suggestions à valider. Aucun courriel ni aucune invitation n'est envoyé sans votre accord."

def instructions():
    return (ROOT / "instructions.md").read_text(encoding="utf-8").strip()

def starters_json():
    out = []
    for t, x, dep in STARTERS:
        o = {"title": t, "text": x}
        if dep:
            o["depends_on"] = [{"name": "capabilities", "id": dep}]
        out.append(o)
    return out

def capabilities(with_actions=False):
    caps = [
        {"name": "OneDriveAndSharePoint"},
        {"name": "Email"},
        {"name": "TeamsMessages"},
        {"name": "Meetings"},
        {"name": "People", "include_related_content": True},
        {"name": "WebSearch"},
        {"name": "CodeInterpreter"},
    ]
    if with_actions:
        caps += [{"name": "EmailActions"}, {"name": "MeetingActions"}]
    return caps

def da(with_actions=False):
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.9/schema.json",
        "version": "v1.9",
        "name": NAME,
        "description": DESC,
        "instructions": instructions(),
        "capabilities": capabilities(with_actions),
        "conversation_starters": starters_json(),
        "disclaimer": {"text": DISCLAIMER},
        "agent_skills": [{"folder": f"./skills/{p.name}"} for p in sorted((ROOT / "skills").iterdir()) if p.is_dir()],
    }

def manifest():
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.29/MicrosoftTeams.schema.json",
        "manifestVersion": "1.29",
        "version": "1.0.0",
        "id": APP_ID,
        "developer": {
            "name": "Votre organisation",
            "websiteUrl": "https://www.example.com",
            "privacyUrl": "https://www.example.com/confidentialite",
            "termsOfUseUrl": "https://www.example.com/conditions",
        },
        "name": {"short": NAME, "full": "Assistante de direction pour Microsoft 365 Copilot"},
        "description": {"short": SHORT_DESC, "full": DESC},
        "icons": {"color": "color.png", "outline": "outline.png"},
        "accentColor": "#1F4E79",
        "copilotAgents": {"declarativeAgents": [{"id": "assistanteDirection", "file": "declarativeAgent.json"}]},
    }

def icons():
    # color 192x192 : carré arrondi bleu, calendrier blanc + crochet
    S = 192 * 4
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill=(31, 78, 121, 255))
    # dégradé léger
    grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        a = int(70 * (1 - y / S))
        gd.line([(0, y), (S, y)], fill=(255, 255, 255, a))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill=255)
    im = Image.composite(Image.alpha_composite(im, grad), im, mask)
    d = ImageDraw.Draw(im)
    u = S / 192
    # calendrier
    x0, y0, x1, y1 = 40 * u, 52 * u, 152 * u, 150 * u
    d.rounded_rectangle([x0, y0, x1, y1], radius=12 * u, fill=(255, 255, 255, 255))
    d.rounded_rectangle([x0, y0, x1, y0 + 24 * u], radius=12 * u, fill=(242, 169, 0, 255))
    d.rectangle([x0, y0 + 14 * u, x1, y0 + 24 * u], fill=(242, 169, 0, 255))
    for cx in (68 * u, 124 * u):
        d.rounded_rectangle([cx - 5 * u, 42 * u, cx + 5 * u, 64 * u], radius=5 * u, fill=(255, 255, 255, 255), outline=(31, 78, 121, 255), width=int(2 * u))
    # crochet
    d.line([(66 * u, 106 * u), (88 * u, 128 * u), (128 * u, 84 * u)], fill=(31, 78, 121, 255), width=int(11 * u), joint="curve")
    for p in [(66, 106), (128, 84)]:
        r = 5.5 * u
        d.ellipse([p[0] * u - r, p[1] * u - r, p[0] * u + r, p[1] * u + r], fill=(31, 78, 121, 255))
    im.resize((192, 192), Image.LANCZOS).save(APP / "color.png", optimize=True)
    # outline 32x32 : traits blancs sur transparent
    S2 = 32 * 8
    o = Image.new("RGBA", (S2, S2), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    k = S2 / 32
    w = int(2 * k)
    d.rounded_rectangle([5 * k, 7 * k, 27 * k, 27 * k], radius=3 * k, outline=(255, 255, 255, 255), width=w)
    d.line([(5 * k, 12 * k), (27 * k, 12 * k)], fill=(255, 255, 255, 255), width=w)
    d.line([(11 * k, 4 * k), (11 * k, 9 * k)], fill=(255, 255, 255, 255), width=w)
    d.line([(21 * k, 4 * k), (21 * k, 9 * k)], fill=(255, 255, 255, 255), width=w)
    d.line([(11 * k, 20 * k), (15 * k, 24 * k), (22 * k, 16 * k)], fill=(255, 255, 255, 255), width=w, joint="curve")
    o.resize((32, 32), Image.LANCZOS).save(APP / "outline.png", optimize=True)

def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def zip_dir(src: Path, dst: Path, root_files_only=False):
    if dst.exists(): dst.unlink()
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(src).as_posix())

def starters_md():
    L = ["# Suggestions de démarrage (conversation starters)", "",
         f"Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **{len(STARTERS)}**.", "",
         "Dans Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).",
         "Dans le manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).", "",
         "| # | Titre | Message | Dépend de |", "|---|-------|---------|-----------|"]
    for i, (t, x, dep) in enumerate(STARTERS, 1):
        L.append(f"| {i} | {t} | {x} | {dep or '—'} |")
    L += ["", "Les crochets `[nom]`, `[ville]`, `[date]` sont à remplacer par l'utilisateur avant l'envoi.",
          "« Dépend de » : le starter n'est affiché que si la capacité (Email, WebSearch) est présente dans l'agent."]
    return "\n".join(L) + "\n"

def validate():
    errs = []
    def load(n): return json.load(open(SCH / n, encoding="utf-8"))
    def chk(obj, schema, label):
        cls = validators.validator_for(schema)
        v = cls(schema)
        es = sorted(v.iter_errors(obj), key=lambda e: list(e.path))
        for e in es:
            errs.append(f"{label}: {list(e.path)} {e.message[:200]}")
        print(f"[{'OK' if not es else 'ERREUR'}] {label} ({cls.__name__})")
    chk(json.load(open(APP / "manifest.json", encoding="utf-8")), load("teams_v1.29.json"), "manifest.json vs Teams v1.29")
    chk(json.load(open(APP / "declarativeAgent.json", encoding="utf-8")), load("copilot_declarative-agent_v1.9_schema.json"), "declarativeAgent.json vs DA v1.9")
    chk(json.load(open(ROOT / "variantes" / "declarativeAgent.avec-actions.json", encoding="utf-8")), load("copilot_declarative-agent_v1.9_schema.json"), "variante avec actions vs DA v1.9")

    # contrôle strict complémentaire (le schéma officiel est permissif sur les clés inconnues, pas le service)
    ROOT_KEYS = {"$schema","version","id","name","description","instructions","capabilities","conversation_starters","actions","agent_skills","behavior_overrides","disclaimer","sensitivity_label","editorial_answers","worker_agents","user_overrides"}
    CAP = {"WebSearch":{"name","sites"},"OneDriveAndSharePoint":{"name","items_by_sharepoint_ids","items_by_url"},"GraphConnectors":{"name","connections"},"GraphicArt":{"name"},"CodeInterpreter":{"name"},"Dataverse":{"name","knowledge_sources"},"TeamsMessages":{"name","urls"},"Email":{"name","shared_mailbox","group_mailboxes","folders"},"EmailActions":{"name"},"People":{"name","include_related_content"},"ScenarioModels":{"name","models"},"Meetings":{"name","items_by_id"},"MeetingActions":{"name"},"Fabric":{"name"},"EmbeddedKnowledge":{"name","files"}}
    for label, path in (("declarativeAgent.json", APP/"declarativeAgent.json"), ("variante", ROOT/"variantes"/"declarativeAgent.avec-actions.json")):
        dd = json.load(open(path, encoding="utf-8"))
        bad = set(dd) - ROOT_KEYS
        if bad: errs.append(f"{label}: clés racine inconnues {bad}")
        seen = []
        for c in dd["capabilities"]:
            if c["name"] not in CAP: errs.append(f"{label}: capacité inconnue {c['name']}")
            elif set(c) - CAP[c["name"]]: errs.append(f"{label}: clés inconnues dans {c['name']}: {set(c)-CAP[c['name']]}")
            seen.append(c["name"])
        if len(seen) != len(set(seen)): errs.append(f"{label}: capacité en double")
        for st in dd["conversation_starters"]:
            if set(st) - {"title","text","depends_on"}: errs.append(f"{label}: clé inconnue dans starter")
            for dep in st.get("depends_on", []):
                if dep["id"] not in seen: errs.append(f"{label}: depends_on {dep['id']} absent des capacités")
        print(f"[OK] contrôle strict des clés: {label}")
    d = json.load(open(APP / "declarativeAgent.json", encoding="utf-8"))
    n = len(d["instructions"])
    print(f"instructions: {n} caractères (max 8000)"); 
    if n > 8000: errs.append("instructions > 8000")
    if len(d["description"]) > 1000: errs.append("description > 1000")
    if len(d["conversation_starters"]) > 12: errs.append("starters > 12")
    if len(d["agent_skills"]) > 8: errs.append("skills > 8")
    names = [x["title"] for x in d["conversation_starters"]]
    if len(set(names)) != len(names): errs.append("titres de starters non uniques")
    # skills
    total_files = 0
    for s in d["agent_skills"]:
        folder = APP / s["folder"]
        md = folder / "SKILL.md"
        if not md.exists(): errs.append(f"SKILL.md manquant: {folder}"); continue
        txt = md.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
        if not m: errs.append(f"front matter invalide: {folder}"); continue
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
        nm, ds = fm.get("name", ""), fm.get("description", "")
        if nm != folder.name: errs.append(f"name != dossier: {nm}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm) or len(nm) > 64: errs.append(f"name invalide: {nm}")
        if not (1 <= len(ds) <= 1024): errs.append(f"description hors limites ({len(ds)}): {nm}")
        if len(m.group(2)) >= 20000: errs.append(f"SKILL.md >= 20000: {nm}")
        files = [f for f in folder.rglob("*") if f.is_file()]
        total_files += len(files)
        depth = max(len(f.relative_to(folder).parts) for f in files)
        if depth > 3: errs.append(f"profondeur > 3: {nm}")
        print(f"  skill {nm}: desc {len(ds)} car., SKILL.md {len(m.group(2))} car., {len(files)} fichiers, profondeur {depth}")
    print(f"fichiers de skills au total: {total_files} (max 350)")
    if total_files > 350: errs.append("> 350 fichiers")
    size = (ROOT / "assistante-direction.zip").stat().st_size
    print(f"assistante-direction.zip: {size/1024:.1f} Ko (max 10 Mo)")
    # icônes
    for f, sz in (("color.png", (192, 192)), ("outline.png", (32, 32))):
        im = Image.open(APP / f)
        print(f"  {f}: {im.size} {im.mode}")
        if im.size != sz: errs.append(f"taille icône {f}")
    # chemins du zip
    with zipfile.ZipFile(ROOT / "assistante-direction.zip") as z:
        names = z.namelist()
        assert "manifest.json" in names and "declarativeAgent.json" in names and "color.png" in names and "outline.png" in names
        assert not any(".." in n or "\\" in n for n in names)
    return errs

def main():
    APP.mkdir(exist_ok=True)
    # copie des skills dans appPackage/skills
    dst = APP / "skills"
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(ROOT / "skills", dst)
    icons()
    write(APP / "manifest.json", manifest())
    write(APP / "declarativeAgent.json", da(False))
    (ROOT / "variantes").mkdir(exist_ok=True)
    write(ROOT / "variantes" / "declarativeAgent.avec-actions.json", da(True))
    (ROOT / "conversation-starters.md").write_text(starters_md(), encoding="utf-8")
    # zip de l'app (manifest à la racine)
    zip_dir(APP, ROOT / "assistante-direction.zip")
    # variante avec actions
    tmp = ROOT / "tools" / "_tmp_variante"
    if tmp.exists(): shutil.rmtree(tmp)
    shutil.copytree(APP, tmp)
    shutil.copy(ROOT / "variantes" / "declarativeAgent.avec-actions.json", tmp / "declarativeAgent.json")
    zip_dir(tmp, ROOT / "variantes" / "assistante-direction-avec-actions.zip")
    shutil.rmtree(tmp)
    # zips par skill pour Agent Builder (SKILL.md à la racine du zip)
    zdir = ROOT / "skills-zips"
    zdir.mkdir(exist_ok=True)
    for p in sorted((ROOT / "skills").iterdir()):
        if p.is_dir(): zip_dir(p, zdir / f"{p.name}.zip")
    errs = validate()
    if errs:
        print("\nERREURS:"); [print(" -", e) for e in errs]; sys.exit(1)
    print("\nTout est valide.")

if __name__ == "__main__":
    main()
