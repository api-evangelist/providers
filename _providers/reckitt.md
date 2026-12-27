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
- group: company
  title: ''
  type: Blog
  url: https://www.reckitt.com/news/
- group: auth
  href: https://artifacts.apis.io/reckitt/security/reckitt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reckitt-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reckitt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reckitt
- group: company
  title: ''
  type: Website
  url: https://www.reckitt.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://www.reckitt.com/llms.txt
created: '2026-05-05'
description: Reckitt Benckiser is a British multinational consumer-goods company focused on health, hygiene, and nutrition. Its portfolio includes globally recognised brands such as Lysol, Dettol, Mucinex, Strepsils, Nurofen, Veet, Finish, Vanish, Air Wick, Calgon, Durex, and Enfamil/Mead Johnson infant nutrition, sold in nearly 200 markets. Reckitt operates as a pure consumer packaged-goods company with retail and e-commerce distribution; it does not publish a public developer API or open partner integration portal at the corporate level. B2B trading-partner connectivity with retailers and distributors is handled via standard EDI / GDSN flows rather than a public REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reckitt.png
layout: provider
modified: '2026-10-06'
name: Reckitt Benckiser
nav: Providers
network: true
overview: 'Reckitt Benckiser is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Products, Personal Care, Household Products, Health & Hygiene, and Nutrition.


  Reckitt Benckiser''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.21
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reckitt/reckitt-2026-06-20T192658.png
security:
- kind: domain-security
  name: Reckitt Benckiser Domain Security
  slug: reckitt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reckitt
tags:
- Consumer Products
- Personal Care
- Household Products
- Health & Hygiene
- Nutrition
- Consumer Packaged Goods
- FTSE 100
website: https://www.reckitt.com/
---
