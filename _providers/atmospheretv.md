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
- description: Streaming video and advertising platform API
  name: Atmosphere TV API
  slug: atmosphere-tv-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/atmospheretv/hosts/atmospheretv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atmospheretv-hosts.yml
- group: other
  href: https://artifacts.apis.io/atmospheretv/vendors/atmospheretv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atmospheretv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atmospheretv/security/atmospheretv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmospheretv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/atmospheretv
coverage:
  detail: Developer site returns a JavaScript shell with no machine‑readable spec
  evidence:
  - status: 200
    url: https://www.atmosphere.tv
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Atmospheretv provides a cloud‑based platform that delivers streaming video and advertising solutions for businesses. The service enables companies to create, manage, and monetize video content across multiple channels, offering analytics, targeted ad insertion, and customizable player experiences. Atmospheretv aims to simplify video distribution while maximizing revenue opportunities for enterprises.
layout: provider
modified: '2026-09-26'
name: Atmospheretv
nav: Providers
network: true
overview: Atmospheretv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Streaming, Advertising, and Software-as-a-Service.
random_paper: 34
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atmospheretv/atmospheretv-2026-10-11T100720.png
security:
- kind: domain-security
  name: Atmospheretv Domain Security
  slug: atmospheretv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atmospheretv
tags:
- Company
- Video
- Streaming
- Advertising
- Software-as-a-Service
- Platform
website: https://equityzen.com/company/atmospheretv
---
