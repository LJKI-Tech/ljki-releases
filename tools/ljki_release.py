#!/usr/bin/env python3
"""LJKI Suite release tool.

  package  <module_repo_dir> <module_binary> <out.zip>
      Zips a module: manifest.json, the program (as the manifest's "entry") and ui/.
  sign     <file>
      Prints the file's SHA-256 and Ed25519 signature (key: env LJKI_SIGNING_KEY, base64).
  add      --index index.json --id base|<module id> --version V --url URL --file F
           [--name N] [--description D] [--notes T] [--min-base V] [--experimental]
      Signs F and records it in index.json. A version with "-" (1.1.0-beta.1)
      goes to the beta channel, any other to stable.
  keygen
      Makes a new signing key pair (prints both; keep the private key secret).
"""
import argparse, base64, datetime, hashlib, json, os, sys, zipfile


def load_key():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    raw = os.environ.get("LJKI_SIGNING_KEY", "").strip()
    if not raw:
        sys.exit("LJKI_SIGNING_KEY is not set (base64 of the 32-byte Ed25519 private key).")
    return Ed25519PrivateKey.from_private_bytes(base64.b64decode(raw))


def sign_file(path):
    data = open(path, "rb").read()
    sig = base64.b64encode(load_key().sign(data)).decode()
    return hashlib.sha256(data).hexdigest(), sig, len(data)


def package(repo, binary, out):
    man = json.load(open(os.path.join(repo, "manifest.json"), encoding="utf-8"))
    for k in ("id", "name", "version", "entry"):
        if not man.get(k):
            sys.exit(f"manifest.json needs {k}")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(repo, "manifest.json"), "manifest.json")
        info = zipfile.ZipInfo(man["entry"], date_time=(2026, 1, 1, 0, 0, 0))
        info.external_attr = 0o755 << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, open(binary, "rb").read())
        ui = os.path.join(repo, "ui")
        for root, _, files in os.walk(ui):
            for f in sorted(files):
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, repo).replace(os.sep, "/"))
    print(out)


def add(a):
    idx = json.load(open(a.index)) if os.path.exists(a.index) else {"base": {}, "modules": {}}
    sha, sig, size = sign_file(a.file)
    rel = {"version": a.version, "url": a.url, "sha256": sha, "sig": sig, "size": size, "notes": a.notes or "",
           "published": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "minBase": a.min_base or ""}
    channel = "beta" if "-" in a.version else "stable"
    if a.id == "base":
        idx.setdefault("base", {})[channel] = rel
    else:
        m = idx.setdefault("modules", {}).setdefault(a.id, {})
        if a.name:
            m["name"] = a.name
        if a.description:
            m["description"] = a.description
        m["experimental"] = bool(a.experimental)
        m[channel] = rel
    with open(a.index, "w") as f:
        json.dump(idx, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"{a.id} {a.version} -> {channel}")


def keygen():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization as s
    k = Ed25519PrivateKey.generate()
    print("private:", base64.b64encode(k.private_bytes(s.Encoding.Raw, s.PrivateFormat.Raw, s.NoEncryption())).decode())
    print("public: ", base64.b64encode(k.public_key().public_bytes(s.Encoding.Raw, s.PublicFormat.Raw)).decode())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pk = sub.add_parser("package"); pk.add_argument("repo"); pk.add_argument("binary"); pk.add_argument("out")
    sg = sub.add_parser("sign"); sg.add_argument("file")
    ad = sub.add_parser("add")
    for k in ("--index", "--id", "--version", "--url", "--file"):
        ad.add_argument(k, required=True)
    for k in ("--name", "--description", "--notes", "--min-base"):
        ad.add_argument(k)
    ad.add_argument("--experimental", action="store_true")
    sub.add_parser("keygen")
    a = p.parse_args()
    if a.cmd == "package":
        package(a.repo, a.binary, a.out)
    elif a.cmd == "sign":
        sha, sig, _ = sign_file(a.file); print(sha); print(sig)
    elif a.cmd == "add":
        add(a)
    else:
        keygen()


if __name__ == "__main__":
    main()
