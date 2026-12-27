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
- description: API reference not publicly documented; no machine-readable contract found.
  name: Korean Today API
  slug: korean-today-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thekoreantoday-com/llms/thekoreantoday-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thekoreantoday-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thekoreantoday-com/hosts/thekoreantoday-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thekoreantoday-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thekoreantoday.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://k-news.thekoreantoday.com/register.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thekoreantoday.com/privacy/
- group: auth
  href: https://artifacts.apis.io/thekoreantoday-com/security/thekoreantoday-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thekoreantoday-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thekoreantoday.com/
coverage:
  detail: No OpenAPI spec found at api.thekoreantoday.com despite probing common spec paths.
  evidence:
  - status: 403
    url: https://api.thekoreantoday.com/openapi.json
  - status: 0
    url: https://api.thekoreantoday.com/openapi.yaml
  - status: 0
    url: https://api.thekoreantoday.com/swagger.json
  - status: 0
    url: https://api.thekoreantoday.com/v1/openapi.json
  - status: 0
    url: https://api.thekoreantoday.com/docs
  - status: 0
    url: https://api.thekoreantoday.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Korean Today is a Korean-language media platform offering news, analysis, and commentary across a wide range of topics including society, health innovation, education, economy, technology, and culture. It provides extensive coverage of Korean and global trends, aiming to inform and engage readers with in‑depth articles, reports, and multimedia content.
image: https://thekoreantoday.com/og-cards/branch/1.jpg?v=1793705374
layout: provider
modified: '2026-11-26'
name: Korean Today
nav: Providers
network: true
overview: 'Korean Today is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Media, News, Korean, Culture, and Technology.


  Korean Today''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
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
  name: Korean Today Domain Security
  slug: thekoreantoday-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thekoreantoday-com
tags:
- Media
- News
- Korean
- Culture
- Technology
website: https://thekoreantoday.com/
---
