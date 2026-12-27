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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for AI agents to quote and book residential window cleaning.
  name: Booking API
  slug: booking-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sonlightwindow-com/security/sonlightwindow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonlightwindow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonlightwindow.com/
- group: company
  title: ''
  type: Blog
  url: https://sonlightwindow.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonlightwindow.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonlightwindow.com/terms
created: '2026-11-25'
description: Sonlight Window Cleaning is a family‑owned window cleaning service operating in Colorado, New Mexico, and Texas since 1978. They serve residential and commercial customers, offering instant online quotes, professional cleaning, and a satisfaction guarantee. With over 40,000 homeowners served and 41,000+ jobs completed, the company emphasizes quality, safety, and local expertise.
layout: provider
modified: '2026-11-25'
name: Sonlight Window Cleaning
nav: Providers
network: true
overview: 'Sonlight Window Cleaning is listed with 1 API on the [APIs.io](https://apis.io/) network: Booking API. Tagged areas include Window Cleaning, Residential, Commercial, Colorado, and New Mexico.


  Sonlight Window Cleaning''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 54.7
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Sonlight Window Cleaning Domain Security
  slug: sonlightwindow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonlightwindow-com
tags:
- Window Cleaning
- Residential
- Commercial
- Colorado
- New Mexico
- Texas
website: https://sonlightwindow.com/
---
