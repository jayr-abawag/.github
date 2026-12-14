# .github

Personal reusable GitHub Actions library: composite actions + reusable
(`workflow_call`) workflows for Docker builds, Helm/K8s GitOps deploys,
Terraform, and Node CI.
Access requires user-level Actions access on this repo (per the probe finding).

## Layout

- `actions/docker/build` — buildx build (gha cache) → optional smoke → registry push
- `actions/helm/bump-values` — bump image tag in a values file and push (ArgoCD re-renders)
- `actions/k8s/deploy` — kustomize image bump + push in a manifests repo
- `actions/terraform/{init,plan,validate,apply,destroy}`
- `.github/workflows/docker-build.yml` — reusable build (build pipeline inlined;
  GitHub rejects same-repo step-level composites in cross-repo workflow_call)
- `.github/workflows/helm-deploy.yml` — reusable values-bump deploy, one GitHub
  Environment per call
- `.github/workflows/k8s-deploy.yml` — reusable kustomize bump deploy
- `.github/workflows/helm-app.yml` — orchestrator: build + one deploy job per
  `environments` entry (GitOps values-bump model)
- `.github/workflows/app-ci-cd.yml` — orchestrator: node-ci → docker-build →
  optional scan → direct-to-cluster deploy, with `runTests`/`runBuild`/
  `runScan`/`runDeploy` leg flags and flat deploy inputs (`service`, `namespace`,
  `replicaCount`, `environment`, `dry_run`, `configRef`)
- `.github/workflows/node-ci.yml` — Node install (yarn 4 / npm / pnpm) → lint → test
Provenance: copied from `Trei-Stacks/automation-config` (the
`templates/v3.0.0` line). Repo-dedicated workflows (CI, release, chart-publish,
fleet-monitor, update-release-notes) stay there.

## Usage

Callers must run `actions/checkout` first. Composites carry no credentials;
auth comes from env vars/inputs the caller maps from secrets:

```yaml
# reusable workflow (pin by SHA, never @main)
- uses: jayr-abawag/.github/.github/workflows/helm-app.yml@ae82811b5ed161c7ceb823e00a9815cc3b5d2a78

# composite (in your own workflow)
- uses: jayr-abawag/.github/actions/terraform/plan@ae82811b5ed161c7ceb823e00a9815cc3b5d2a78
```

Note: a reusable workflow that calls a same-repo composite from another repo
fails GitHub's startup validation — that is why the verb workflows inline the
pipeline and the composites are for in-repo consumers.
