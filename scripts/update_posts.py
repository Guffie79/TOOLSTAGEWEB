"""Récupère les posts de la chaîne YouTube et réécrit javascript/posts.js
Lancé automatiquement par GitHub Actions (voir .github/workflows/update-posts.yml)
Test en local :  python scripts/update_posts.py
"""
import json, re, sys, urllib.request, pathlib

CHAINE = "https://www.youtube.com/@guffie_79.2/posts"
SORTIE = pathlib.Path(__file__).resolve().parent.parent / "javascript" / "posts.js"


def telecharger(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
        "Accept-Language": "fr-FR,fr;q=0.9",
        "Cookie": "SOCS=CAI; CONSENT=YES+1",
    })
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")


def trouver(obj, cles):
    """Cherche récursivement tous les dictionnaires stockés sous une des clés données."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in cles and isinstance(v, dict):
                yield v
            else:
                yield from trouver(v, cles)
    elif isinstance(obj, list):
        for v in obj:
            yield from trouver(v, cles)


def texte(r):
    if not r:
        return ""
    if "simpleText" in r:
        return r["simpleText"]
    return "".join(x.get("text", "") for x in r.get("runs", []))


def lire_post(p):
    pid = p.get("postId")
    if not pid:
        return None
    image = ""
    att = p.get("backstageAttachment", {})
    if "backstageImageRenderer" in att:
        mini = att["backstageImageRenderer"]["image"]["thumbnails"]
        image = mini[-1]["url"]
    elif "videoRenderer" in att:
        image = "https://i.ytimg.com/vi/%s/hqdefault.jpg" % att["videoRenderer"]["videoId"]
    elif "postMultiImageRenderer" in att:
        imgs = att["postMultiImageRenderer"].get("images", [])
        if imgs:
            image = imgs[0]["backstageImageRenderer"]["image"]["thumbnails"][-1]["url"]
    return {
        "id": pid,
        "date": texte(p.get("publishedTimeText")),
        "texte": texte(p.get("contentText")),
        "image": image,
        "likes": texte(p.get("voteCount")),
        "url": "https://www.youtube.com/post/" + pid,
    }


def main():
    html = telecharger(CHAINE)
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    if not m:
        print("ytInitialData introuvable, posts.js non modifié")
        return 0
    data = json.loads(m.group(1))
    posts, vus = [], set()
    for p in trouver(data, {"backstagePostRenderer", "postRenderer"}):
        post = lire_post(p)
        if post and post["id"] not in vus:
            vus.add(post["id"])
            posts.append(post)
    if not posts:
        print("Aucun post trouvé, posts.js non modifié")
        return 0
    contenu = ("// Généré automatiquement par scripts/update_posts.py - ne pas modifier à la main\n"
               "var POSTS = " + json.dumps(posts, ensure_ascii=False, indent=2) + ";\n")
    SORTIE.write_text(contenu, encoding="utf-8")
    print("%d posts écrits" % len(posts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
