# secretfetch: a server's keys from a cloud's secret manager

`secretfetch` asks Google Secret Manager, AWS Secrets Manager, OpenBao or Vault for secrets, such as a TLS key with its certificates, and writes them to files. It has no password
of its own to keep: a machine or a container of the cloud proves who it is by what the cloud gives it.

```sh
bazel build //cloud/secretfetch
cd /run/keys && secretfetch /etc/secretfetch/web.json
```

It writes only into the folder that it is started in, which should be one in memory. The exit status is 0 once every file has its secret.

- **It changes nothing until all secrets are there.** Then it writes each new file beside the old one, waits until it is on the disk, and renames it. If a cloud can't be reached, or what it has
  is no use, the old files stay.
- **A secret that hasn't changed** isn't written again, so nothing that watches the folder starts for nothing.
- **It tries three times** within some seconds if there is no answer, or if the service is busy. A refusal is final, and it says the service's own word for it. No message has any part of a secret.
- **What is proved** about the program: which system calls it can make, that it never panics, that each file that it creates, changes or renames has a plain name in its folder, and that
  it connects only to port 53, 443 or 8200, or to port 80 of the clouds' metadata servers. That what it writes is what the service sent is tested, not proved.

## The configuration

```json
{
  "from": "google",
  "secrets": [
    {"name": "projects/shop/secrets/web-tls", "file": "web.pem", "tls": true}
  ]
}
```

| Key | What |
|---|---|
| `from` | `google`, `aws`, or `vault` for OpenBao and Vault |
| `secrets` | Up to 8, each with the keys below |
| `every_minutes` | Stay, and fetch again after so many minutes, or after one if it failed. Without it the program ends after the first time |
| `roots` | A PEM file with the root certificates to trust, instead of the system's |
| `credentials` | For `google` and `aws`, outside of their clouds: a file to sign in with |
| `region` | For `aws` |
| `address`, `namespace` and the keys to sign in | For `vault` |

| Of a secret | What |
|---|---|
| `name` | Google: `projects/P/secrets/S`, with `/versions/3` for one version instead of the latest, and with `/locations/L` after the project for a regional one. AWS: its name or its ARN. OpenBao and Vault: its path in the API, `MOUNT/data/NAME` in version 2 of the KV store and `MOUNT/NAME` in version 1 |
| `file` | The file to write, a plain name of letters, digits, `-`, `_` and `.` |
| `field` | One field of it. For Google and AWS the secret then has to be a JSON object. For OpenBao and Vault it is always needed |
| `base64` | `true` if it is stored in base64 |
| `tls` | `true` if it has to be one private key, and certificates of which the first is for that key. Anything else is refused, so a wrong upload never reaches a server |

A key that isn't here is refused.

**Keep a TLS key and its certificates in one secret,** as one PEM text with the key first. In two secrets one can be new while the other is still old. Our servers take ECDSA keys with P-256.

## Google Cloud

On a machine of Google Cloud, in Cloud Run and in GKE it signs in as the service account there. That one needs the role Secret Manager Secret Accessor for the secret, and an older VM the scope
`cloud-platform`. Elsewhere `credentials` names a key file of a service account, or the file of `gcloud auth application-default login`. Google's checksum of the secret is checked.

## AWS

It signs in with the role of the machine (EC2, by IMDSv2), of the task (ECS) or of the pod (EKS Pod Identity), which needs `secretsmanager:GetSecretValue` for the secret. Elsewhere `credentials` names
a JSON file with `AccessKeyId`, `SecretAccessKey` and, if there is one, `Token`. The region comes from the ARN, `region`, `AWS_REGION` or the machine, in this order. A container on EC2 reaches the machine's
metadata server only if the machine's hop limit is 2 or more.

Not supported: the older roles for service accounts of EKS (IRSA), keys in environment variables, and `~/.aws`.

## OpenBao and Vault

`address` is `https://HOST:8200` or `https://HOST`, with a name that DNS has. The server has to speak TLS 1.3. One of these signs in:

| Keys | How |
|---|---|
| `role`, and maybe `mount` and `jwt_file` | With a token of Kubernetes, or of another issuer. Without the others it is the pod's own token, at `auth/kubernetes` |
| `role_id`, `secret_id_file`, and maybe `mount` | With an AppRole, at `auth/approle` if there is no `mount` |
| `token_file` | With a token that something else keeps valid |

A token that it got by signing in is revoked at the end. It isn't asked for a new one before that, so a role with a life of a few minutes is enough.

## On a machine with systemd

This fetches a key at each start and every hour into a [sealed folder](../../deploy/sealed/README.md): in memory, with an encrypted copy on the disk, so that the servers also start while the cloud can't be
reached. Each new version reaches the servers by itself.

```sh
sudo useradd --system --home-dir / --shell /usr/sbin/nologin secretfetch
sudo install -m 0755 secretfetch /usr/local/libexec/
sudo install -m 0644 secretfetch@.service secretfetch@.timer /etc/systemd/system/
sudo install -D -m 0644 web.json /etc/secretfetch/web.json
echo OWNER=secretfetch | sudo tee /etc/sealed/web.conf
sudo systemctl daemon-reload
sudo systemctl enable --now sealed@web secretfetch@web.timer
```

`rexecd` then has `secrets: "/run/sealed/web/web.pem"`. For servers that run on, such as the HTTP/3 one, `CHANGED` in `/etc/sealed/web.conf` tells `rexecd`, as that guide shows.

If it needs a file to sign in, let systemd keep it encrypted, by `systemctl edit secretfetch@web`:

```ini
[Service]
LoadCredentialEncrypted=google.json:/etc/secretfetch/google.json.cred
```

and `"credentials": "/run/credentials/secretfetch@web.service/google.json"`.

## In a container

With `every_minutes` it runs beside the server, and both share a folder in memory. In Kubernetes that is an `emptyDir` with `medium: Memory`, and `secretfetch` a sidecar with that folder as its
`workingDir`. The nameserver of the container has to have an IPv4 address.

## What it doesn't do

- **IPv6:** it connects by IPv4 only.
- **Rotation:** it takes whatever version the service calls the latest. When a certificate is due, something else has to put a new one there.
- **Protection from root:** root on the machine, and whoever can act as its service account or role, can read the same secrets. Give each machine a role for its own secrets only.

## The test

`test.sh` runs it against stand-ins for the three services (`stand_ins.py`), written from their documentation, in a VM that is thrown away. They check AWS's signature and Google's signed token
independently, with Python's library and OpenSSL.

```sh
sudo cloud/secretfetch/test.sh PROGRAMS --throwaway
```

It hasn't been tried with a real account of Google Cloud or AWS, nor with a real server of OpenBao or Vault.
