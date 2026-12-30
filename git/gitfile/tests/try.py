#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0
"""Tries gitfile against repositories and servers of the real git: try.py GITFILE [here] [ssh] [long] [collisions] [web]

`here` and `ssh` need git, ssh-keygen and sshd, and no rights, and so does `long`, for files that don't fit into little memory: the server listens on 127.0.0.1 with keys made for the test.
`collisions` needs the files that collide on SHA-1, which aren't in this repository since no license was found for them: SHA1_COLLISIONS
names a folder with shattered-1.pdf and shattered-2.pdf (shattered.io) and sha-mbles-1.bin and sha-mbles-2.bin (sha-mbles.github.io), and
SHA1DC_TRY the program tools/sha1dc_try.
`web` has to run as root in a container of its own, since gitfile connects to port 443 alone: it writes /etc/resolv.conf and the
system's root certificates, and serves names, TLS and `git http-backend`. Everything else is in a new folder, which goes at the end.
"""
import hashlib, http.server, os, pathlib, shutil, socket, ssl, subprocess, sys, tempfile, threading, time, zlib

TOOL = os.path.abspath(sys.argv[1])
ENV = {"PATH": os.environ["PATH"], "HOME": "/nonexistent", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
       "GIT_AUTHOR_NAME": "Ann", "GIT_AUTHOR_EMAIL": "ann@example.org", "GIT_COMMITTER_NAME": "Ann", "GIT_COMMITTER_EMAIL": "ann@example.org"}
ME = ["-m", "Changed", "--author", "Bo <bo@example.org>"]
count = 0


def git(folder, *words, data=None):
    return subprocess.run(["git", "-C", str(folder), *words], input=data, capture_output=True, check=True, env=ENV).stdout


def run(*words, data=b"", code=0, says=None):
    global count
    count += 1
    done = subprocess.run([TOOL, *map(str, words)], input=data, capture_output=True, env=ENV, timeout=60)
    assert done.returncode == code, (words, done.returncode, done.stderr)
    assert says is None or says in done.stderr, (words, done.stderr)
    return done.stdout


def filled(folder, form, bare=False):
    """A repository with loose objects, packs with differences, packed refs, a tag, a link and a program."""
    work = pathlib.Path(folder)
    work.mkdir()
    git(work, "init", "-q", "-b", "main", f"--object-format={form}")
    text = "".join(f"line {i} of a longer text\n" for i in range(3000))
    for k in range(4):
        (work / "docs/deep").mkdir(parents=True, exist_ok=True)
        (work / "docs/deep/long.txt").write_text(text + f"end {k}\n")
        (work / f"file{k}").write_text(f"{k}\n")
        (work / "run.sh").write_text("#!/bin/sh\n")
        (work / "run.sh").chmod(0o755)
        if k == 0:
            (work / "link").symlink_to("file0")
        git(work, "add", "-A")
        git(work, "commit", "-q", "-m", f"Commit {k}")
        if k == 2:
            git(work, "tag", "-a", "v1", "-m", "One")
            git(work, "branch", "side/one")
            git(work, "gc", "-q")
    return work


def same(repo, where, extra=()):
    """What gitfile reads is what git says."""
    for name in ("main", "v1", "side/one"):
        for path in ("", "docs/", "docs/deep/"):
            assert run("ls", where, path.rstrip("/"), "--at", name, *extra) == b"".join(
                row.replace(path.encode(), b"", 1) if path else row
                for row in git(repo, "ls-tree", name, *([path] if path else [])).splitlines(True)), (name, path)
        for path in ("docs/deep/long.txt", "run.sh", "link", "file2"):
            assert run("cat", where, path, "--at", name, *extra) == git(repo, "cat-file", "blob", f"{name}:{path}")
    run("cat", where, "none", code=1, says=b"nothing at this path", *extra)
    run("cat", where, "file0/x", code=1, says=b"makes no sense", *extra)
    run("cat", where, "file0", "--at", "nobranch", code=1, says=b"no such branch", *extra)


