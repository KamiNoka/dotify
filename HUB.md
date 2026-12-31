# Kagegram release manifest v1

GET /248/release.json using the owner's authenticated HTTPS session.
JSON fields are schema (1), app ("Kagegram"), version (CFBundleShortVersionString),
build (integer CFBundleVersion), changes (array of strings), size (bytes),
sha256 (lowercase hex), url (absolute same-origin HTTPS URL for the private
personalized IPA), chunkSize (bytes), chunks (ordered SHA-256 hex strings).
Use GET Range bytes=start-end for each chunk and require status 206, matching
Content-Range, exact length and chunk hash. Resume by whole-file hash and
verified chunk index. Verify final size and SHA-256 before offering the IPA
to the signer. Never follow off-origin redirects or accept login HTML as IPA.
A 401 requires interactive authentication in the same web session.
No cookies or configuration values belong in manifests or logs.
