# QUESTRO v2.8.6 — before you publish

This package will not work until you do these three things:

1. Deploy the license server (separate package) somewhere reachable over HTTPS.
2. In `ext/license-client.js`, replace `SERVER_URL` (top of the file) with your server's real URL.
3. In `ext/manifest.json`, add your server's domain to `host_permissions`, e.g.:
   `"https://license.yourdomain.com/*"`

Then, every time you change anything under `ext/`:

1. Run the manifest generator from the server project against this `ext/` folder:
   `node tools/gen-manifest.js /path/to/ext https://your-server.com <admin-slug> <session-cookie>`
   (get `<session-cookie>` from your browser's devtools after logging into the admin panel —
   it's the value after `qsession=` in the `qsession` cookie.)
2. Re-run the same hashing step locally to refresh `ext/integrity.json` (see SECURITY.md,
   "Release process").
3. Re-zip `ext/` alone as the new `QUESTRO-<version>-source.zip`, hash it, and update that
   hash in `RESTORE_FROM_ORIGINAL.py` and `RECOVERY_README.txt`.
4. Re-zip everything (`ext/` + the three root files) as the package you publish, and publish
   a `.sha256` of that final zip through a channel you control (your own site, not the same
   place a cracked copy could be re-uploaded to).

## What's in this package

- `ext/` — the extension itself, ready to load unpacked or package for the Chrome Web Store /
  direct distribution / Kiwi Browser.
- `RECOVERY_README.txt`, `VERIFY_INTEGRITY.py`, `RESTORE_FROM_ORIGINAL.py` — local tamper
  detection and recovery tools for end users, unrelated to the server.
- `ext/SECURITY.md` — what the license server layer does and does not protect against. Read
  it before telling anyone this is "uncrackable" — it isn't, and the file says so on purpose.
