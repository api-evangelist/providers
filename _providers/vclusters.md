---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API for managing virtual clusters
  name: vCluster API
  slug: vcluster-api-2
- description: vCluster Platform API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: vCluster Platform API
  slug: platform-api
- description: vCluster vCluster API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: vCluster vCluster API
  slug: vcluster-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/vclusters/plans/vclusters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vclusters-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vclusters/rules/vclusters-rules.yml
  title: ''
  type: Spectral
  url: rules/vclusters-rules.yml
- group: design
  href: https://artifacts.apis.io/vclusters/vocabulary/vclusters-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vclusters-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/vclusters/changelog/vclusters-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vclusters-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vcluster.com/
- group: auth
  href: https://artifacts.apis.io/vclusters/authentication/vclusters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vclusters-authentication.yml
- group: design
  href: https://artifacts.apis.io/vclusters/conformance/vclusters-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vclusters-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vclusters/llms/vclusters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vclusters-llms.txt
- group: agent
  href: https://artifacts.apis.io/vclusters/well-known/vclusters-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vclusters-well-known.yml
- group: other
  href: https://artifacts.apis.io/vclusters/hosts/vclusters-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vclusters-hosts.yml
- group: other
  href: https://artifacts.apis.io/vclusters/vendors/vclusters-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vclusters-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.vcluster.com/tags/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loft-sh
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vcluster.com/releases
- group: auth
  href: https://artifacts.apis.io/vclusters/security/vclusters-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vclusters-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vclusters/security/vclusters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vclusters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vcluster.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.vcluster.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.vcluster.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vcluster.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vcluster.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vcluster.com/legal/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vcluster.com/docs/get-started
created: '2026-12-24'
description: vCluster provides tenant isolation for Kubernetes, Slurm, inference and AI clusters, enabling cloud providers and enterprises to offer managed compute resources as a service. The platform delivers self‑service APIs for bare‑metal, virtual machines, Kubernetes, and AI workloads, supporting multi‑tenant environments with secure isolation, scaling, and observability. It targets AI cloud providers, distributed inference, sovereign clouds, and hybrid Kubernetes deployments, offering a unified API to manage clusters, workloads, and resources across on‑prem and cloud infrastructures.
image: https://cdn.prod.website-files.com/68994d4ecac027f80ff70510/692cf1d4d7bea7f25053a45c_Blank%20Open%20Graph.png
layout: provider
modified: '2026-12-24'
name: vCluster
nav: Providers
network: true
overview: 'vCluster is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Platform API, vCluster API, and 1 more. Tagged areas include Kubernetes, Artificial Intelligence, Multi-Tenant, Cloud, and Compute.


  The vCluster catalog on APIs.io includes 1 Spectral governance ruleset.


  vCluster''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: vCluster Plans Pricing
  plan_count: 2
  slug: vclusters-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: vCluster API Rules
  rule_count: 32
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 1
  slug: vclusters-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 34.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 11.7
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: vCluster Authentication
  slug: vclusters-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: vCluster Domain Security
  slug: vclusters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: vCluster Trust Center
  slug: vclusters-trust-center
  summary_line: SOC 2
slug: vclusters
tags:
- Kubernetes
- Artificial Intelligence
- Multi-Tenant
- Cloud
- Compute
website: https://vcluster.com
---
