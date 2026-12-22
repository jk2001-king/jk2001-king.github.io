#!/usr/bin/env python3
"""Render bilingual portfolio pages from a public-only Notion content snapshot."""
import argparse, html, json, os, re, sys, urllib.request, urllib.parse, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parent
VERSION = "20261222-4"
NOTION = "https://app.notion.com/p/43ea43a3e43281c3b82afd98159fbbea"
SITE = "https://jk2001-king.github.io"
GH = "https://github.com/jk2001-king"
KINDS = {"Research": "연구", "Systems": "로봇 시스템", "Competition": "경진대회", "Paper": "논문", "News": "소식", "Note": "연구 노트"}
FIELDS = ["Name", "Korean title", "Kind", "Period", "Sort date", "Slug", "Publish", "Featured", "Role EN", "Role KO", "Status EN", "Status KO", "Summary EN", "Summary KO", "Details EN", "Details KO", "Outcome EN", "Outcome KO", "Tags", "Link"]
PROJECTS = {"Research", "Systems", "Competition"}
OPTIONAL_FIELDS = ["Cover image URL", "Media caption EN", "Media caption KO", "Demo URL"]
MEDIA = json.loads((ROOT/"portfolio-media.json").read_text(encoding="utf-8")) if (ROOT/"portfolio-media.json").exists() else {}

def esc(x):
    return html.escape(str(x or ""), quote=True).replace("{", "&#123;").replace("}", "&#125;")
def lang(en,ko=None):
    return f'<span class="lang-en">{esc(en or ko)}</span><span class="lang-ko">{esc(ko or en)}</span>'
def pair(r,key):
    return lang(r.get(key+" EN"),r.get(key+" KO"))
def title(r):
    return lang(r["Name"],r.get("Korean title"))
def url(raw):
    raw=str(raw or "").strip()
    try:
        p=urllib.parse.urlsplit(raw)
        if p.scheme in ("https","http") and p.netloc and not p.username and not p.password:
            return raw
    except ValueError: pass
    return ""
def link(h,en,ko,klass="pf-link"):
    return f'<a class="{klass}" href="{esc(h)}">{lang(en,ko)} <span aria-hidden="true">↗</span></a>'
def project_url(r): return "/projects/"+r["Slug"]+"/"
def note_url(r): return "/notes/"+r["Slug"]+"/"
def property_value(prop):
    typ=prop.get("type")
    val=prop.get(typ)
    if typ in ("title","rich_text"): return "".join(t.get("plain_text", "") for t in (val or []))
    if typ=="select": return (val or {}).get("name","")
    if typ=="checkbox": return val is True
    if typ=="url": return val or ""
    return ""
