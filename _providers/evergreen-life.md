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
- description: GraphQL API providing access to product and attribute data for Evergreen Life's e‑commerce platform.
  name: Evergreen Life GraphQL API
  slug: evergreen-life-graphql-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/evergreen-life/well-known/evergreen-life-wb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evergreen-life-wb-security.txt
- group: agent
  href: https://artifacts.apis.io/evergreen-life/well-known/evergreen-life-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evergreen-life-well-known.yml
- group: other
  href: https://artifacts.apis.io/evergreen-life/hosts/evergreen-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergreen-life-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.evergreenlife.it/media/etecminds_assets/codice-etico.pdf
- group: auth
  href: https://artifacts.apis.io/evergreen-life/security/evergreen-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergreen-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evergreenlife.it/
created: '2026-12-01'
description: Evergreen Life is an Italian health‑and‑wellness company that sells a range of dietary supplements, cosmetics and olive‑leaf based products. Their online store offers OLife® supplement kits for weight control, collagen, hydroxy‑tyrosol, mental‑wellbeing and cellulite care, alongside protein powders, cosmetics and specialty olive‑leaf extracts. The brand emphasizes natural ingredients, antioxidant benefits and support for metabolism, blood‑pressure regulation and glycaemia control. Evergreen Life operates a multilingual e‑commerce site (us_en) with detailed product pages, scientific committee information and corporate policies.
layout: provider
modified: '2026-12-01'
name: Evergreen Life
nav: Providers
network: true
overview: Evergreen Life is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Supplements, Cosmetics, E-Commerce, and Italy.
random_paper: 24
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.98
  coverage:
    artifact_dirs: 7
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
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evergreen Life Domain Security
  slug: evergreen-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evergreen-life
tags:
- Health
- Supplements
- Cosmetics
- E-Commerce
- Italy
website: https://www.evergreenlife.it/
---
