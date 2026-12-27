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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://wattiq.io/trust-privacy-center/
- group: agent
  href: https://artifacts.apis.io/ibisnetworks/well-known/ibisnetworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibisnetworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibisnetworks/hosts/ibisnetworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibisnetworks-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wattiq.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wattiq.io/privacy/
- group: company
  title: ''
  type: Blog
  url: https://wattiq.io/blog/
- group: auth
  href: https://artifacts.apis.io/ibisnetworks/security/ibisnetworks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ibisnetworks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ibisnetworks/security/ibisnetworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibisnetworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wattiq.io
coverage:
  checked: '2026-12-03'
  detail: Attempted to fetch OpenAPI spec at https://wattiq.io/openapi.json but received 404, and no other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://wattiq.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Ibisnetworks, operating under the WattIQ brand, provides an AI‑driven asset performance management platform that aggregates energy and sensor data across industrial and commercial facilities. Their solutions include real‑time monitoring, predictive analytics, and lifecycle management for equipment such as InteliSockets, InteliSensors, and gateways, helping organizations reduce waste, improve efficiency, and accelerate net‑zero initiatives. The company serves markets including life sciences, education, and facility management, offering cloud‑based insights and a suite of tools for asset intelligence and energy management.
layout: provider
modified: '2026-12-03'
name: Ibisnetworks
nav: Providers
network: true
overview: 'Ibisnetworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Ibisnetworks'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ibisnetworks/ibisnetworks-2026-12-08T215741.png
security:
- kind: domain-security
  name: Ibisnetworks Domain Security
  slug: ibisnetworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ibisnetworks Trust Center
  slug: ibisnetworks-trust-center
  summary_line: SOC 2
slug: ibisnetworks
tags:
- Company
website: https://wattiq.io
---