def normalize(rows):
    out=[]; seen=set()
    for source in rows:
        if source.get("Publish") is not True: continue
        r={k: source.get(k,"") for k in FIELDS+OPTIONAL_FIELDS}
        r["Featured"]=r["Featured"] is True
        if r["Kind"] not in KINDS: raise ValueError("Published item needs a valid Kind")
        if not r["Name"] and not r["Korean title"]: raise ValueError("Published item is missing a title")
        r["Name"]=r["Name"] or r["Korean title"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",r["Slug"]) or r["Slug"] in seen:
            raise ValueError("Published items need unique lowercase hyphenated slugs")
        seen.add(r["Slug"])
        if r["Sort date"] and not re.fullmatch(r"\d{4}(?:-\d{2}(?:-\d{2})?)?",r["Sort date"]): raise ValueError("Sort date must be YYYY, YYYY-MM or YYYY-MM-DD")
        r["Link"]=url(r["Link"])
        for k in ("Cover image URL","Demo URL"):
            r[k]=url(r[k])
            if r[k] and not r[k].startswith("https://"): raise ValueError("Use HTTPS for public media links")
        out.append(r)
    return sorted(out,key=lambda x:(x["Sort date"],x["Slug"]),reverse=True)
def sync():
    token=os.environ.get("NOTION_TOKEN","")
    source=os.environ.get("NOTION_DATA_SOURCE_ID","")
    if not token or not re.fullmatch(r"[0-9a-fA-F-]{32,36}",source): raise RuntimeError("Notion credentials are missing or invalid")
    endpoint="https://api.notion.com/v1/data_sources/"+source+"/query"
    cursor=None; rows=[]; cursors=set()
    while True:
        payload={"page_size":100,"filter":{"property":"Publish","checkbox":{"equals":True}}}
        if cursor: payload["start_cursor"]=cursor
        request=urllib.request.Request(endpoint,data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+token,"Notion-Version":"2026-12-01","Content-Type":"application/json"},method="POST")
        try:
            with urllib.request.urlopen(request, timeout=30) as f: data=json.load(f)
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"Notion read failed (HTTP {e.code}); check the integration secret and database connection. No deployment performed.") from None
        except (OSError, ValueError): raise RuntimeError("Notion read failed; no deployment performed.") from None
        if data.get("object")!="list": raise RuntimeError("Invalid Notion response")
        for page in data.get("results",[]):
            if page.get("archived") or page.get("in_trash"): continue
            props=page.get("properties",{})
            if not set(FIELDS).issubset(props): raise RuntimeError("Notion schema has changed; no deployment performed.")
            row={k:property_value(props[k]) for k in FIELDS+OPTIONAL_FIELDS if k in props}
            if not row["Slug"]: row["Slug"]="item-"+page["id"].replace("-","")
            rows.append(row)
        if not data.get("has_more"): break
        cursor=data.get("next_cursor")
        if not cursor or cursor in cursors: raise RuntimeError("Incomplete Notion response")
        cursors.add(cursor)
    print("Notion query succeeded; publishing only explicitly selected records.")
    return normalize(rows)
def write(name,en,ko,permalink,body):
    front='---\nlayout: default\ntitle: '+json.dumps(en,ensure_ascii=False)+'\ntitle_ko: '+json.dumps(ko,ensure_ascii=False)+'\npermalink: '+permalink+'\n---\n'
    (ROOT/name).write_text(front+f'<link rel="stylesheet" href="/portfolio.css?v={VERSION}">\n<div class="pf" data-portfolio-version="{VERSION}" markdown="0">\n{body}\n</div>\n<script defer src="/portfolio.js?v={VERSION}"></script>\n',encoding="utf-8")
def header(en,ko,desc_en="",desc_ko=""):
    return f'<header class="pf-pagehead"><h1>{lang(en,ko)}</h1>'+ (f'<p>{lang(desc_en,desc_ko)}</p>' if desc_en or desc_ko else '')+'</header>'
def section(en,ko,content,href="",more_en="View all",more_ko="전체 보기",ident=""):
    return f'<section class="pf-section" id="{esc(ident or en.lower().replace(" ","-"))}"><div class="pf-section-head"><h2>{lang(en,ko)}</h2>{link(href,more_en,more_ko) if href else ""}</div>{content}</section>'
def tags(r):
    return '<div class="pf-tags">'+''.join(f'<span>{esc(x.strip())}</span>' for x in r["Tags"].split(",") if x.strip())+'</div>' if r["Tags"] else ''
def notion_card():
    return f'<a class="pf-notion" href="{NOTION}"><span class="pf-notion-icon" aria-hidden="true">N</span><div><h3>{lang("About me · Notion","About me · Notion")}</h3><p>{lang("Full CV, education and activity history","전체 이력, 학력 및 활동 기록")}</p></div><span class="pf-arrow" aria-hidden="true">↗</span></a>'
def local_media(name):
    return "/"+name if isinstance(name,str) and re.fullmatch(r"media-[a-z0-9-]+\.(?:png|jpg|jpeg|webp|mp4)",name) and (ROOT/name).is_file() else ""
