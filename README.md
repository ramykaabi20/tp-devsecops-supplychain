# TP DevSecOps - Supply Chain logicielle & Policy-as-Code

Groupe : Rami Kaabi, Maryem Dammak, Mayar Chaabani

| Dossier | Contenu |
|---|---|
| `.github/workflows/devsecops.yml` | Pipeline : secret-scan (Gitleaks) -> iac-scan (Trivy/Checkov) -> SAST/SCA -> build, scan image, SBOM Syft, signature Cosign -> manifeste epingle par digest |
| `.pre-commit-config.yaml` | Hook local Gitleaks |
| `k8s/` | Manifestes durcis (non-root, read-only FS, drop ALL, limites, NetworkPolicy) |
| `secrets/webapp-secrets.yaml` | Secret chiffre SOPS / Age |
| `policies/` | ClusterPolicies Kyverno (verifyImages + durcissement) en mode Enforce |
| `cosign.pub` | Cle publique de verification des images |

Deploiement : `sops -d secrets/webapp-secrets.yaml | kubectl apply -f -` puis `kubectl apply -f <manifestes rendus par la CI>`.
