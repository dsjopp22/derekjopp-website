# derekjopp.com

Derek Jopp's real estate website (RE/MAX Results, Twin Cities).

Plain static site. Pages are generated from `src/` by `build/build.py`:

    python3 build/build.py .

Hosting: Cloudflare (Workers static assets), deploys automatically on every push to main. `.assetsignore` keeps src/ and build/ off the live site.
