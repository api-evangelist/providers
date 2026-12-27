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
- group: other
  href: https://artifacts.apis.io/starpony/hosts/starpony-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/starpony-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starpony.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://starpony.com/news/
- group: auth
  href: https://artifacts.apis.io/starpony/security/starpony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starpony-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starpony.com/
coverage:
  checked: '2026-12-22'
  detail: StarPony is a toy retailer with no public API surface.
  evidence:
  - status: 200
    url: https://starpony.com/
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: 'Starpony designs and curates world-class toys and provides an extraordinary customer experience with three brands, including MeWaii, Ouozzz and Babeside. Starpony insists on healing the human heart with a long-term perspective: enduring happiness and security are the most important. Our core value is to soften your life and sweeten your heart.'
image: https://s0.wp.com/_si/?t=eyJpbWciOiJodHRwczpcL1wvc3RhcnBvbnkuY29tXC93cC1jb250ZW50XC91cGxvYWRzXC8yMDI0XC8wNVwvMjAyNDA1MTctMTYxMDUyLnBuZyIsInR4dCI6IlN0YXJwb255IiwidGVtcGxhdGUiOiJlZGdlIiwiZm9udCI6IiIsImJsb2dfaWQiOjIzMDA1MzMyMH0.kGjjn8ce2n7SnkBriIWD9X1lKf4clrsAbEP9EwrPdYoMQ
layout: provider
modified: '2026-12-22'
name: StarPony
nav: Providers
network: true
overview: StarPony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Toys, Entertainment, E-Commerce, Consumer Goods, and Brands.
random_paper: 16
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StarPony Domain Security
  slug: starpony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starpony
tags:
- Toys
- Entertainment
- E-Commerce
- Consumer Goods
- Brands
website: https://starpony.com/
---
