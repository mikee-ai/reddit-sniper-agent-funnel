# redditsniper.mikee.ai

The site for the free Reddit Sniper agent + 12-lesson course.

## Layout

```
content/
  landing.html              hand-laid landing page
  lessons/*.md              12 markdown lessons (YAML frontmatter)
build/
  build.py                  md+frontmatter → static HTML
  build_pdfs.py             quickstart.pdf + prompt-pack.pdf
  build_example.py          example-output.zip (illustrative sample run)
  package_agent.py          reddit-sniper-ai.zip (zipped agent source)
public/                     output, what nginx serves
  index.html
  course/*.html             12 lesson pages + index
  downloads/                 *.zip + *.pdf
  assets/css/style.css
deploy/
  nginx.conf                server block
  deploy.sh                 build + rsync + nginx reload
  DEPLOY.md                 first-time setup walkthrough
```

## Build locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install markdown reportlab pyyaml jinja2

python build/build.py            # lessons + landing
python build/build_pdfs.py       # quickstart + prompt pack
python build/build_example.py    # example output bundle
python build/package_agent.py    # agent source zip
```

Serve locally to preview:

```bash
python -m http.server -d public 8000
# open http://localhost:8000/
```

## Deploy

See `deploy/DEPLOY.md`. Short version: `./deploy/deploy.sh`.

## Author / credit

Built and given away by mikee.ai. All copy, lessons, prompts, and code are original. The method itself — using Reddit-thread audience data as the input to an SEO/content/ads pipeline — is a workflow that exists in the broader local-SEO community in several paid forms. This is one free expression of it.

Agent code: MIT licensed. Site content: feel free to read, share, and reference.