def media_info(r): return MEDIA.get(r["Slug"], {})
def cover_info(r):
    m=media_info(r)
    remote=r.get("Cover image URL","")
    if remote:
        return remote,r.get("Media caption EN") or r["Name"],r.get("Media caption KO") or r["Korean title"] or r["Name"]
    return local_media(m.get("cover")),m.get("cover_en",""),m.get("cover_ko","")
def image_el(src,en,ko,klass=""):
    return f'<img class="{klass}" src="{esc(src)}" alt="{esc(en or ko)}" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
def cover(r,href,klass="pf-cover"):
    src,en,ko=cover_info(r)
    if not src: return ""
    return f'<a class="{klass}" href="{esc(href)}">{image_el(src,en,ko)}<span class="pf-cover-caption">{lang(en,ko)}</span></a>'
def gallery(r):
    m=media_info(r); items=[]
    if r.get("Cover image URL"):
        src,en,ko=cover_info(r); items.append(f'<figure class="pf-gallery-item pf-full"><a href="{esc(src)}" target="_blank" rel="noopener noreferrer">{image_el(src,en,ko)}</a><figcaption>{lang(en,ko)}</figcaption></figure>')
    for g in m.get("gallery",[]):
        src=local_media(g.get("file"))
        if not src: continue
        cls=" pf-full" if g.get("wide") else ""
        items.append(f'<figure class="pf-gallery-item{cls}"><a href="{esc(src)}" target="_blank" rel="noopener noreferrer">{image_el(src,g["en"],g["ko"])}</a><figcaption>{lang(g["en"],g["ko"])}</figcaption></figure>')
    if not items and local_media(m.get("cover")):
        src,en,ko=cover_info(r);items.append(f'<figure class="pf-gallery-item pf-full"><a href="{esc(src)}" target="_blank" rel="noopener noreferrer">{image_el(src,en,ko)}</a><figcaption>{lang(en,ko)}</figcaption></figure>')
    if not items: return ""
    source=lang(m.get("source_en",""),m.get("source_ko",""))
    return section("Research visuals","연구 이미지",f'<div class="pf-gallery">{"".join(items)}</div><p class="pf-media-source">{source}</p>')
def video_gallery(r):
    m=media_info(r); blocks=[]
    for demo in m.get("demos",[]):
        ramp,proposed=local_media(demo.get("ramp")),local_media(demo.get("proposed"))
        if not ramp or not proposed: continue
        def video(src,en,ko):
            return f'<figure class="pf-video"><video controls playsinline preload="none" aria-label="{esc(en)}"><source src="{esc(src)}" type="video/mp4"></video><figcaption>{lang(en,ko)}</figcaption></figure>'
        blocks.append(f'<div class="pf-demo"><h3>{lang(demo["en"],demo["ko"])}</h3><p>{lang(demo["condition_en"],demo["condition_ko"])}</p><div class="pf-video-grid">{video(ramp,"Acceleration-limited ramp","가속도 제한 램프 방식")}{video(proposed,demo["method_en"],demo["method_ko"])}</div></div>')
    ext=r.get("Demo URL","")
    if ext: blocks.append(link(ext,"Open public demo","공개 데모 보기"))
    return section("Experiment videos","실험 영상","".join(blocks)) if blocks else ""
def profile_photo():
    path=local_media(MEDIA.get("profile",{}).get("file"))
    if not path: return ""
    return f'<div class="pf-portrait"><img src="{path}" alt="Junggeun Park" width="280" height="330" decoding="async"></div>'

