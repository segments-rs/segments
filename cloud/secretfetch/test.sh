#!/bin/bash
# SPDX-FileCopyrightText: 2026 Andrii Co.
# SPDX-License-Identifier: PolyForm-Small-Business-1.0.0

# Tries secretfetch against stand-ins for Google Cloud, AWS and OpenBao, on a machine that is thrown away afterwards: a VM with
# systemd and without a network of its own that matters, as root.
#
#   test.sh PROGRAMS --throwaway     PROGRAMS has secretfetch, rexecd and rattle_web_tls
#
# It answers DNS itself and takes the addresses of the clouds' metadata servers, so nothing goes to the real ones.
set -uo pipefail
export LC_ALL=C
[ $# = 2 ] && [ "$2" = --throwaway ] && [ "$(id -u)" = 0 ] || { echo "usage: sudo test.sh PROGRAMS --throwaway" >&2; exit 2; }
programs=$(cd "$1" && pwd) here=$(cd "$(dirname "$0")" && pwd)
[ ! -e /var/lib/sealed ] && [ ! -e /etc/rexecd ] || { echo "test.sh: this machine isn't new" >&2; exit 2; }
T=/root/secretfetch-test W=/root/secretfetch-test/work F=/run/sealed/web
bad=0 count=0
check() { count=$((count + 1)); if eval "$2"; then echo "ok   $1"; else echo "BAD  $1"; bad=1; [ -s $T/said ] && sed 's/^/       /' $T/said; fi; }
until_() { for _ in $(seq 100); do eval "$1" && return 0; sleep 0.1; done; return 1; }
umask 077; mkdir -p $T/cloud $W; cd $T || exit 1

# ---- The keys, the clouds and their names.
identity() { # NAME FILE: a key and its certificate, in one PEM file.
    openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=$1" -addext "subjectAltName=DNS:$1" -days 30 -keyout k.pem -out c.pem 2> /dev/null
    cat k.pem c.pem > "$2"
}
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=Test CA" -days 30 -keyout ca.key -out roots.pem \
    -addext basicConstraints=critical,CA:TRUE -addext keyUsage=critical,keyCertSign 2> /dev/null
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=Another CA" -days 30 -keyout other.key -out others.pem \
    -addext basicConstraints=critical,CA:TRUE -addext keyUsage=critical,keyCertSign 2> /dev/null
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=clouds" -keyout cloud/key.pem -out cloud.csr 2> /dev/null
openssl x509 -req -in cloud.csr -CA roots.pem -CAkey ca.key -days 30 -out cloud/cert.pem -extfile <(echo "subjectAltName=DNS:secretmanager.googleapis.com,\
DNS:secretmanager.europe-west1.rep.googleapis.com,DNS:oauth2.googleapis.com,DNS:secretsmanager.eu-west-1.amazonaws.com,DNS:bao.test
extendedKeyUsage=serverAuth") 2> /dev/null
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out account.key 2> /dev/null
openssl pkey -in account.key -pubout -out cloud/account.pub
python3 - <<'E'
import json
json.dump({"type": "service_account", "client_email": "fetch@shop.iam.gserviceaccount.com", "private_key_id": "kid1", "private_key": open("account.key").read(),
           "token_uri": "https://oauth2.googleapis.com/token"}, open("account.json", "w"))
json.dump({"type": "authorized_user", "client_id": "id", "client_secret": "s", "refresh_token": "1//r"}, open("user.json", "w"))
json.dump({"AccessKeyId": "AKIAIOSFODNN7EXAMPLE", "SecretAccessKey": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"}, open("keys.json", "w"))
E
printf 'pod.token' > pod; echo ci.token > ci; echo s-1 > secret_id; echo s.file > token
identity web.test cloud/secret; echo "a second one" > cloud/second
for a in 169.254.169.254 169.254.170.2 169.254.170.23; do ip addr add $a/32 dev lo; done
rm -f /etc/resolv.conf; echo "nameserver 127.0.0.77" > /etc/resolv.conf; chmod 644 /etc/resolv.conf
python3 "$here/stand_ins.py" $T/cloud 2> cloud.log & clouds=$!
trap 'kill $clouds 2> /dev/null' EXIT
until_ '[ -e cloud/ready ]' || { cat cloud.log; exit 1; }

fetch() { # Runs it with this configuration; what it said is in `said`.
    printf '%s' "$1" > config.json; shift
    (cd $W && env "$@" timeout 60 "$programs/secretfetch" $T/config.json) > said 2>&1
}
is() { cmp -s "$W/$1" "${2:-cloud/secret}"; }
clean() { rm -f $W/* cloud/trouble cloud/seen; }
R='"roots": "/root/secretfetch-test/roots.pem"'
GOOGLE="{\"from\": \"google\", $R, \"secrets\": [{\"name\": \"projects/shop/secrets/web\", \"file\": \"web.pem\", \"tls\": true}]}"
aws() { echo "{\"from\": \"aws\", $R, $2 \"secrets\": [{\"name\": \"$1\", \"file\": \"web.pem\"${3:-}}]}"; }
bao() { echo "{\"from\": \"vault\", $R, \"address\": \"https://bao.test$1\", $2, \"secrets\": [{\"name\": \"$3\", \"field\": \"${4:-pem}\", \"file\": \"web.pem\"${5:-}}]}"; }

# ---- Google.
check "Google, as the machine" 'fetch "$GOOGLE" && is web.pem && [ "$(stat -c "%a" $W/web.pem)" = 600 ] && [ "$(cat said)" = "secretfetch: web.pem is new" ]'
node=$(stat -c %i $W/web.pem)
check "the same secret again changes nothing and says nothing" 'fetch "$GOOGLE" && [ "$node" = "$(stat -c %i $W/web.pem)" ] && [ ! -s said ]'
clean; check "with a service account's key, from a region, in version 3" \
    'fetch "{\"from\": \"google\", $R, \"credentials\": \"$T/account.json\", \"secrets\": [{\"name\": \"projects/shop/locations/europe-west1/secrets/web/versions/3\", \"file\": \"web.pem\"}]}" && is web.pem && grep -q "^GET secretmanager.europe-west1.rep.googleapis.com" cloud/seen'
clean; check "with the login of gcloud" 'fetch "${GOOGLE/\"secrets\"/\"credentials\": \"$T/user.json\", \"secrets\"}" && is web.pem'
clean; echo chunked > cloud/trouble; check "an answer in chunks" 'fetch "$GOOGLE" && is web.pem'
# ---- AWS.
clean; check "AWS, as a machine of EC2, which also says the region" 'fetch "$(aws web "" "")" && is web.pem && grep -q placement/region cloud/seen'
clean; check "by an ARN, which has the region" 'fetch "$(aws arn:aws:secretsmanager:eu-west-1:123456789012:secret:web-a1b2c3 "" "")" && is web.pem && ! grep -q placement/region cloud/seen'
clean; check "as a container of ECS" 'fetch "$(aws web "" "")" AWS_REGION=eu-west-1 AWS_CONTAINER_CREDENTIALS_RELATIVE_URI=/v2/credentials/7 && is web.pem && ! grep -q latest cloud/seen'
clean; check "as a pod of EKS" 'fetch "$(aws web "" "")" AWS_REGION=eu-west-1 AWS_CONTAINER_CREDENTIALS_FULL_URI=http://169.254.170.23/v1/credentials AWS_CONTAINER_AUTHORIZATION_TOKEN_FILE=$T/pod && is web.pem && ! grep -q latest cloud/seen'
clean; check "but its token goes nowhere else" '! fetch "$(aws web "" "")" AWS_REGION=eu-west-1 AWS_CONTAINER_CREDENTIALS_FULL_URI=http://169.254.169.254/x AWS_CONTAINER_AUTHORIZATION_TOKEN_FILE=$T/pod && [ ! -e cloud/seen ]'
clean; check "with a user's key from a file, and one field of a secret" 'fetch "$(aws json "\"region\": \"eu-west-1\", \"credentials\": \"$T/keys.json\"," ", \"field\": \"pem\", \"tls\": true")" && is web.pem'
clean; check "a secret of bytes" 'fetch "$(aws bytes "\"region\": \"eu-west-1\"," "")" && is web.pem'
clean; check "one that isn't there: AWS's reason, at once" '! fetch "$(aws nothing "\"region\": \"eu-west-1\"," "")" && grep -q "nothing: the answer is 400, ResourceNotFoundException" said && [ "$(grep -c amazonaws cloud/seen)" = 1 ]'
# ---- OpenBao.
clean; mkdir -p /var/run/secrets/kubernetes.io/serviceaccount; cp pod /var/run/secrets/kubernetes.io/serviceaccount/token
check "OpenBao on port 8200, as a pod of Kubernetes, and its token is revoked" 'fetch "$(bao :8200 "\"role\": \"web\"" secret/data/web)" && is web.pem && tail -1 cloud/seen | grep -q "^POST bao.test:8200 /v1/auth/token/revoke-self"'
clean; check "on port 443, with another issuer's token" 'fetch "$(bao "" "\"role\": \"ci\", \"mount\": \"ci\", \"jwt_file\": \"$T/ci\"" secret/data/web)" && is web.pem'
clean; check "with an AppRole, from version 1 of the store, in base64" 'fetch "$(bao :8200 "\"role_id\": \"r-1\", \"secret_id_file\": \"$T/secret_id\"" kv/web b64 ", \"base64\": true")" && is web.pem'
clean; check "with a token, which isn't revoked, in a namespace" 'fetch "$(bao :8200 "\"token_file\": \"$T/token\", \"namespace\": \"shop/\"" team/data/web)" && is web.pem && ! grep -q revoke cloud/seen'
clean; check "a wrong role: OpenBao's reason" '! fetch "$(bao :8200 "\"role\": \"other\"" secret/data/web)" && grep -q "the answer is 403, permission denied" said'
clean; check "a field that isn't there, and the token is still revoked" '! fetch "$(bao :8200 "\"role\": \"web\"" secret/data/web nothing)" && grep -q "there is no such field" said && grep -q revoke cloud/seen'

# ---- What can go wrong. The file that is there has to stay.
clean; fetch "$GOOGLE"; cp cloud/secret good
stays() { is web.pem good && [ "$(ls $W)" = web.pem ]; }
new() { (umask 077; identity web.test cloud/secret); }
new; echo busy 2 > cloud/trouble; check "busy twice: the third attempt has it" 'fetch "$GOOGLE" && is web.pem'
cp $W/web.pem good; new
echo busy 9 > cloud/trouble; check "busy for longer" '! fetch "$GOOGLE" && stays && [ "$(grep -c "the answer is 503" said)" = 3 ]'
echo damaged > cloud/trouble; check "a wrong checksum" '! fetch "$GOOGLE" && stays && grep -q "does not match the service.s checksum" said'
echo cut > cloud/trouble; check "an answer that is cut off" '! fetch "$GOOGLE" && stays && grep -q "no whole answer" said'
echo nodns > cloud/trouble; check "no DNS" '! fetch "$GOOGLE" && stays && grep -q "DNS has no IPv4 address" said'
rm cloud/trouble
check "a server whose certificate leads to another root" '! fetch "${GOOGLE/roots.pem/others.pem}" && stays && grep -q "isn.t trusted" said'
check "one whose certificate has another name" '! fetch "$(bao "" "\"token_file\": \"$T/token\"" secret/data/web | sed s/bao.test/wrong.test/)" && stays && grep -q "isn.t trusted" said'
check "the system's own roots don't have the test's CA" '! fetch "${GOOGLE/$R,/}" && stays && grep -q "isn.t trusted" said'
cat ca.key > cloud/secret; cat good >> cloud/secret; check "two keys" '! fetch "$GOOGLE" && stays && grep -q "nothing changes here" said'
cat ca.key c.pem > cloud/secret; check "a key and another key's certificate" '! fetch "$GOOGLE" && stays'
head -c 300 good > cloud/secret; check "half a file" '! fetch "$GOOGLE" && stays'
: > cloud/secret; check "an empty secret" '! fetch "${GOOGLE/, \"tls\": true/}" && stays && grep -q "is empty" said'
new; TWO="${GOOGLE/\}]/\}, \{\"name\": \"projects/shop/secrets/NAME\", \"file\": \"second\"\}]}"
check "two secrets, the second refused: the first stays too" '! fetch "${TWO/NAME/none}" && stays && grep -q "403, PERMISSION_DENIED" said'
check "both there: both files" 'fetch "${TWO/NAME/second}" && is web.pem && is second cloud/second'
check "no message has a part of a secret" '! grep -qE "PRIVATE|a second one|ya29|SESSION|EXAMPLE" said'
clean
for wrong in '"file": "../web.pem"' '"file": "/etc/passwd"' '"file": ".hidden"' '"file": "web.new"' '"fil": "web.pem"' '"file": "web.pem", "tls": 1'; do
    check "refused: $wrong" '! fetch "${GOOGLE/\"file\": \"web.pem\"/$wrong}" && [ ! -e cloud/seen ] && [ -s said ]'
done
check "refused: a name that leads elsewhere" '! fetch "${GOOGLE/secrets\/web/secrets\/web\/..\/x}" && ! grep -q secretmanager cloud/seen'
ln -s /root/secretfetch-test/target $W/web.pem.new; check "a link in the folder isn't followed" '! fetch "$GOOGLE" && [ ! -e target ]'; clean

# ---- Again and again, as in a container.
new; printf '%s' "${GOOGLE/\"from\"/\"every_minutes\": 1, \"from\"}" > always.json
(cd $W && exec "$programs/secretfetch" $T/always.json) > said 2>&1 & always=$!
check "it stays, and has the secret at once" 'until_ "is web.pem" && kill -0 $always'
new; echo "busy 9" > cloud/trouble; sleep 72; rm cloud/trouble
check "busy at the next time, it goes on" 'kill -0 $always && ! is web.pem'
for _ in $(seq 75); do is web.pem && break; sleep 1; done
check "and has the new secret a minute later" 'is web.pem'; kill $always; clean

# ---- To the servers: the sealed folder, the timer and rexecd.
umask 022
useradd --system --home-dir / --shell /usr/sbin/nologin secretfetch
mkdir -p /etc/sealed /etc/rexecd /etc/secretfetch /srv/web /usr/local/libexec; echo hello > /srv/web/index.html
install -m 0755 "$here/../../deploy/sealed/sealed.sh" /usr/local/libexec/sealed
install -m 0755 "$programs/secretfetch" "$programs/rattle_web_tls" /usr/local/libexec/; install -m 0755 "$programs/rexecd" /usr/local/sbin/
install -m 0644 "$here"/secretfetch@.* "$here"/../../deploy/sealed/sealed@.service "$here"/../../rexec/daemon/rexecd.service /etc/systemd/system/
echo OWNER=secretfetch > /etc/sealed/web.conf
install -m 0644 roots.pem /etc/secretfetch/roots.pem
printf '%s' "${GOOGLE/$T/\/etc\/secretfetch}" > /etc/secretfetch/web.json
cat > /etc/rexecd/config.txtpb <<E
control: "/run/rexecd/control"
sockets { name: "https" listen { tcp: "127.0.0.1:8443" } }
services { name: "https" program: "/usr/local/libexec/rattle_web_tls" dir: "/srv/web" user: "nobody" sockets: "https" give: CONNECTION secrets: "$F/web.pem" }
E
served() { echo | openssl s_client -connect 127.0.0.1:8443 -servername web.test 2> /dev/null | openssl x509 -outform DER 2> /dev/null | sha256sum; }
wanted() { openssl x509 -in "$1" -outform DER | sha256sum; }
systemctl daemon-reload; systemctl enable -q --now sealed@web secretfetch@web.timer; : > said
check "the timer fetches at once, into the sealed folder" 'until_ "cmp -s $F/web.pem cloud/secret" || { journalctl -u secretfetch@web -n 20 --no-pager; false; }'
systemctl enable -q --now rexecd
check "the HTTPS server has the certificate" 'until_ "[ \"\$(served)\" = \"\$(wanted cloud/secret)\" ]"'
new; systemctl start secretfetch@web
check "and a new version of the secret, from the next connection on" 'until_ "[ \"\$(served)\" = \"\$(wanted cloud/secret)\" ]"'
cp cloud/secret good; echo rubbish > cloud/secret
check "a bad upload is refused, and the server keeps what it has" '! systemctl start secretfetch@web 2> /dev/null && [ "$(served)" = "$(wanted good)" ]'
until_ '/usr/local/libexec/sealed check web > /dev/null 2>&1'; kill $clouds; systemctl stop rexecd secretfetch@web.timer sealed@web; mv $F $T/away; rm -f /run/sealed/.web.*; rm -rf $T/away
systemctl start sealed@web rexecd
check "a start without any cloud: the servers have the encrypted copy" '! systemctl start secretfetch@web 2> /dev/null; until_ "[ \"\$(served)\" = \"\$(wanted good)\" ]"'
cp good cloud/secret; rm -f cloud/ready
python3 "$here/stand_ins.py" $T/cloud 2>> cloud.log & clouds=$!; until_ '[ -e cloud/ready ]'; new
check "once the cloud is back, it has the new secret within about a minute, by itself" 'for _ in $(seq 75); do cmp -s $F/web.pem cloud/secret && break; sleep 1; done; cmp -s $F/web.pem cloud/secret && until_ "[ \"\$(served)\" = \"\$(wanted cloud/secret)\" ]"'
grep -v BrokenPipe cloud.log | tail -5
echo "$count checks"
exit $bad
