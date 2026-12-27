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
- description: Latest football news and transfers
  name: 'Futbol yangiliklari bugun: eng so’nggi futbol xabarlari va transferlar'
  slug: futbol-yangiliklari-bugun-eng-so-nggi-futbol-xabarlari-va-transferlar
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gol24-uz/llms/gol24-uz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gol24-uz-llms.txt
- group: other
  href: https://artifacts.apis.io/gol24-uz/hosts/gol24-uz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gol24-uz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gol24-uz/security/gol24-uz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gol24-uz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gol24.uz/
created: '2026-11-10'
description: Gol24.uz is a Uzbek-language football news portal providing the latest updates, transfer rumors, match reports, and analysis of both local and international soccer. The site offers daily articles, video highlights, and a searchable archive covering teams, leagues, and players, serving fans seeking timely and comprehensive football coverage in Uzbek.
image: https://gol24.uz/favicon.svg
layout: provider
modified: '2026-11-10'
name: gol24.uz
nav: Providers
network: true
overview: gol24.uz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Football, News, Uzbekistan, and Sports.
random_paper: 28
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/gol24-uz/gol24-uz-2026-12-08T212749.png
security:
- kind: domain-security
  name: gol24.uz Domain Security
  slug: gol24-uz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gol24-uz
tags:
- Company
- Football
- News
- Uzbekistan
- Sports
website: https://gol24.uz/
---
