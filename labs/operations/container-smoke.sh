#!/usr/bin/env bash
# Isolated local/CI exercise; no registry push or cloud deployment.
set -euo pipefail
image="genesis-api:lab"
docker build -f labs/api/Dockerfile -t "$image" .
cid="$(docker run --detach --read-only --cap-drop=ALL --security-opt=no-new-privileges --memory=128m --cpus=0.5 -p 127.0.0.1::8765 "$image")"
trap 'docker rm -f "$cid" >/dev/null' EXIT
port="$(docker port "$cid" 8765/tcp | sed -n 's/^127\.0\.0\.1://p')"
[[ "$port" =~ ^[0-9]+$ ]]
base="http://127.0.0.1:$port"
for i in $(seq 1 30); do
  if curl -H 'Host: localhost:8765' --fail --silent --max-time 2 "$base/health" >/dev/null; then break; fi
  sleep 1
done
curl -H 'Host: localhost:8765' --fail --silent --max-time 5 "$base/health" | python3 -c 'import json,sys; assert json.load(sys.stdin)["status"]=="ok"'
curl -H 'Host: localhost:8765' --fail --silent --max-time 5 "$base/v1/graph" | python3 -c 'import json,sys; g=json.load(sys.stdin); assert len(g["nodes"])==20 and len(g["edges"])==14'
[[ "$(curl -H 'Host: localhost:8765' --silent --max-time 5 -o /dev/null -w '%{http_code}' -X POST "$base/v1/claims")" == "405" ]]
[[ "$(docker inspect --format '{{.Config.User}}' "$cid")" == "65532:65532" ]]
[[ "$(docker inspect --format '{{.HostConfig.ReadonlyRootfs}}' "$cid")" == "true" ]]
echo 'PASS: container health, graph, write rejection, non-root identity, read-only root'
