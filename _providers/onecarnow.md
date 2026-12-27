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
api_count: 1
apis:
- description: Developer portal for Onecarnow providing API documentation (no machine‑readable spec found).
  name: Onecarnow API
  slug: onecarnow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/onecarnow/hosts/onecarnow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onecarnow-hosts.yml
- group: other
  href: https://artifacts.apis.io/onecarnow/vendors/onecarnow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onecarnow-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onecarnow.com/mx/politica-de-privacidad
- group: company
  title: ''
  type: Blog
  url: https://blog.onecarnow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.onecarnow.com/
- group: auth
  href: https://artifacts.apis.io/onecarnow/security/onecarnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onecarnow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onecarnow.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal https://dev.onecarnow.com/ returns a JavaScript rendering error, no machine‑readable spec is available.
  evidence:
  - status: error
    url: https://dev.onecarnow.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: 'Onecarnow is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-17'
name: Onecarnow
nav: Providers
network: true
overview: 'Onecarnow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Car Subscription, Electric Vehicles, and Ride Hailing.


  Onecarnow''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onecarnow Domain Security
  slug: onecarnow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onecarnow
tags:
- Car Subscription
- Electric Vehicles
- Ride Hailing
website: https://onecarnow.com
---
