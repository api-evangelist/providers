---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: OpenYurt extends Kubernetes with CRDs for edge computing including NodePool for grouping edge nodes, YurtAppSet for deploying applications across node pools, YurtAppDaemon for pool-scoped daemon workl
  name: OpenYurt Edge Management API
  slug: openyurt-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/openyurt/plans/openyurt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openyurt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openyurt/rate-limits/openyurt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openyurt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openyurt/finops/openyurt-finops.yml
  title: ''
  type: FinOps
  url: finops/openyurt-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.openyurt.io/
- group: auth
  href: https://artifacts.apis.io/openyurt/security/openyurt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openyurt-domain-security.yml
- group: docs
  title: OpenYurt Documentation
  type: Documentation
  url: https://openyurt.io/docs/
- group: build
  title: OpenYurt GitHub
  type: GitHubOrg
  url: https://github.com/openyurtio/openyurt
- group: company
  title: ''
  type: Blog
  url: https://openyurt.io/blog/rss.xml
created: '2026-03-16'
description: OpenYurt is a CNCF incubating project that extends Kubernetes for edge and cloud-edge collaboration scenarios. It provides node autonomy for edge nodes to continue operating during cloud-edge network disconnections, seamless node conversion between cloud and edge modes, and unified management of edge resources through NodePool and YurtAppSet abstractions.
finops:
- has_sources: false
  method: generated
  name: OpenYurt Finops
  primary_unit: request
  service_category: API
  slug: openyurt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openyurt.png
layout: provider
modified: '2026-04-28'
name: OpenYurt
nav: Providers
network: true
overview: 'OpenYurt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Cloud-Edge, Edge Computing, Incubating, and IoT.


  OpenYurt''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: OpenYurt Plans Pricing
  plan_count: 3
  slug: openyurt-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: OpenYurt Rate Limits
  slug: openyurt-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openyurt/openyurt-2026-06-20T191055.png
security:
- kind: domain-security
  name: OpenYurt Domain Security
  slug: openyurt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openyurt
tags:
- Cloud-Native
- Cloud-Edge
- Edge Computing
- Incubating
- IoT
- Kubernetes
website: https://www.openyurt.io/
---
