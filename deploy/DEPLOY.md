# Deploy → redditsniper.mikee.ai

Steps assume you already host `mikee.ai` on a Linux VPS with nginx + certbot.

## 1 · Point DNS

In your DNS provider for `mikee.ai`, add an A record (or AAAA if v6):

```
redditsniper   A     <your VPS IP>   (TTL 300)
```

Wait until `dig redditsniper.mikee.ai` resolves to your VPS.

## 2 · Install the nginx site

On the VPS:

```bash
sudo mkdir -p /var/www/redditsniper.mikee.ai
sudo chown $USER:$USER /var/www/redditsniper.mikee.ai
sudo cp deploy/nginx.conf /etc/nginx/sites-available/redditsniper.mikee.ai
sudo ln -s /etc/nginx/sites-available/redditsniper.mikee.ai /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

## 3 · Get an SSL cert

```bash
sudo certbot --nginx -d redditsniper.mikee.ai
```

Certbot will fill in the `ssl_certificate*` lines in the nginx config automatically.

## 4 · Deploy

From your local machine, in the `redditsniper-site/` directory:

```bash
# One-time: confirm REMOTE_USER and REMOTE_HOST at the top of deploy.sh,
# then push:
./deploy/deploy.sh
```

The script rebuilds everything (lessons, PDFs, example zip, agent zip), rsyncs the result to the VPS, and reloads nginx.

## 5 · Verify

```bash
curl -I https://redditsniper.mikee.ai/
curl -I https://redditsniper.mikee.ai/course/01-why-reddit.html
curl -I https://redditsniper.mikee.ai/downloads/reddit-sniper-ai.zip
```

All three should return `200 OK`.

## Updating later

Edit content in `content/lessons/*.md` or `content/landing.html`, then:

```bash
./deploy/deploy.sh
```

That rebuilds, redeploys, reloads. Idempotent.

## Updating the agent code

The agent source lives at `/media/mikeeshattuk/AI_STORE/reddit-sniper-ai/`. Edit there, then `./deploy/deploy.sh` from this site repo — `package_agent.py` re-zips the current source and rsyncs the new `reddit-sniper-ai.zip`.
