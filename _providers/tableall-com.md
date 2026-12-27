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
- description: TABLEALL provides restaurant reservation APIs for Japan dining services.
  name: TABLEALL API
  slug: tableall-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tableall-com/hosts/tableall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tableall-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tableall.com/terms-of-sale
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tableall.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tableall.com/news/index
- group: start
  title: ''
  type: Login
  url: https://www.tableall.com/login/auth
- group: auth
  href: https://artifacts.apis.io/tableall-com/security/tableall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tableall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tableall.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.tableall.com/openapi.json
  - status: 404
    url: https://www.tableall.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TABLEALL provides a best‑in‑class restaurant reservation service for travelers and locals in Japan, offering an online platform to discover, book, and manage dining experiences at a wide range of Japanese restaurants, from sushi bars to high‑end kaiseki venues. The service includes detailed restaurant information, pricing, availability, and user‑friendly reservation tools to help users plan culinary trips across major cities such as Tokyo, Kyoto, Osaka, and beyond.
image: https://www.tableall.com/static/assets/index/main_mv.jpg
layout: provider
modified: '2026-11-26'
name: TABLEALL
nav: Providers
network: true
overview: TABLEALL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Reservation, Japan, Travel, and Dining.
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TABLEALL Domain Security
  slug: tableall-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: tableall-com
tags:
- Restaurant
- Reservation
- Japan
- Travel
- Dining
website: https://tableall.com/
---
