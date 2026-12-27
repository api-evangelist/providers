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
- group: agent
  href: https://artifacts.apis.io/goeuro/well-known/goeuro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goeuro-well-known.yml
- group: other
  href: https://artifacts.apis.io/goeuro/hosts/goeuro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goeuro-hosts.yml
- group: other
  href: https://artifacts.apis.io/goeuro/vendors/goeuro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goeuro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goeuro/security/goeuro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goeuro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omio.com
created: '2026-12-02'
description: Omio, formerly known as Goeuro, is a travel booking platform that allows users to search, compare and book trains, buses, flights and ferries across Europe and beyond. Founded in 2013, Omio provides a unified interface for multi-modal travel, aggregating schedules, prices and availability from numerous transport providers to simplify journey planning and ticket purchasing for travelers worldwide.
layout: provider
modified: '2026-12-02'
name: Omio
nav: Providers
network: true
overview: Omio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Multi-Modal, and Europe.
random_paper: 17
score:
  band: minimal
  composite: 1.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 17.9
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 1.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Omio Domain Security
  slug: goeuro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goeuro
tags:
- Travel
- Booking
- Multi-Modal
- Europe
website: https://www.omio.com
---
