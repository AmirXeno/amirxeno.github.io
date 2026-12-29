# AmirMasoud Ashoori • DevOps and recovery services

Static bilingual portfolio for GitHub Pages. English starts at index.html and Persian at fa.html. Both read style.css, rack.svg and the public two-page restore.pdf. No build, analytics, backend or form storage. Contact opens LinkedIn. Vazirmatn is distributed under the included OFL.txt.

## Preview and check

Run `python -m http.server 8080 --bind 127.0.0.1` from the root and open http://127.0.0.1:8080/. Run `python checks.py` with Python 3.10+ for offline link and asset checks. Inspect RTL, navigation, contact, expandable services and PDF on mobile and desktop.

## Publish and recover

GitHub Pages serves main from the root. Review the diff before pushing. Check Pages deployment status and both language URLs after a push. For missing assets check filename case and relative URLs. To roll back, revert the offending commit and verify the replacement deployment. For sensitive content take the site offline and address repository history separately.
