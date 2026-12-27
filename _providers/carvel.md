---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: ytt is a templating tool that understands YAML structure, letting you use familiar YAML constructs and Python-like language (Starlark) to template Kubernetes configuration. Supports overlays, data val
  name: ytt
  slug: ytt
- description: kapp is a CLI tool that installs, upgrades, and deletes multiple Kubernetes resources as a single application. It provides change set previews, resource ordering, and convergence detection for predict
  name: kapp
  slug: kapp
- description: kbld builds or references container images in Kubernetes configuration in an immutable way by resolving image tags to digests and optionally building images from source during the deployment pipeline.
  name: kbld
  slug: kbld
- description: imgpkg bundles and distributes application configuration and container images as OCI artifacts via Docker registries, enabling relocation across registries including air-gapped environments.
  name: imgpkg
  slug: imgpkg
- description: vendir declaratively states what files should be in a directory, syncing from upstream sources such as Git repositories, HTTP archives, Helm charts, and OCI images. Enables reproducible vendored confi
  name: vendir
  slug: vendir
- description: kapp-controller is a Kubernetes controller that provides GitOps-style continuous delivery for applications and packages using Carvel tools. It introduces PackageRepository, Package, PackageInstall, an
  name: kapp-controller
  slug: kapp-controller
- description: secretgen-controller provides CRDs to generate Kubernetes Secrets, export and import secrets across namespaces, and manage certificate and password creation declaratively.
  name: secretgen-controller
  slug: secretgen-controller
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/carvel/finops/carvel-finops.yml
  title: ''
  type: FinOps
  url: finops/carvel-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/carvel-dev/ytt/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/carvel-dev/ytt/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/carvel-dev/ytt/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/carvel-dev/ytt/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/carvel-dev/ytt/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/carvel-dev/ytt/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/carvel/security/carvel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carvel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carvel.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://carvel.dev/shared/docs/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carvel-dev
- group: company
  title: ''
  type: Blog
  url: https://carvel.dev/blog/
- group: operate
  title: ''
  type: Slack
  url: https://kubernetes.slack.com/archives/CH8KCCKA5
- group: operate
  title: ''
  type: Community
  url: https://carvel.dev/community/
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/carvel-dev/carvel/blob/develop/ROADMAP.md
- group: auth
  title: ''
  type: Security
  url: https://carvel.dev/shared/docs/latest/security-policy/
- group: other
  href: https://artifacts.apis.io/carvel/grpc/_index.yml
  title: kapp-controller and vendir Kubernetes API protobuf definitions
  type: Protobuf
  url: grpc/_index.yml
- group: docs
  href: https://artifacts.apis.io/carvel/json-schema/_index.yml
  title: Carvel CustomResourceDefinition schemas (12 CRDs, openAPIV3Schema)
  type: JSONSchema
  url: json-schema/_index.yml
- group: build
  href: https://artifacts.apis.io/carvel/packages/carvel-packages.yml
  title: ''
  type: Packages
  url: packages/carvel-packages.yml
- group: build
  href: https://artifacts.apis.io/carvel/cli/carvel-cli.yml
  title: ''
  type: CLI
  url: cli/carvel-cli.yml
- group: agent
  href: https://artifacts.apis.io/carvel/llms/carvel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carvel-llms.txt
- group: operate
  href: https://artifacts.apis.io/carvel/changelog/carvel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carvel-changelog.yml
- group: design
  href: https://artifacts.apis.io/carvel/lifecycle/carvel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carvel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carvel/conformance/carvel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carvel-conformance.yml
- group: design
  href: https://artifacts.apis.io/carvel/conventions/carvel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carvel-conventions.yml
- group: design
  href: https://artifacts.apis.io/carvel/conventions/carvel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/carvel-conventions.yml
- group: design
  href: https://artifacts.apis.io/carvel/data-model/carvel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carvel-data-model.yml
- group: auth
  href: https://artifacts.apis.io/carvel/authentication/carvel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carvel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carvel/security/carvel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carvel-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/carvel/sandbox/carvel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/carvel-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/carvel/plans/carvel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carvel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carvel/rate-limits/carvel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carvel-rate-limits.yml
created: '2026-03-26'
description: Carvel is a set of reliable, single-purpose, composable command-line tools that help build, configure, and deploy applications to Kubernetes. The toolset includes ytt for YAML templating, kapp for application lifecycle management, kbld for immutable image references, imgpkg for OCI bundling, vendir for vendored configuration, and kapp-controller for GitOps-style continuous delivery.
finops:
- has_sources: false
  method: generated
  name: Carvel Finops
  primary_unit: request
  service_category: API
  slug: carvel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carvel.png
layout: provider
modified: '2026-09-05'
name: Carvel
nav: Providers
network: true
overview: 'Carvel is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CLI, Configuration, Containers, Deployment, and Developer Tools.


  Carvel''s developer surface includes documentation, engineering blog, CLI, changelog, authentication, sandbox, and 26 more developer resources.'
plans:
- name: Carvel Plans Pricing
  plan_count: 0
  slug: carvel-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Carvel Rate Limits
  slug: carvel-rate-limits
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: base
      contribution: 6.82
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.75
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.0
    catalog_earned_first_party: 6.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 38.1
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 39.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carvel/carvel-2026-06-20T174027.png
security:
- kind: authentication
  name: Carvel Authentication
  slug: carvel-authentication
  summary_line: delegated-kubernetes-rbac/registry-credentials · 3 schemes
- kind: domain-security
  name: Carvel Domain Security
  slug: carvel-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Carvel Vulnerability Disclosure
  slug: carvel-vulnerability-disclosure
  summary_line: contact published
slug: carvel
tags:
- CLI
- Configuration
- Containers
- Deployment
- Developer Tools
- GitOps
- Kubernetes
- Package Management
- Templating
website: https://carvel.dev/
---