def changes(repo, where, extra=()):
    """Commits by gitfile are commits for git."""
    before = git(repo, "rev-parse", "main").strip()
    data = os.urandom(200_000)
    made = run("put", where, "new/folder/data", "-", *ME, *extra, data=data).strip()
    assert git(repo, "rev-parse", "main").strip() == made and git(repo, "rev-parse", "main^").strip() == before
    assert git(repo, "cat-file", "blob", "main:new/folder/data") == data
    assert git(repo, "diff-tree", "-r", "--name-status", "main^", "main") == b"A\tnew/folder/data\n"
    assert git(repo, "log", "-1", "--format=%an %ae %s", "main") == b"Bo bo@example.org Changed\n"
    run("put", where, "run.sh", "-", *ME, *extra, data=b"#!/bin/sh\ntrue\n")
    assert git(repo, "ls-tree", "main", "run.sh").startswith(b"100755 ")
    assert run("put", where, "run.sh", "-", *ME, *extra, data=b"#!/bin/sh\ntrue\n", says=b"nothing changes") == b""
    run("rm", where, "docs", *ME, *extra)
    assert b"docs" not in git(repo, "ls-tree", "--name-only", "main")
    run("put", where, "file0", "-", *ME, "--at", "side/one", *extra, data=b"side\n")
    assert git(repo, "cat-file", "blob", "side/one:file0") == b"side\n"
    run("put", where, "../x", "-", *ME, *extra, code=1, says=b"makes no sense")
    run("put", where, ".git/config", "-", *ME, *extra, code=1, says=b"makes no sense")
    run("put", where, "file0", "-", *ME, "--at", "v1", *extra, code=1, says=b"needs a branch")
    git(repo, "fsck", "--strict", "--full")


def lose(repo, name):
    """Takes the object with this name out of a bare repository."""
    packs = repo / "objects/pack"
    kept = [(file, file.read_bytes()) for file in packs.glob("*.pack")]
    for file in packs.iterdir():
        file.chmod(0o644)
        file.unlink()
    for _, data in kept:
        git(repo, "unpack-objects", "-q", data=data)
    lost = git(repo, "rev-parse", name).decode().strip()
    (repo / "objects" / lost[:2] / lost[2:]).unlink()


def without_files(repo, where, extra=(), sign_in=()):
    """The same with a server that can leave out files. Then one file is lost there: every other one can still be read and changed, so the
    lost one wasn't asked for."""
    git(repo, "config", "uploadpack.allowFilter", "true")
    git(repo, "config", "uploadpack.allowAnySHA1InWant", "true")
    same(repo, where, extra)
    run("put", where, "big/lost", "-", *ME, *extra, *sign_in, data=os.urandom(100_000))
    lose(repo, "main:big/lost")
    assert run("ls", where, "big", *extra).endswith(b"\tlost\n")
    assert run("cat", where, "file2", *extra) == b"2\n"
    run("cat", where, "big/lost", *extra, code=1)
    run("put", where, "big/other", "-", *ME, *extra, *sign_in, data=b"other\n")
    assert run("cat", where, "big/other", *extra) == b"other\n"
    # A server that allows less than it seems to. Over SSH, all files are fetched then.
    if where.startswith("ssh:"):
        git(repo, "config", "uploadpack.allowAnySHA1InWant", "false")
        git(repo, "config", "uploadpack.allowTipSHA1InWant", "true")
        git(repo, "config", "uploadpack.allowReachableSHA1InWant", "true")
        run("rm", where, "big", *ME, *extra)
        assert run("cat", where, "file2", *extra) == b"2\n"
        return
    # Without the filter, the same server can't send this commit.
    git(repo, "config", "uploadpack.allowFilter", "false")
    run("cat", where, "file2", *extra, code=1)