def work_card(r,feature=False):
    aliases={"world-model":["internal-world-model","prediction"],"headless-amr":["navigation-stack"],"patient-transfer":["robot-systems"]}
    anchors=''.join(f'<span class="pf-anchor" id="{a}"></span>' for a in aliases.get(r["Slug"],[]))
    href=project_url(r)
    media=cover(r,href)
    cls=" pf-card-visual" if media else ""
    if feature: cls+=" pf-highlight-work"
    return f'<article class="pf-work-card{cls}" data-work-card="{r["Kind"].lower()}" id="{r["Slug"]}">{anchors}{media}<div class="pf-card-top"><span>{lang(r["Kind"],KINDS[r["Kind"]])}</span><time>{esc(r["Period"])}</time></div><h3><a href="{href}">{title(r)}</a></h3><p>{pair(r,"Summary")}</p>{tags(r)}<div class="pf-card-bottom"><span class="pf-status">{pair(r,"Status")}</span>{link(href,"Project details","프로젝트 보기")}</div></article>' 
def paper(r):
    h=url(r["Link"])
    thumb=cover(r,h or "/publications/","pf-paper-thumb")
    return f'<article class="pf-paper"><div class="pf-paper-side"><time>{esc(r["Period"])}</time>{thumb}</div><div><p class="pf-venue">{pair(r,"Summary")}</p><h3>{title(r)}</h3><p>{pair(r,"Status")}</p></div>{link(h,"Details","자세히") if h else ""}</article>' 
def news(r):
    h=url(r["Link"])
    heading=f'<a href="{esc(h)}">{title(r)}</a>' if h else title(r)
    return f'<article class="pf-row"><time>{esc(r["Period"])}</time><div><h3>{heading}</h3><p>{pair(r,"Summary")}</p></div></article>'
def rows(rs,renderer): return "".join(map(renderer,rs))
def empty(): return '<p class="pf-empty">'+lang("No published entries yet.","아직 게시된 항목이 없습니다.")+'</p>'
def notebook_rows(notes):
    cms=''.join(f'<a class="note-list-item" data-category="robotics" data-search="{esc(r["Tags"])}" href="{note_url(r)}"><time>{esc(r["Period"])}</time><div><strong>{title(r)}</strong><p>{pair(r,"Summary")}</p></div><span>↗</span></a>' for r in notes)
    return cms+'''{% for post in site.posts %}<a class="note-list-item" data-category="{{ post.category | slugify }}" data-search="{{ post.title | append: " " | append: post.title_ko | append: " " | append: post.description | append: " " | append: post.description_ko | escape }}" href="{{ post.url | relative_url }}"><time>{{ post.date | date: "%Y.%m.%d" }}</time><div><strong class="lang-en">{{ post.title | escape }}</strong><strong class="lang-ko">{{ post.title_ko | default: post.title | escape }}</strong><p class="lang-en">{{ post.description | escape }}</p><p class="lang-ko">{{ post.description_ko | default: post.description | escape }}</p></div><span>↗</span></a>{% endfor %}'''
def details(r):
    en=(r["Details EN"] or r["Details KO"]).splitlines()
    ko=(r["Details KO"] or r["Details EN"]).splitlines()
    return '<ul class="pf-contributions lang-en">'+''.join(f'<li>{esc(x)}</li>' for x in en if x.strip())+'</ul><ul class="pf-contributions lang-ko">'+''.join(f'<li>{esc(x)}</li>' for x in ko if x.strip())+'</ul>'
def case(r):
    name,ko=r["Name"],r["Korean title"] or r["Name"]
    body=f'<article class="pf-case">{link("/projects/","All projects","전체 프로젝트","pf-back")}{header(name,ko,r["Summary EN"],r["Summary KO"])}<div class="pf-case-meta"><div><small>{lang("Period","기간")}</small><strong>{esc(r["Period"])}</strong></div><div><small>{lang("Role","역할")}</small><strong>{pair(r,"Role")}</strong></div><div><small>{lang("Status","진행 상태")}</small><strong>{pair(r,"Status")}</strong></div></div>'
    if r["Details EN"] or r["Details KO"]: body+=section("Work and contributions","연구 내용 및 기여",details(r))
    body+=gallery(r)+video_gallery(r)
    if r["Outcome EN"] or r["Outcome KO"]: body+=section("Outcome","성과 및 진행 현황",f'<p class="pf-outcome">{pair(r,"Outcome")}</p>')
    if r["Tags"]: body+=section("Topics","관련 기술",tags(r))
    if r["Link"]: body+=link(r["Link"],"Related link","관련 링크")
    return body+'</article>'
