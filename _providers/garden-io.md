---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Open-source command-line tool and engine that turns a Garden project configuration into a graph of Build, Deploy, Test, and Run actions and executes them locally or against remote Kubernetes clusters.
  name: Garden Core CLI
  slug: cli
- description: Provider that connects Garden to remote Kubernetes clusters for builds (in-cluster), deploys (manifests, kustomize, helm), tests, and runs. The primary integration surface for production-like environm
  name: Garden Kubernetes Provider
  slug: kubernetes-provider
- description: Provider optimized for local Kubernetes distributions (minikube, kind, k3s, Docker Desktop) so developers can run the same Garden project against a workstation cluster.
  name: Garden Local Kubernetes Provider
  slug: local-kubernetes-provider
- description: Provider for building, tagging, and publishing OCI container images used by other Garden actions.
  name: Garden Container Provider
  slug: container-provider
- description: Provider that runs arbitrary local commands as part of the Garden action graph, used for scripts, tooling, and shelling out to systems Garden does not natively model.
  name: Garden Exec Provider
  slug: exec-provider
- description: Provider that builds Java container images using Jib without a Docker daemon, integrated into the Garden action graph.
  name: Garden Jib Provider
  slug: jib-provider
- description: Provider that lets Garden invoke Terraform stacks as part of an environment, wiring outputs into downstream Garden actions.
  name: Garden Terraform Provider
  slug: terraform-provider
- description: Provider that lets Garden invoke Pulumi programs as part of an environment, wiring outputs into downstream Garden actions.
  name: Garden Pulumi Provider
  slug: pulumi-provider
- description: Hosted Garden control plane providing remote container builds, ephemeral preview environments, team-wide caching, secrets management, RBAC, SSO, audit logging, and dashboards on top of Garden Core. Pr
  name: Garden Cloud / Enterprise
  slug: cloud
artifact_total: 13
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/garden-io/garden/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/garden-io/garden/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/garden-io/garden/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/garden-io/garden/blob/main/CONTRIBUTING.md
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/garden-io/garden/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/garden-io/security/garden-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garden-io-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/garden-io
- group: company
  title: ''
  type: Website
  url: https://garden.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.garden.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/garden-io
- group: commercial
  href: https://artifacts.apis.io/garden-io/plans/garden-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/garden-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/garden-io/rate-limits/garden-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/garden-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/garden-io/finops/garden-io-finops.yml
  title: ''
  type: FinOps
  url: finops/garden-io-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://docs.garden.io/reference/providers
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.garden.io/llms.txt
created: '2026-05-23'
description: Garden is an open-source Kubernetes-native development and CI/CD platform. Garden Core, a declarative CLI and engine, models a project as a graph of Build, Deploy, Test, and Run actions powered by pluggable providers (kubernetes, local-kubernetes, container, exec, jib, helm, terraform, pulumi). Garden Cloud / Garden Enterprise add a hosted control plane for remote container builds, ephemeral preview environments, team dashboards, team-wide caching, secrets, RBAC, audit, and SSO. The CLI integrates with any CI system and IDE; teams use Garden to standardize how dev, preview, staging, and prod environments are built and deployed.
finops:
- has_sources: false
  method: generated
  name: Garden Finops
  primary_unit: ''
  service_category: API
  slug: garden-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/garden-io.png
layout: provider
modified: '2026-05-23'
name: Garden
nav: Providers
network: true
overview: 'Garden is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Kubernetes, Developer Tools, CI/CD, Platform Engineering, and DevOps.


  Garden''s developer surface includes documentation, GitHub presence, and 13 more developer resources.'
plans:
- name: Garden Plans Pricing
  plan_count: 1
  slug: garden-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Garden Rate Limits
  slug: garden-io-rate-limits
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    - against: base
      contribution: 7.01
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 14.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 85.0
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/garden-io/garden-io-2026-06-20T181648.png
security:
- kind: domain-security
  name: Garden Domain Security
  slug: garden-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: garden-io
tags:
- Kubernetes
- Developer Tools
- CI/CD
- Platform Engineering
- DevOps
- Preview Environments
website: https://garden.io/
---
