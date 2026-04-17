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
- [ ] DNS + hosting deployment
- [ ] SSL certificate
