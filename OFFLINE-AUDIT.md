# Offline build notes

This branch removes analytics, application and module online updates, HTTP client dependencies, and update-related permissions. The runtime uses local Android IPC (including Unix-domain sockets); these are intentionally retained. Explicit user-initiated project and donation links are retained and may launch an external application. No changes to the payment adapters, biometric enrollment, credential encryption or software fallback are intended.

The WebUI upstream source repository is not included in this tree. The three modified distributed assets are audited directly, with both hash fields set to the patched asset SHA-256. Unchanged asset source hashes retain upstream provenance.

Run `python3 tools/audit_offline.py` on a checkout for a WebUI file/hash check. The Android CI job additionally checks merged APK permissions, update entry points, resolved runtime dependency report, DEX markers from the APK and module, reconstructed ELF libraries and the module metadata. Native symbol inventory may include local IPC socket calls. These checks cannot establish that arbitrary code will never access the network, especially inside a host process with its own permissions or as root.

The committed dependency lock was pruned from the upstream lock without a local Gradle resolution; CI regenerates it and publishes the resolved lock and report for comparison. CI uses a disposable signing key only for build verification, not for upgrading an existing installed APK. No release is published by the offline branch CI.
