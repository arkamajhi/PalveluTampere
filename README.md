# Palvelu Tampere – static site (GitHub Pages)

Upload the CONTENTS of this folder to the ROOT of your repo (index.html must sit at the repo root, not inside a subfolder).
Repo → Settings → Pages → Source: "Deploy from a branch" → Branch: main, folder: / (root).

- Pure static HTML: no build step, no server rewrites needed. `.nojekyll` is included.
- All links are relative, so it works at https://USER.github.io/REPO/ and on a custom domain.
- Canonical URLs, sitemap.xml and hreflang use https://palvelutampere.fi. If your final domain differs, change BASE in build.py (or search-and-replace) and rebuild.
- Forms post to FormSubmit.co → tyozyoy@gmail.com. The first submission sends an activation email to that address; confirm it once.
- Microsoft Clarity + Google Analytics tags are in the <head> of every page.
- Custom domain: Settings → Pages → Custom domain, plus DNS records at your registrar. Then submit /sitemap.xml in Google Search Console.
