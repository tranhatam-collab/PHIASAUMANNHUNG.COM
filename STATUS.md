# Phía Sau Màn Nhung — STATUS

**Surface:** `www.phiasaumannhung.com`  
**Role:** Trang giới thiệu tĩnh (Cloudflare Pages)  
**Updated:** 2026-11-30  
**Verdict:** LICH30 FULL E2E → Release (**máy only**) — cổng máy **ĐÓNG**. Live production khớp baseline `main@8fead9d`. **Không self-GO / không deploy / không đụng secrets** trong vòng LICH30.

**Baseline đang chạy production:** `main@8fead9d` (`Apply approved backstage homepage design`)  
**Pages project (live custom domain):** `phiasaumannhung-com-v3` (account `62d57eaa…`)  
**Production deployment:** `dcbbd05c-e324-4aad-8d63-96134a59c0c2` → `https://dcbbd05c.phiasaumannhung-com-v3.pages.dev` (aliases `phiasaumannhung.com`, `www.phiasaumannhung.com`; trigger ad_hoc, commit `8fead9d…`, 2026-11-27T15:29Z)  
**Fallback preview (không phải production):** `fallback-4fb2015` / `4fb2015` còn public trên `*.pages.dev`  
**Pages project (GitHub App, legacy):** `phiasaumannhung-com` (account `f3f9…`) — domain chỉ `*.phiasaumannhung-com.pages.dev`; `production_deployments_enabled: false`; preview mọi nhánh. Push nhánh audit tạo preview `68f63cfc` (**không** đụng custom domain / v3 production).

_Checked 2026-11-30T19:37–19:39Z (chỉ đọc + local):_

## Cổng máy (ĐÓNG)

| Gate | Result |
|------|--------|
| `python3 -m unittest discover -s tests -v` | **5/5 OK** (4 release-build + 1 e2e:local wrapper) |
| `python3 scripts/build.py` → `dist` | **11** public files, byte-identical với nguồn |
| `python3 scripts/e2e_local.py` | **OK** — loopback HTTP probes trên dist (homepage, assets, robots, sitemap, 404.html, missing → 404) |

CI workflow mới (nhánh audit): `.github/workflows/machine-gate.yml` chạy cùng hai lệnh trên PR/`main` — **không** deploy.

## Live (chỉ đọc)

| Probe | Result |
|-------|--------|
| `https://www.phiasaumannhung.com/` | 200; `index.html` sha256 = dist/`main@8fead9d` |
| Apex `phiasaumannhung.com` | 301 → `https://www.phiasaumannhung.com/` |
| Assets (`style.css`, `site.js`, `favicon.svg`, `og-cover.jpg`, `stage.webp`, `hau-truong-ai.png`, `sitemap.xml`, `404.html`) | 200; sha256 **MATCH** dist |
| Security headers từ `_headers` | CSP / XFO DENY / nosniff / Referrer-Policy / Permissions-Policy **có** trên HTML+assets |
| Custom 404 (`/no-such-page-lich30`) | 404 + body trang 404 repo (`noindex`) |
| `robots.txt` | 200; **CF Managed Content** prepend (Content-Signal + training crawler Deny) rồi **đuôi repo** (`Allow: /` + Sitemap) — không phải drift mã nguồn |
| `pages.dev` production / deployment URL | index sha256 **MATCH** `8fead9d` |
| `Access-Control-Allow-Origin: *` | Có trên edge (Pages); `_headers` repo **không** khai báo — ghi nhận, không đổi trong LICH30 |

## Open / next (không thi công deploy ở đây)

- [ ] Founder GO trước mọi baseline mới; phát hành chỉ qua project **live** `phiasaumannhung-com-v3` (RG13)
- [ ] Thống nhất một Pages project: live = `v3` (ad_hoc), Git App = legacy `phiasaumannhung-com` (preview-only) — gỡ hoặc khóa legacy để tránh nhầm
- [ ] Quyết định preview `fallback-4fb2015` (giữ rollback hay gỡ alias); quan sát ACAO `*` trên edge
