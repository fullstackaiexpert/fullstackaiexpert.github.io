# Saleh Galiwala — Full-stack & AI engineer

A custom, theme-free Hugo portfolio prepared for **https://fullstackaiexpert.github.io/**. It uses static HTML, CSS, a small JavaScript navigation handler, Markdown content, and GitHub Actions.

## Local preview

Install Hugo version 0.147.9 or another compatible stable release. No Node.js dependencies, theme downloads, database, or API credentials are needed.

```bash
hugo server --bind 127.0.0.1
```

Open http://localhost:1313/. For production builds and verification:

```bash
hugo --minify
python3 scripts/check_site.py public
```

## Publish from your existing GitHub account

1. Go to GitHub, then Settings → Organizations → New organization. Choose the free plan, create **fullstackaiexpert** (subject to name availability), and complete GitHub's required verification/terms yourself.
2. While signed into your own account, create a **public** repository owned by the new organization called **fullstackaiexpert.github.io**. Use an empty repository (no README or initial commit) if pushing the commands below.
3. Unzip the project into a directory. Review all public content, especially the experience counts, WhatsApp business contact, and descriptions of client work; edit them before publishing if needed.
4. In the repository, go to Settings → Pages → Build and deployment → Source and choose **GitHub Actions**.
5. In the project directory, run:

```bash
git init -b main
git add .
git commit -m "Launch professional Hugo portfolio"
git remote add origin https://github.com/fullstackaiexpert/fullstackaiexpert.github.io.git
git push -u origin main
```

Authenticate Git using your normal GitHub credential manager or `gh auth login`. No credentials belong in this repository. If the repository already has a commit, clone it and copy the source files into the clone instead of force-pushing.

6. Open the repository's Actions tab. Wait for **Deploy Hugo portfolio** to pass build, validation and deployment. Open the Pages URL from the deployment step and verify the live site.
7. Enable HTTPS if applicable. Future pushes to main automatically trigger the workflow. You can also trigger it manually from the Actions tab.

If the organization name is taken, choose another available name and update `baseURL` in hugo.toml and the repository remote. Do not use this GitHub Pages setup as an online transaction service or commercial SaaS host.

## SEO setup

- The Hugo build generates a sitemap and robots.txt.
- Every HTML page has a unique contextual title, meta description, canonical URL, Open Graph metadata and structured data.
- Content is static and crawlable without JavaScript.
- Add a Google Search Console URL-prefix property for the final HTTPS hostname. Use the HTML tag verification method and paste the token (not the whole HTML tag) into `params.googleVerification` in hugo.toml. Alternatively use the verification file in static/.
- Once verified, submit https://fullstackaiexpert.github.io/sitemap.xml and use URL Inspection to request indexing for key pages.
- Analytics is intentionally disabled. If enabling GA4 later, configure consent and update the privacy information appropriately.
- Link the portfolio from your GitHub profile and other professional profiles; publish original insights and update project evidence over time. Technical SEO cannot guarantee first-page rankings.

## Update content

- `content/services/`: dedicated service pages.
- `content/projects/`: public repository summaries and selected private project summaries without client data.
- `content/insights/`: original technical notes for review before publishing.
- `content/about.md`, `content/contact.md`: profile and contact details.
- `layouts/`: page templates and SEO head.
- `static/css/site.css`: responsive design.
- `static/social.png`: 1200 × 630 social image.
- `.github/workflows/hugo.yml`: automatic deployment.
- `scripts/check_site.py`: build verification (also runs in CI).

The profile is based on user-provided professional background. Five public GitHub repository links were verified against GitHub metadata. Additional case studies are summaries based on the user's project context; no confidential client names, bank records, unverified quantified results, testimonials or Salesforce certifications are asserted. Salesforce is presented as an emerging integration specialisation, not a certified offering. Review all claims and contact information before launch.