def render(data):
    work=[r for r in data if r["Kind"] in PROJECTS]
    papers=[r for r in data if r["Kind"]=="Paper"]
    updates=[r for r in data if r["Kind"]=="News"]
    notes=[r for r in data if r["Kind"]=="Note"]
    picks=[r for r in work if r["Featured"]][:4] or work[:4]
    focus=next((r for r in work if r["Slug"]=="world-model"),None)
    intro=lang("I work on mobile robot navigation and control, with a current research focus on predictive models of robot execution under uncertainty.","이동로봇 자율주행 및 제어를 연구하며, 현재는 실행 불확실성을 고려한 로봇의 행동 예측 모델을 연구하고 있습니다.")
    affiliation=lang("M.S. student, Electrical Engineering · Hanyang University","한양대학교 전기공학과 석사과정")
    lab=lang("Intelligent Systems and Control Laboratory (UNICON)","지능형시스템제어 연구실 (UNICON)")
    hero=f'<div class="pf-identity"><div class="pf-identity-main"><h1>{lang("Junggeun Park","박정근")}</h1><div class="pf-identity-alt">{lang("박정근","Junggeun Park")}</div><p class="pf-affil">{affiliation}<br>{lab}</p><p class="pf-intro">{intro}</p><div class="pf-identity-links">{link("/research/","Research","연구 분야")}{link(GH,"GitHub","GitHub")}</div></div><aside class="pf-profile-aside">{profile_photo()}{notion_card()}<div class="pf-interests"><h3>{lang("Research interests","연구 관심 분야")}</h3><ul><li>{lang("Mobile robot navigation","이동로봇 내비게이션")}</li><li>{lang("Motion control and dynamics","모션 제어 및 동역학")}</li><li>World Models · Robot Learning</li></ul></div></aside></div>'
    featured=''
    if focus:
        featured=f'<a class="pf-feature" href="{project_url(focus)}"><div><div class="pf-kicker">{lang("Current research","현재 연구")}</div><h2>{title(focus)}</h2><p>{pair(focus,"Summary")}</p><span class="pf-feature-status">{pair(focus,"Status")}</span></div><div class="pf-research-diagram" aria-label="Conceptual research pipeline"><div>{lang("Observation · Action","관측 · 행동")}</div><span aria-hidden="true">↓</span><div class="pf-diagram-core">{lang("Internal state estimation","내부 상태 추정")}</div><span aria-hidden="true">↓</span><div>{lang("Response · Uncertainty","응답 · 불확실성")}</div></div><span class="pf-feature-arrow" aria-hidden="true">↗</span></a>'
    other=[r for r in picks if r!=focus]
    # Lead with a real visual project when one is available, then preserve the existing ordering.
    visual=next((r for r in other if cover_info(r)[0]),None)
    if visual: other=[visual]+[r for r in other if r!=visual]
    selected_content="".join(work_card(r,feature=(r is visual)) for r in other)
    selected_class=" pf-editorial" if visual else ""

    home=hero+featured+section("Selected work","대표 프로젝트",f'<div class="pf-card-grid pf-selected{selected_class}">'+(selected_content or empty())+'</div>',"/projects/","All projects","전체 프로젝트","selected-work")+section("Publications","논문",rows(papers[:3],paper) or empty(),"/publications/",ident="publications")+section("Recent news","최근 소식",rows(([r for r in updates if r["Featured"]] or updates)[:4],news) or empty(),"/updates/","All updates","전체 소식","updates")+section("Research notes","연구 노트",'<div class="pf-recent-notes">'+notebook_rows(notes[:3]).replace('for post in site.posts %','for post in site.posts limit:3 %')+'</div>',"/notes/","All notes","전체 노트","notes")
    write("index.html","Home","홈","/",home)
    filters='<div class="pf-filterbar" aria-label="Project categories">'+''.join(f'<button type="button" data-work-filter="{g}" aria-pressed="{str(g=="all").lower()}">{lang(e,k)}</button>' for g,e,k in [("all","All","전체"),("research","Research","연구"),("systems","Systems","로봇 시스템"),("competition","Competitions","경진대회")])+'</div>'
    write("projects.md","Projects","프로젝트","/projects/",header("Projects","프로젝트")+filters+'<div id="project-list" class="pf-card-grid">'+(rows(work,work_card) or empty())+'</div>')
    write("publications.md","Publications","논문","/publications/",header("Publications","논문")+ (rows(papers,paper) or empty()))
    write("updates.html","Updates","소식","/updates/",header("Updates","소식")+ (rows(updates,news) or empty()))
    write("research.md","Research","연구 분야","/research/",header("Research","연구 분야")+featured+section("Research projects","연구 프로젝트",'<div class="pf-card-grid">'+(rows([r for r in work if r["Kind"]=="Research"],work_card) or empty())+'</div>'))
    write("about.md","About","소개","/about/",header("About","소개")+f'<div class="pf-about-compact"><p class="pf-lead">{intro}</p><p>{affiliation}<br>{lab}</p>{notion_card()}</div>')
    write("cv.md","CV","이력","/cv/",header("Curriculum vitae","이력")+f'<div class="pf-about-compact"><p class="pf-lead">{affiliation}<br>{lab}</p>{notion_card()}</div>')
    nf='<div class="pf-notebook-search"><label for="notebook-search">'+lang("Search notes","연구 노트 검색")+'</label><input id="notebook-search" type="search"></div><div class="pf-filterbar notebook-controls">'+''.join(f'<button type="button" class="filter{" active" if g=="all" else ""}" data-filter="{g}" aria-pressed="{str(g=="all").lower()}">{lang(e,k)}</button>' for g,e,k in [("all","All","전체"),("robotics","Robotics","로보틱스"),("navigation","Navigation","내비게이션"),("ai","AI","AI"),("paper-review","Paper reviews","논문 리뷰")])+'</div>'
    write("notes.md","Research notes","연구 노트","/notes/",header("Research notes","연구 노트")+nf+'<div id="note-list" class="pf-recent-notes">'+notebook_rows(notes)+'</div><p id="note-empty" hidden>'+lang("No matching notes.","검색 결과가 없습니다.")+'</p>')
    for file in ROOT.glob("case-*.html"): file.unlink()
    for file in ROOT.glob("cms-note-*.html"): file.unlink()
    for r in work: write("case-"+r["Slug"]+".html",r["Name"],r["Korean title"] or r["Name"],project_url(r),case(r))
    for r in notes: write("cms-note-"+r["Slug"]+".html",r["Name"],r["Korean title"] or r["Name"],note_url(r),header(r["Name"],r["Korean title"],r["Summary EN"],r["Summary KO"])+details(r)+(link(r["Link"],"Related link","관련 링크") if r["Link"] else ""))
def main():
    p=argparse.ArgumentParser(); p.add_argument("--sync",action="store_true"); a=p.parse_args()
    data=sync() if a.sync else normalize(json.loads((ROOT/"portfolio-data.json").read_text()))
    render(data)
    snapshot=ROOT/"portfolio-data.json"
    tmp=snapshot.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8"); tmp.replace(snapshot)
    print("Rendered",len(data),"published records.")
if __name__=="__main__":
    try: main()
    except (ValueError,RuntimeError) as err: sys.exit(str(err))
