QUESTRO v2.9.3 — Safe recovery

What changed in this release
- A license server is now required for the extension to run (maintenance mode,
  kill switch, IP/fingerprint bans, remote tamper response). See SECURITY.md.
- If the server is unreachable, the extension disables itself. This is by
  design, not a bug: treat "extension not working" + "server unreachable" as
  the same situation, and check the server first.

Tamper response
- Do not automatically delete the extension or its files.
- If integrity verification fails (locally via VERIFY_INTEGRITY.py, or
  remotely via the server's own hash check), stop using that installation and
  restore the original application files from the trusted v2.9.3 source
  archive.
- The recovery utility overwrites expected original application files only.
  It never deletes files and explicitly preserves ext/SECURITY.md and
  ext/integrity.json.
- It verifies the backup archive against this SHA-256 before restoring.

Desktop recovery
1. Extract this protected package.
2. Keep QUESTRO-v2_9_3-source.zip from the same trusted release nearby.
3. Run: python RESTORE_FROM_ORIGINAL.py /path/to/QUESTRO-v2_9_3-source.zip
4. If verification still fails, do not install the package; obtain a fresh copy.

Android recovery
Browser extensions cannot safely rewrite or delete their own installed files.
On Android, remove the suspect installation through the browser's extension
manager, then reinstall a fresh trusted package. Do not rely on automatic
self-repair on Android; support varies by browser.

Trust limitation
The recovery script pins the source ZIP fingerprint to:
22000efe02aa94c025f6cd5fd3b0bde6d500dcd1e75f15d4e0a6d0cf6bfe323d
The integrity manifest inside the package, and the server's own copy of it,
detect accidental/unauthorized changes relative to recorded hashes, but
client-side checks can be patched by someone who can modify the extension
package. This is tamper detection and safe recovery, not tamper-proofing —
see SECURITY.md for what the license server adds on top of this.
