# Link 5 delivery build (run from design/)
Link 5 has two canvases (canvas5a, canvas5b); the package holds both under screens/5a and screens/5b.
1. `python3 tools/link5/package_link5.py <support.js> <vendor dir> <fonts dir> <blobmap.json>` → handoff/link5/credalio-link5-developer-package.zip (+ handoff/build/rows.json).
   blobmap.json maps every canvas image id (both canvases) to a local image file. The section-map boards (SG-Top, SG-End, Signpost) are canvas-only:
   they are left out and links to them become `#`.
2. `node tools/link5/pkgcheck.js <pkg dir>` (offline: page errors, failed requests, broken images, dead .dc.html links).
3. `node tools/link5/shots.js <pkg dir> rows.json <out>/credalio-link5-screenshots` → numbered full-page JPGs + shots.json (resumes; re-encode at quality 70 before zipping).
4. `python3 tools/link5/book.py <dir with shots/>` → shots/book.html; `node tools/link5/pdf.js <shots dir> book.html <out.pdf> l` → screen book.
5. guide.html (+ wordmark + GoogleSans-latin.woff2) → `node tools/link5/pdf.js <dir> guide.html <out.pdf> p`.
6. `python3 tools/link5/pdfmeta.py <pdf> "<title>"` on both PDFs.
7. Check: no AI tool or vendor names in the folder, the unzipped zips or the PDFs.
