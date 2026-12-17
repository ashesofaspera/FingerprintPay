#!/usr/bin/env python3
"""Fail on known removed components; inventory native network-capable imports."""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "module"))
from module_archive import read_file, verify_shared_dex

FORBIDDEN = (
    b"Lcom/umeng/", b"Lcom/uc/crashsdk/", b"Lcom/umeng/commonsdk/",
    b"Lokhttp3/", b"Lokio/", b"Lcom/hjq/http/",
    b"Lcom/surcumference/fingerprint/network/", b"api.github.com/repos/",
    b"accelerate.xdow.net", b"file.xdow.net/d/download/fingerprintpay",
    b"FingerprintModuleUpdate",
)
PERMISSIONS = ("INTERNET", "ACCESS_NETWORK_STATE", "ACCESS_WIFI_STATE",
               "READ_PHONE_STATE", "REQUEST_INSTALL_PACKAGES")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def scan(data, name):
    for token in FORBIDDEN:
        require(token not in data, f"{name}: forbidden marker {token!r}")


def check_dist():
    dist = ROOT / "module/webui/dist"
    manifest = json.loads((dist / "manifest.json").read_text())
    require(set(manifest["files"]) | {"manifest.json"} ==
            {p.relative_to(dist).as_posix() for p in dist.rglob("*") if p.is_file()},
            "WebUI manifest file set mismatch")
    for name, info in manifest["files"].items():
        data = (dist / name).read_bytes()
        require(len(data) == info["bytes"] and hashlib.sha256(data).hexdigest() == info["sha256"],
                f"WebUI hash mismatch: {name}")
        scan(data, name)
    require("module-update.js" not in manifest["files"], "Updater asset present")
    require("connect-src 'none';" in (dist / "index.html").read_text(), "CSP permits connections")
    print("WebUI file set, bytes and SHA-256 verified")


def audit(apk, module, deps):
    check_dist()
    sdk = dict(line.split("=", 1) for line in
               (ROOT / "gradle/android-toolchain.properties").read_text().splitlines() if "=" in line)
    aapt = Path(os.environ["ANDROID_HOME"]) / "build-tools" / sdk["buildToolsVersion"] / "aapt2"
    permissions = subprocess.check_output([str(aapt), "dump", "permissions", str(apk)], text=True)
    print(permissions)
    for permission in PERMISSIONS:
        require("android.permission." + permission not in permissions, "Unexpected permission " + permission)
    manifest = subprocess.check_output([str(aapt), "dump", "xmltree", str(apk), "--file", "AndroidManifest.xml"], text=True)
    require("CHECK_UPDATES" not in manifest, "Exported update entry point")
    dependency_tree = deps.read_text()
    require(not re.search(r"com\.umeng|com\.squareup\.(?:okhttp3|okio)|com\.github\.getActivity:EasyHttp|com\.hjq:http", dependency_tree, re.I),
            "Forbidden runtime dependency")
    require("FAILED" not in dependency_tree, "Dependency resolution failed")
    with zipfile.ZipFile(apk) as app, zipfile.ZipFile(module) as archive, tempfile.TemporaryDirectory() as directory:
        verify_shared_dex(archive)
        require(not any(n.rsplit("/", 1)[-1] in {"update.sh", "update.sh.sha256sum", "module-update.js", "module-update.js.sha256sum"}
                        for n in archive.namelist()), "Module update files present")
        require(not re.search(rb"(?m)^updateJson\s*=", archive.read("module.prop")), "Module update feed present")
        for name in app.namelist():
            if re.fullmatch(r"classes[0-9]*\.dex", name):
                scan(app.read(name), "APK " + name)
        with zipfile.ZipFile(io.BytesIO(archive.read("worker.jar"))) as worker:
            for name in worker.namelist():
                if re.fullmatch(r"classes[0-9]*\.dex", name):
                    scan(worker.read(name), "worker " + name)
                require(not name.endswith("module-update.js"), "Worker update asset present")
        payload = archive.read("payload.bin")
        count = struct.unpack_from("<I", payload, 8)[0]
        offset = 12
        for i in range(count):
            size = struct.unpack_from("<I", payload, offset)[0]
            offset += 4
            scan(payload[offset:offset+size], f"shared DEX {i}")
            offset += size
        native = [(n[:-5], read_file(archive, n[:-5])) for n in archive.namelist() if n.endswith(".so.head")]
        native += [(n, archive.read(n)) for n in archive.namelist() if re.fullmatch(r"bin/[^/]+/fpconfig", n)]
        native += [(n, app.read(n)) for n in app.namelist() if n.endswith(".so")]
        for name, data in native:
            scan(data, name)
            path = Path(directory) / name.replace("/", "_")
            path.write_bytes(data)
            symbols = subprocess.check_output(["readelf", "-Ws", str(path)], text=True)
            dynamic = subprocess.check_output(["readelf", "-d", str(path)], text=True)
            print(name, "SHA256", hashlib.sha256(data).hexdigest())
            print("\n".join(line for line in dynamic.splitlines() if "NEEDED" in line))
            candidates = [line for line in symbols.splitlines() if re.search(r"\b(?:socket|connect|sendto|sendmsg|recvfrom|getaddrinfo|curl_\w+|SSL_\w+)\b", line)]
            print("Network-capable symbols (local IPC also uses sockets):", "\n".join(candidates) or "none")
            require(not any(re.search(r"\b(?:getaddrinfo|curl_\w+|SSL_\w+)\b", line) for line in candidates),
                    "Unexpected network-oriented native symbol in " + name)
    print("Known forbidden markers, permissions, runtime dependencies and module update entries absent. This is not a proof of no possible network behavior.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        check_dist()
    elif len(sys.argv) == 4:
        audit(*(Path(arg) for arg in sys.argv[1:]))
    else:
        raise SystemExit("Usage: audit_offline.py [APK MODULE_ZIP RUNTIME_DEPENDENCIES]")
