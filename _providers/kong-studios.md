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
  href: https://artifacts.apis.io/kong-studios/hosts/kong-studios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kong-studios-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kong-studios/security/kong-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kong-studios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kongstudios.com
coverage:
  checked: '2026-12-05'
  detail: No public developer documentation or API specifications were found on the company's website.
  evidence:
  - status: 200
    url: https://www.kongstudios.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: KONG STUDIOS is a global game development studio founded in 2013 in Silicon Valley, creating innovative puzzle‑RPG and narrative‑driven mobile games. Their flagship titles such as “Dungeon Link” have achieved millions of downloads and multi‑million‑dollar revenues worldwide, supporting 14 languages and a vibrant community of players across Asia, Europe and the Americas. The company secured Series B funding in 2021, reaching unicorn status with a valuation of approximately 1 trillion KRW, and continues to expand its portfolio through collaborations and new IP development.
image: https://kongstudios.com/images/kong_1080px.jpg
layout: provider
modified: '2026-12-05'
name: KONG STUDIOS
nav: Providers
network: true
overview: KONG STUDIOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile, Puzzle RPG, and International.
random_paper: 15
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kong-studios/kong-studios-2026-12-08T223318.png
security:
- kind: domain-security
  name: KONG STUDIOS Domain Security
  slug: kong-studios-domain-security
  summary_line: TLSv1.2
slug: kong-studios
tags:
- Company
- Gaming
- Mobile
- Puzzle RPG
- International
website: https://www.kongstudios.com
---
