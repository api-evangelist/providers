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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: MOSN is a cloud-native network proxy that supports multiple protocols (HTTP/1.1, HTTP/2, gRPC), dynamic routing, load balancing, observability via Prometheus metrics, TLS, and WASM-based custom extens
  name: MOSN
  slug: mosn
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mosn/plans/mosn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mosn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mosn/rate-limits/mosn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mosn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mosn/finops/mosn-finops.yml
  title: ''
  type: FinOps
  url: finops/mosn-finops.yml
- group: company
  title: ''
  type: Website
  url: https://mosn.io
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mosn/mosn/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mosn/mosn/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mosn/mosn/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/mosn/mosn/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/mosn/security/mosn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosn-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://mosn.io/index.xml
- group: commercial
  href: https://artifacts.apis.io/mosn/terms/mosn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mosn-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mosn/data-license/mosn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mosn-data-license.yml
created: '2026-04-28'
description: MOSN (Modular Open Smart Network) is a cloud-native network proxy written in Go, open-sourced by Ant Group. It serves as a Service Mesh data plane and can function as L4/L7 load balancer, API gateway, and cloud-native ingress, with multi-protocol support including HTTP/1.1, HTTP/2, and gRPC.
finops:
- has_sources: false
  method: generated
  name: MOSN Finops
  primary_unit: request
  service_category: API
  slug: mosn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mosn.png
layout: provider
modified: '2026-09-16'
name: MOSN
nav: Providers
network: true
overview: 'MOSN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Service Mesh, Proxy, API Gateway, Cloud-Native, and Open Source.


  MOSN''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: MOSN Plans Pricing
  plan_count: 3
  slug: mosn-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: MOSN Rate Limits
  slug: mosn-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 3.6
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosn/mosn-2026-06-20T185820.png
security:
- kind: domain-security
  name: MOSN Domain Security
  slug: mosn-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mosn
tags:
- Service Mesh
- Proxy
- API Gateway
- Cloud-Native
- Open Source
website: https://mosn.io
---
