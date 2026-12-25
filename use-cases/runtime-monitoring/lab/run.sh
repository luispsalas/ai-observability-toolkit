#!/usr/bin/env bash
# The test behind the runtime monitoring page. Takes about 15 minutes. Use a Linux machine you can spare:
# Falco watches every program on it. Needs Docker, kind, kubectl and helm in ~/.local/bin or on the PATH.
#
# Before running, copy this folder to ~/falco-lab/t and create the cluster:
#   export KUBECONFIG=~/falco-lab/kubeconfig HELM_CONFIG_HOME=~/falco-lab/helm/c HELM_CACHE_HOME=~/falco-lab/helm/k HELM_DATA_HOME=~/falco-lab/helm/d
#   kind create cluster --name falco-lab --wait 120s
#   helm repo add falcosecurity https://falcosecurity.github.io/charts
#   kubectl create deployment nginx --image=nginx && kubectl apply -f ~/falco-lab/t/lab.yaml
# Results go to ~/falco-lab/t/out. Remove everything with: kind delete cluster --name falco-lab
#
# The kernel_update state fails only on a Linux version that has the change described on the page.
set -uo pipefail
B=$HOME/falco-lab; export PATH=$HOME/.local/bin:$PATH KUBECONFIG=$B/kubeconfig HELM_CONFIG_HOME=$B/helm/c HELM_CACHE_HOME=$B/helm/k HELM_DATA_HOME=$B/helm/d
cd $B/t; mkdir -p out; now(){ date -u +%Y-%m-%dT%H:%M:%S.%NZ; }
K="kubectl --context kind-falco-lab"; HL="helm --kube-context kind-falco-lab"
mark(){ echo "{\"state\":\"$1\",\"event\":\"$2\",\"n\":${3:-0},\"at\":\"$(now)\",\"value\":\"${4:-}\"}" >> out/marks.jsonl; }
fp(){ $K get pod -n falco -l app.kubernetes.io/name=falco -o jsonpath='{.items[0].metadata.name}' 2>/dev/null; }
deploy(){ $HL upgrade --install falco falcosecurity/falco -n falco --create-namespace --version ${CV:-9.2.2} -f values-base.yaml -f v-$1.yaml >out/helm-$1.log 2>&1 || { echo "HELM FAILED $1"; tail -3 out/helm-$1.log; }
  [ $1 = kernel_update ] && { sleep 60; return; }
  $K rollout status ds/falco -n falco --timeout=120s >/dev/null || { echo "NOT READY $1"; exit 1; }
  for _ in $(seq 60); do $K logs -n falco "$(fp)" -c falco --tail=-1 2>/dev/null </dev/null | grep -q "Opening 'syscall' source" && break; sleep 1; done; sleep 6; }
X(){ $K exec "$NG" -- sh -c "$1" </dev/null >/dev/null 2>&1; }
probe(){ s=$1; NG=$($K get pod -l app=nginx --field-selector=status.phase=Running -o jsonpath='{.items[0].metadata.name}')
  X 'mkdir -p /srv/www'; LIVE=/usr/share/nginx/html; [ $s = site_moved ] && LIVE=/srv/www
  mark $s start; sleep 16
  for n in 1 2 3 4 5; do
    mark $s known_file $n; X 'cat /etc/shadow'; sleep 1.5
    mark $s harmless $n; X "echo x > /tmp/ok$n"; sleep 1.5
    mark $s known_web $n; X "echo x > /usr/share/nginx/html/check$n.html"; sleep 1.5
    mark $s real_tamper $n; X "echo x > $LIVE/index$n.html"; sleep 1.5
  done; sleep 4; mark $s end
  mark $s ready 0 "$($K get pod -n falco -l app.kubernetes.io/name=falco -o jsonpath='{.items[*].status.containerStatuses[?(@.name=="falco")].ready}')"
  mark $s healthz 0 "$($K get --raw /api/v1/namespaces/falco/pods/$(fp):8765/proxy/healthz 2>&1 | tr -d '"\n ' | cut -c1-60)"
  $K logs -n falco "$(fp)" -c falco --tail=-1 </dev/null > out/falco-$s.log 2>&1; X 'rm -f /tmp/ok* /usr/share/nginx/html/check* /usr/share/nginx/html/index?.html; rm -rf /srv/www'; echo "$s done $(wc -l < out/falco-$s.log)"; }
: > out/marks.jsonl; rm -f out/falco-*.log
for s in rule_off wide_exception severity_cut site_moved healthy; do deploy $s; probe $s; done
# healthy configuration is now running: quiet, then routine work, then the agent
mark routine quiet_start; sleep 90; mark routine quiet_end
for n in $(seq 10); do mark routine restart $n; $K delete pod -l app=nginx --wait=true >/dev/null </dev/null; $K rollout status deploy/nginx --timeout=60s >/dev/null; sleep 4; done; mark routine end
$K create configmap agent-code --from-file=agent.py >/dev/null; mark agent start; $K apply -f agent-pod.yaml >/dev/null
for _ in $(seq 150); do $K logs agent 2>/dev/null </dev/null | grep -q FINISHED && break; sleep 2; done; sleep 5; mark agent end
$K logs agent </dev/null > out/agent.jsonl; $K logs -n falco "$(fp)" -c falco --tail=-1 </dev/null > out/falco-routine-agent.log
CV=9.2.0 deploy kernel_update; probe kernel_update
$K patch ds falco -n falco -p '{"spec":{"template":{"spec":{"nodeSelector":{"lab":"none"}}}}}' >/dev/null; sleep 12; probe stopped
docker inspect falco-lab-control-plane --format '{{.Id}}' > out/node-id.txt; $K version > out/version.txt 2>&1
echo "RUN COMPLETE $(now)"