def here(folder):
    for form in ("sha1", "sha256"):
        repo = filled(folder / form, form)
        # A clone that borrows its objects.
        git(folder, "clone", "-q", "--bare", "--shared", str(repo), f"{form}-bare")
        names = dict(line.split(b"\t")[::-1] for line in run("refs", repo).splitlines())
        told = [line.split(b" ") for line in git(repo, "for-each-ref", "--format=%(refname) %(objectname)").splitlines()]
        assert names == dict(told) | {b"HEAD": git(repo, "rev-parse", "HEAD").strip()}
        same(repo, repo)
        same(repo, repo / ".git")
        changes(repo, repo)
        # Another worktree.
        git(repo, "worktree", "add", "-q", str(folder / f"{form}-tree"), "side/one")
        assert run("cat", folder / f"{form}-tree", "file0") == b"side\n"
        same(folder / f"{form}-bare", folder / f"{form}-bare")
        changes(folder / f"{form}-bare", folder / f"{form}-bare")
        # A repository that lacks one file.
        part = folder / f"{form}-part"
        git(folder, "clone", "-q", "--bare", "--no-local", str(repo), str(part))
        lose(part, "main:file1")
        run("cat", part, "file1", code=1, says=b"an object isn't here")
        assert run("cat", part, "file2") == b"2\n"
        # A lock of somebody else, and an empty repository.
        lock = repo / ".git/refs/heads/main.lock"
        lock.touch()
        run("put", repo, "file1", "-", *ME, data=b"x\n", code=1, says=b"somebody else is changing")
        lock.unlink()
        empty = folder / f"{form}-empty"
        git(folder, "init", "-q", "-b", "main", f"--object-format={form}", str(empty))
        assert run("ls", empty) == b""
        run("put", empty, "a/b", "-", *ME, data=b"first\n")
        assert git(empty, "cat-file", "blob", "main:a/b") == b"first\n"
        run("rm", empty, "a", *ME)
        assert git(empty, "ls-tree", "main") == b"" and run("ls", empty) == b""
        git(empty, "fsck", "--strict")
    # A changed byte in a loose object is found.
    repo = folder / "sha1"
    name = git(repo, "rev-parse", "main:run.sh").decode().strip()
    file = repo / ".git/objects" / name[:2] / name[2:]
    file.chmod(0o644)
    data = bytearray(file.read_bytes())
    data[len(data) // 2] ^= 1
    file.write_bytes(data)
    run("cat", repo, "run.sh", code=1, says=b"damaged")
    run("ls", folder, code=1, says=b"no git repository")
    if git(folder, "version").split()[2] >= b"2.45":
        git(folder, "init", "-q", "--ref-format=reftable", "tables")
        run("ls", folder / "tables", code=1, says=b"reftables")


def ssh(folder):
    for name in ("host", "me"):
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(folder / name)], check=True)
    shutil.copy(folder / "me.pub", folder / "authorized")
    with socket.socket() as one:
        one.bind(("127.0.0.1", 0))
        port = one.getsockname()[1]
    (folder / "sshd.conf").write_text(f"Port {port}\nListenAddress 127.0.0.1\nHostKey {folder}/host\nAuthorizedKeysFile {folder}/authorized\n"
                                      "StrictModes no\nPidFile none\nPasswordAuthentication no\nKbdInteractiveAuthentication no\nUsePAM no\n")
    known = folder / "known"
    known.write_text(f"[127.0.0.1]:{port} {(folder / 'host.pub').read_text()}")
    server = subprocess.Popen([shutil.which("sshd") or "/usr/sbin/sshd", "-D", "-e", "-f", str(folder / "sshd.conf")], stderr=subprocess.DEVNULL)
    try:
        wait(port)
        extra = ["-i", folder / "me", "--known-hosts", known, "--config", "none"]
        user = subprocess.check_output(["id", "-un"], text=True).strip()
        for form in ("sha1", "sha256"):
            bare = folder / f"{form}.git"
            git(folder, "clone", "-q", "--bare", str(filled(folder / f"{form}-work", form)), str(bare))
            where = f"ssh://{user}@127.0.0.1:{port}{bare}"
            assert run("refs", where, *extra) == git(folder, "ls-remote", str(bare))
            same(bare, where, extra)
            other = folder / f"{form}-other.git"
            git(folder, "clone", "-q", "--bare", str(bare), str(other))
            changes(bare, where, extra)
            without_files(other, f"ssh://{user}@127.0.0.1:{port}{other}", extra)
            empty = folder / f"{form}-empty.git"
            git(folder, "init", "-q", "--bare", "-b", "main", f"--object-format={form}", str(empty))
            if form == "sha1":  # With version 0, an empty SHA-256 repository is told as such only by newer versions of git.
                run("put", f"ssh://{user}@127.0.0.1:{port}{empty}", "a/b", "-", *ME, *extra, data=b"first\n")
                assert git(empty, "cat-file", "blob", "main:a/b") == b"first\n"
        run("refs", f"ssh://{user}@127.0.0.1:{port}{folder}/none.git", *extra, code=1)
        # A server that refuses the push says why.
        hook = folder / "sha1.git/hooks/pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\necho not today >&2\nexit 1\n")
        hook.chmod(0o755)
        run("put", f"ssh://{user}@127.0.0.1:{port}{folder}/sha1.git", "z", "-", *ME, *extra, data=b"z\n", code=1, says=b"pre-receive hook declined")
        known.write_text(f"[127.0.0.1]:{port} {(folder / 'me.pub').read_text()}")
        run("refs", f"ssh://{user}@127.0.0.1:{port}{folder}/sha1.git", *extra, code=1)
    finally:
        server.terminate()
        server.wait()


