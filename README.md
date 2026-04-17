# hanson-foundry.com Static Website

Static website for Hanson Foundry. Needs to be hosted at https://hanson-foundry.com.

## Structure

```
website/
  index.html              # Homepage
  privacy/index.html      # Privacy policy (REQUIRED for App Store submissions)
  support/index.html      # Support hub
  apps/
    macdroneMAP/index.html   # MacDroneMap landing page (Wave 1 flagship)
```

## Deployment Requirements

- Domain: hanson-foundry.com (needs DNS setup)
- SSL: Required (App Store rejects non-HTTPS privacy policy URLs)
- Hosting: GitHub Pages, Netlify, Vercel, or Cloudflare Pages — any static host works
- Critical path: `/privacy/` page MUST be live before ANY App Store submission

## Current Deployment (GitHub Pages)

- Repo: `https://github.com/Garblesnarff/hanson-foundry-website`
- Active Pages URL: `https://garblesnarff.github.io/hanson-foundry-website/`
- Custom domain target: `hanson-foundry.com` (configured via `CNAME`)

### DNS records for apex + www

Add these at your DNS provider for `hanson-foundry.com`:

- `A` `@` -> `185.199.108.153`
- `A` `@` -> `185.199.109.153`
- `A` `@` -> `185.199.110.153`
- `A` `@` -> `185.199.111.153`
- `CNAME` `www` -> `Garblesnarff.github.io`

Optional IPv6:

- `AAAA` `@` -> `2606:50c0:8000::153`
- `AAAA` `@` -> `2606:50c0:8001::153`
- `AAAA` `@` -> `2606:50c0:8002::153`
- `AAAA` `@` -> `2606:50c0:8003::153`

### Verification commands

```bash
dig +short hanson-foundry.com A
dig +short hanson-foundry.com AAAA
dig +short www.hanson-foundry.com CNAME
curl -I https://hanson-foundry.com/privacy/
curl -I https://hanson-foundry.com/support/
```

## Priority Pages (for App Store submissions)

1. `/privacy/` — blocks all 41 App Store submissions until live
2. `/support/` — required for App Store listing support URL
3. `apps/` landing pages — each app listing has a marketing URL

## App Support URLs needed

Each app in the ASO metadata references:
- `https://hanson-foundry.com/privacy` — privacy policy (global)
- `https://hanson-foundry.com/support/foundry-{name}/` — app-specific support  
- `https://hanson-foundry.com/apps/foundry-{name}/` — marketing URL

## Status

- [x] Homepage (index.html)
- [x] Privacy policy page
- [x] Support hub page
- [x] MacDroneMap landing page
- [ ] Remaining Wave 1 app pages (GhidraMac, StageLight, Foundry Proxy, Foundry Mic, InputLeap, Foundry Press, Foundry Quill)
- [x] Hosting deployment (GitHub Pages)
- [ ] DNS cutover to `hanson-foundry.com`
- [ ] SSL certificate validation on custom domain
