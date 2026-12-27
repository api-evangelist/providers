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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: POS DO provides point‑of‑sale integration APIs. Documentation references https://pos.do/api and https://pos.do/api-docs, but no machine‑readable contract could be retrieved (Cloudflare bot challenge o
  name: POS DO API
  slug: pos-do-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pos-do/llms/pos-do-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pos-do-llms.txt
- group: agent
  href: https://artifacts.apis.io/pos-do/well-known/pos-do-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pos-do-well-known.yml
- group: other
  href: https://artifacts.apis.io/pos-do/hosts/pos-do-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pos-do-hosts.yml
- group: other
  href: https://artifacts.apis.io/pos-do/vendors/pos-do-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pos-do-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pos.do/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://pos.do/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pos.do/privacy
- group: start
  title: ''
  type: Login
  url: https://app.pos.do/login
- group: company
  title: ''
  type: Blog
  url: https://pos.do/blog
- group: auth
  href: https://artifacts.apis.io/pos-do/security/pos-do-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pos-do-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pos.do/
created: '2026-11-21'
description: PosDO is a restaurant discovery platform that helps users find nearby restaurants, bars, and cafés. It offers browsing of menus, photos, real user reviews, and the ability to book with exclusive discounts of up to 20%. Operating primarily in Spain, PosDO uses AI to learn user tastes and provide personalized recommendations, aiming to surprise users with new dining experiences.
image: https://pos.do/images/og-default.jpg
layout: provider
modified: '2026-11-21'
name: PosDO
nav: Providers
network: true
overview: 'PosDO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Discovery, Artificial Intelligence, and Spain.


  PosDO''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PosDO Domain Security
  slug: pos-do-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pos-do
tags:
- Company
- Restaurant
- Discovery
- Artificial Intelligence
- Spain
website: https://pos.do/
---