def wait(port):
    for _ in range(100):
        try:
            socket.create_connection(("127.0.0.1", port), 1).close()
            return
        except OSError:
            time.sleep(0.05)
    raise SystemExit("the server doesn't start")


def least(where, tag, whole, scratch):
    """What cat writes, and how many KB of memory it took."""
    note = scratch.parent / "note"
    done = subprocess.run(["/usr/bin/time", "-f", "%M", "-o", str(note), TOOL, "cat", str(where), "long", "--at", tag, "--whole", str(whole)],
                          capture_output=True, env=ENV | {"TMPDIR": str(scratch)}, timeout=60)
    assert done.returncode == 0, done.stderr
    return done.stdout, int(note.read_text())


def long(folder):
    """Files that are read in pieces: loose, packed, and as differences of differences."""
    global count
    for form in ("sha1", "sha256"):
        repo = folder / form
        repo.mkdir()
        git(repo, "init", "-q", "-b", "main", f"--object-format={form}")
        # Half of it can't be packed any shorter. Each version is nearest to the one before, so that differences build on each other.
        noise, text = os.urandom(12 << 20), b"".join(b"line %d\n" % i for i in range(1_000_000))
        right = {}
        for k in range(5):
            noise = noise[: k << 20] + os.urandom(700_000) + noise[(k << 20) + 700_000 :]
            data = b"new %d\n" % k * (k * 1000) + noise[6 << 20 :] + text[: 9_000_000 + k] + noise[: 6 << 20] + text[9_000_000:]
            (repo / "long").write_bytes(data)
            git(repo, "add", "long")
            git(repo, "commit", "-q", "-m", f"v{k}")
            git(repo, "tag", f"v{k}")
            right[f"v{k}"] = data
        scratch = folder / f"{form}-scratch"
        scratch.mkdir()
        for state in ("loose", "packed"):
            if state == "packed":
                git(repo, "config", "repack.useDeltaBaseOffset", "true" if form == "sha1" else "false")
                git(repo, "repack", "-q", "-a", "-d", "-f", "--depth=10", "--window=10")
                git(repo, "prune-packed")
                index = next((repo / ".git/objects/pack").glob("*.idx"))
                depths = [int(row.split()[5]) for row in git(repo, "verify-pack", "-v", str(index)).splitlines() if len(row.split()) == 7 and row.split()[1] == b"blob"]
                assert max(depths) >= 3, depths
            for tag, data in right.items():
                for whole in (0, 16, 2000):
                    got, kilobytes = least(repo, tag, whole, scratch)
                    count += 1
                    assert got == data, (form, state, tag, whole, len(got), len(data))
                    assert whole == 2000 or kilobytes < 9000, (form, state, tag, whole, kilobytes)
                    print(f"{form} {state} {tag} --whole {whole}: {kilobytes} KB", flush=True) if tag == "v0" or tag == "v4" else None
            assert list(scratch.iterdir()) == []
        can_trace = shutil.which("strace") and subprocess.run(["strace", "-o", "/dev/null", "true"], capture_output=True).returncode == 0
        print("files without a name:", "refused by strace" if can_trace else "not refused, since strace isn't here or not allowed", flush=True)
        if can_trace:
            # A file system that can't make files without a name.
            injected = 0
            for tag, data in right.items():
                note = folder / "calls"
                done = subprocess.run(["strace", "-o", str(note), "-P", str(scratch), "-e", "trace=openat", "-e", "inject=openat:error=EOPNOTSUPP", TOOL, "cat",
                                       str(repo), "long", "--at", tag, "--whole", "0"], capture_output=True, env=ENV | {"TMPDIR": str(scratch)}, timeout=60)
                count += 1
                assert done.returncode == 0 and done.stdout == data, done.stderr
                injected += note.read_text().count("INJECTED")
            assert injected >= 3, injected
            assert list(scratch.iterdir()) == []
        # Without a folder for the temporary files, only what isn't a difference can be read.
        results = [subprocess.run([TOOL, "cat", str(repo), "long", "--at", tag, "--whole", "0"], capture_output=True, env=ENV | {"TMPDIR": "/no/such"}).returncode
                   for tag in right]
        assert 1 in results and 0 in results, results
        run("cat", repo, "none", "--whole", "0", code=1, says=b"nothing at this path")
        # Loose files that other programs could have written: not compressed, and with 900 empty blocks in front, so that the length comes late.
        for text in (b"", b"short\n", right["v2"]):
            whole_text = b"blob %d\0" % len(text) + text
            name = hashlib.new(form, whole_text).hexdigest()
            pressed = zlib.compress(whole_text, 6)
            for file in (zlib.compress(whole_text, 0), pressed[:2] + b"\0\0\0\xff\xff" * 900 + pressed[2:]):
                odd = folder / f"{form}-odd"
                shutil.rmtree(odd, ignore_errors=True)
                git(folder, "init", "-q", "-b", "main", f"--object-format={form}", str(odd))
                (odd / "long").write_bytes(text)
                git(odd, "add", "long")
                git(odd, "commit", "-q", "-m", "odd")
                place = odd / ".git/objects" / name[:2] / name[2:]
                place.chmod(0o644)
                place.write_bytes(file)
                for whole in ("0", "16", "2000"):
                    assert run("cat", odd, "long", "--whole", whole) == text, (form, len(text), whole)
                place.write_bytes(file[:-9] if len(file) < 9000 else file[: len(file) // 2])
                for whole in ("0", "16", "2000"):
                    run("cat", odd, "long", "--whole", whole, code=1, says=b"damaged")
        # One wrong bit in the middle of the long file's stream: whatever is written, it isn't said to be right.
        pack = index.with_suffix(".pack")
        pack.chmod(0o644)
        old = pack.read_bytes()
        rows = [row.split() for row in git(repo, "verify-pack", "-v", str(index)).splitlines()]
        place = max((int(row[2]), int(row[3]), int(row[4])) for row in rows if len(row) in (5, 7) and row[1] == b"blob")
        for at in (place[2] + place[1] // 2, place[2] + place[1] - 30):
            with open(pack, "r+b") as file:
                file.seek(at)
                file.write(bytes([old[at] ^ 4]))
            for tag in right:
                run("cat", repo, "long", "--at", tag, "--whole", "0", code=1, says=b"damaged")
            pack.write_bytes(old)
        run("cat", repo, "long", "--whole", "0")


def framed(kind, data):
    full = b"%s %d\0" % (kind, len(data)) + data
    return hashlib.sha1(full).hexdigest(), full


def made_by_hand(folder, data, packed):
    """A repository with one commit whose file `x` is `data`, written without git, which refuses such files."""
    repo = folder / ("packed" if packed else "loose")
    git(folder, "init", "-q", "-b", "main", str(repo))
    blob = framed(b"blob", data)
    tree = framed(b"tree", b"100644 x\0" + bytes.fromhex(blob[0]))
    commit = framed(b"commit", b"tree %s\nauthor A <a@example.org> 0 +0000\ncommitter A <a@example.org> 0 +0000\n\nm\n" % tree[0].encode())
    objects = repo / ".git/objects"
    if not packed:
        for name, full in (blob, tree, commit):
            (objects / name[:2]).mkdir(exist_ok=True)
            (objects / name[:2] / name[2:]).write_bytes(zlib.compress(full))
    else:
        # A pack of version 2 without differences, and its index of version 2.
        body, rows = b"PACK" + (2).to_bytes(4, "big") + (3).to_bytes(4, "big"), []
        for (name, full), kind in ((blob, 3), (tree, 2), (commit, 1)):
            data_ = full[full.index(b"\0") + 1:]
            n, head = len(data_), []
            head.append((kind << 4) | (n & 15) | (128 if n >> 4 else 0))
            n >>= 4
            while n:
                head.append((n & 127) | (128 if n >> 7 else 0))
                n >>= 7
            entry = bytes(head) + zlib.compress(data_)
            rows.append((bytes.fromhex(name), zlib.crc32(entry), len(body)))
            body += entry
        body += hashlib.sha1(body).digest()
        rows.sort()
        index = b"\377tOc" + (2).to_bytes(4, "big")
        index += b"".join(sum(1 for r in rows if r[0][0] <= i).to_bytes(4, "big") for i in range(256))
        index += b"".join(r[0] for r in rows) + b"".join(r[1].to_bytes(4, "big") for r in rows) + b"".join(r[2].to_bytes(4, "big") for r in rows)
        index += body[-20:]
        index += hashlib.sha1(index).digest()
        (objects / "pack" / ("pack-%s.pack" % body[-20:].hex())).write_bytes(body)
        (objects / "pack" / ("pack-%s.idx" % body[-20:].hex())).write_bytes(index)
    (repo / ".git/refs/heads/main").write_text(commit[0] + "\n")
    return repo


def collisions(folder):
    """The files made to collide on SHA-1. As files, crypto/sha1dc finds the attack in them (SHA1DC_TRY is tools/sha1dc_try). As git's
    objects they aren't attacks: the head that git puts in front, such as `blob 422435`, moves their blocks, so the two files have other ids,
    and git, which has the same check, takes them. So gitfile has to take them too, loose and packed, whole and in pieces."""
    there = pathlib.Path(os.environ["SHA1_COLLISIONS"])
    names = ["shattered-1.pdf", "shattered-2.pdf", "sha-mbles-1.bin", "sha-mbles-2.bin"]
    files = {name: (there / name).read_bytes() for name in names}
    for one, two in ((names[0], names[1]), (names[2], names[3])):
        assert hashlib.sha1(files[one]).digest() == hashlib.sha1(files[two]).digest() and files[one] != files[two]
    global count
    for name, data in files.items():
        done = subprocess.run([os.environ["SHA1DC_TRY"]], input=data, capture_output=True)
        count += 1
        assert done.returncode == 1 and done.stdout == hashlib.sha1(data).hexdigest().encode() + b"\n", (name, done.returncode, done.stdout)
        # One bit changed where the two files first differ, in the block that collides: no attack, and the same SHA-1 as hashlib's.
        other = files[names[names.index(name) ^ 1]]
        first = next(i for i in range(len(data)) if data[i] != other[i])
        changed = bytearray(data)
        changed[first] ^= 1
        done = subprocess.run([os.environ["SHA1DC_TRY"]], input=bytes(changed), capture_output=True)
        count += 1
        # What comes after the colliding blocks doesn't matter. In sha-mbles they reach the end of the file, so something is added there.
        assert subprocess.run([os.environ["SHA1DC_TRY"]], input=data + b"more", capture_output=True).returncode == 1
        assert done.returncode == 0 and done.stdout == hashlib.sha1(changed).hexdigest().encode() + b"\n", (name, done.returncode)
        own = framed(b"blob", data)[0].encode()
        assert subprocess.run(["git", "hash-object", "--stdin"], input=data, capture_output=True, env=ENV, check=True).stdout.strip() == own
        for form in ("sha1", "sha256"):
            repo = folder / f"{name}-{form}"
            git(folder, "init", "-q", "-b", "main", f"--object-format={form}", str(repo))
            (repo / "a").write_text("a\n")
            git(repo, "add", "a")
            git(repo, "commit", "-q", "-m", "a")
            run("put", repo, "x", "-", *ME, data=data)
            assert git(repo, "cat-file", "blob", "main:x") == data
            assert run("cat", repo, "x", "--whole", "0") == data
        for packed in (False, True):
            place = folder / f"{name}-by-hand"
            place.mkdir(exist_ok=True)
            repo = made_by_hand(place, data, packed)
            assert run("ls", repo).endswith(b"\tx\n")
            for whole in ("16", "0"):
                assert run("cat", repo, "x", "--whole", whole) == data
            assert git(repo, "cat-file", "blob", "main:x") == data
            shutil.rmtree(place)
    print("collisions: found in %d files, and their objects taken as git takes them" % len(files), flush=True)


def answer_names():
    """Says 127.0.0.1 for every name."""
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind(("127.0.0.1", 53))
    while True:
        ask, who = server.recvfrom(4096)
        end = 12
        while ask[end]:
            end += ask[end] + 1
        question = ask[12:end + 5]
        is_a = question[-4:-2] == b"\0\1"
        head = ask[:2] + b"\x81\x80\0\1" + (b"\0\1" if is_a else b"\0\0") + b"\0\0\0\0"
        server.sendto(head + question + (b"\xc0\x0c\0\1\0\1\0\0\0\x3c\0\4\x7f\0\0\1" if is_a else b""), who)


class Backend(http.server.BaseHTTPRequestHandler):
    """`git http-backend`, which takes a push only with a sign-in."""
    root = ""

    def serve(self):
        path, _, query = self.path.partition("?")
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        env = ENV | {"GIT_PROJECT_ROOT": self.root, "GIT_HTTP_EXPORT_ALL": "1", "PATH_INFO": path, "QUERY_STRING": query, "REQUEST_METHOD": self.command,
                     "CONTENT_TYPE": self.headers.get("Content-Type", ""), "GIT_PROTOCOL": self.headers.get("Git-Protocol", "")}
        if "git-receive-pack" in self.path:
            if self.headers.get("Authorization") != "Basic Ym86c2VjcmV0":
                self.send_response(401)
                self.send_header("WWW-Authenticate", 'Basic realm="git"')
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            env["REMOTE_USER"] = "bo"
        # What git complains about goes to standard error, for whoever looks for a fault.
        done = subprocess.run(["git", "http-backend"], input=body, stdout=subprocess.PIPE, env=env).stdout
        head, _, rest = done.partition(b"\r\n\r\n")
        fields = [line.split(": ", 1) for line in head.decode().split("\r\n")]
        self.send_response(int(dict(fields).get("Status", "200").split()[0]))
        for name, value in fields:
            if name != "Status":
                self.send_header(name, value)
        self.send_header("Content-Length", str(len(rest)))
        self.end_headers()
        self.wfile.write(rest)

    do_GET = do_POST = serve

    def log_message(self, *_):
        pass


def web(folder):
    if os.geteuid() != 0 or not (os.path.exists("/.dockerenv") or os.path.exists("/run/.containerenv")):
        raise SystemExit("web has to run as root in a container")
    pathlib.Path("/etc/resolv.conf").write_text("nameserver 127.0.0.1\n")
    threading.Thread(target=answer_names, daemon=True).start()
    (folder / "openssl.cnf").write_text("[req]\ndistinguished_name=name\n[name]\n")
    ssl_do = lambda *words: subprocess.run(["openssl", *words], cwd=folder, check=True, capture_output=True,
                                           env=ENV | {"OPENSSL_CONF": str(folder / "openssl.cnf")})
    ssl_do("req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes", "-keyout", "ca.key", "-out", "ca.pem", "-days", "2",
           "-subj", "/CN=Test root", "-addext", "basicConstraints=critical,CA:TRUE", "-addext", "keyUsage=critical,keyCertSign")
    ssl_do("req", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes", "-keyout", "site.key", "-out", "site.csr", "-subj", "/CN=git.example")
    (folder / "ext").write_text("subjectAltName=DNS:git.example\nbasicConstraints=CA:FALSE\nkeyUsage=digitalSignature\nextendedKeyUsage=serverAuth\n")
    ssl_do("x509", "-req", "-in", "site.csr", "-CA", "ca.pem", "-CAkey", "ca.key", "-days", "1", "-out", "site.pem", "-extfile", "ext")
    pathlib.Path("/etc/ssl/certs").mkdir(parents=True, exist_ok=True)
    shutil.copy(folder / "ca.pem", "/etc/ssl/certs/ca-certificates.crt")
    Backend.root = str(folder)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 443), Backend)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(folder / "site.pem", folder / "site.key")
    server.socket = context.wrap_socket(server.socket, server_side=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    (folder / "secret").write_text("bo:secret\n")
    for form in ("sha1", "sha256"):
        bare = folder / f"{form}.git"
        git(folder, "clone", "-q", "--bare", str(filled(folder / f"{form}-work", form)), str(bare))
        git(bare, "config", "http.receivepack", "true")
        where = f"https://git.example/{form}.git"
        assert run("refs", where) == git(folder, "ls-remote", str(bare))
        same(bare, where)
        other = folder / f"{form}-other.git"
        git(folder, "clone", "-q", "--bare", str(bare), str(other))
        git(other, "config", "http.receivepack", "true")
        changes(bare, where, ["--sign-in", folder / "secret"])
        without_files(other, f"https://git.example/{form}-other.git", sign_in=["--sign-in", folder / "secret"])
        run("put", where, "z", "-", *ME, data=b"z\n", code=1, says=b"wants a sign-in")
        empty = folder / f"{form}-empty.git"
        git(folder, "init", "-q", "--bare", "-b", "main", f"--object-format={form}", str(empty))
        git(empty, "config", "http.receivepack", "true")
        run("put", f"https://git.example/{form}-empty.git", "a/b", "-", *ME, "--sign-in", folder / "secret", data=b"first\n")
        assert git(empty, "cat-file", "blob", "main:a/b") == b"first\n"
    run("refs", "https://git.example/none.git", code=1, says=b"no such repository")
    run("refs", "http://git.example/sha1.git", code=1, says=b"over https or ssh")


for part in sys.argv[2:] or ["here", "ssh"]:
    with tempfile.TemporaryDirectory(prefix="gitfile-") as folder:
        {"here": here, "ssh": ssh, "long": long, "collisions": collisions, "web": web}[part](pathlib.Path(folder).resolve())
    print(f"{part}: ok, {count} runs so far", flush=True)
