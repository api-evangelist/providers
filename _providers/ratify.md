---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ratify-project/ratify/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ratify-project/ratify/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/notaryproject/ratify/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/notaryproject/ratify/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/notaryproject/ratify/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/ratify-project/ratify/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/ratify/security/ratify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ratify.dev
- group: docs
  title: ''
  type: Documentation
  url: https://ratify.dev/docs/what-is-ratify
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ratify-project/ratify
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ratify-project
- group: build
  title: ''
  type: PackageManager
  url: https://artifacthub.io/packages/helm/ratify/ratify
- group: company
  title: ''
  type: Blog
  url: https://ratify.dev/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/ratify/terms/ratify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ratify-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ratify/data-license/ratify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ratify-data-license.yml
created: '2025-01-01'
description: Ratify is a CNCF Sandbox open-source verification framework for container images and other supply chain artifacts in Kubernetes environments. It enables policy-driven artifact ratification by coordinating any number of pluggable verifiers (signatures, SBOMs, scan results, attestations) against a given policy, integrating with Kubernetes admission webhooks via the Gatekeeper policy engine. Ratify is developed by the ratify-project GitHub organization (originally a Microsoft open-source project), written in Go, and distributed as a CLI tool, Go library, and Kubernetes admission webhook server. It supports OCI-compliant artifact stores including Azure Container Registry, Amazon ECR, and Docker Hub. Ratify exposes an internal HTTP verification API (v2alpha1) consumed by its webhook server but does not publish a public-facing REST API or OpenAPI specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ratify.png
layout: provider
modified: '2026-05-02'
name: Ratify
nav: Providers
network: true
overview: 'Ratify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artifact Verification, CNCF, Cloud-Native, Container Security, and Kubernetes.


  Ratify''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.79
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ratify/ratify-2026-06-20T192607.png
security:
- kind: domain-security
  name: Ratify Domain Security
  slug: ratify-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ratify
tags:
- Artifact Verification
- CNCF
- Cloud-Native
- Container Security
- Kubernetes
- Open Source
- Policy Enforcement
- Security
- Supply Chain
website: https://ratify.dev
---
