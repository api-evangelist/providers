---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://drinkotec.ch/drinkotec-api/
  - plans/drinkotec-plans-pricing.yml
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The DRINKOTEC API is the integration surface for DRINKOTEC's connected beverage dispensing systems and its LOOP360 beverage productivity platform, used to expand DRINKOTEC functionality with third-par
  name: DRINKOTEC API
  slug: drinkotec
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/drinkotec/plans/drinkotec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drinkotec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/drinkotec/rate-limits/drinkotec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drinkotec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drinkotec/finops/drinkotec-finops.yml
  title: ''
  type: FinOps
  url: finops/drinkotec-finops.yml
- group: company
  title: ''
  type: Website
  url: https://drinkotec.ch
- group: auth
  href: https://artifacts.apis.io/drinkotec/security/drinkotec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drinkotec-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/drinkotec/llms/drinkotec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drinkotec-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://info.drinkotec.ch/en/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://info.drinkotec.ch/en/blog/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drinkotec
coverage:
  checked: '2026-09-06'
  detail: DRINKOTEC's own API page states that "a complete reference documentation is available and includes every endpoint, attribute and supported method", but publishes no link to it and no base URL — the page's only call to action is a "MEET OUR SOFTWARE ENGINEERS" button pointing at a form to book a visit or callback at the Nyon office, so the contract sits behind a sales conversation rather than a URL.
  evidence:
  - status: 503
    url: https://drinkotec.ch/drinkotec-api/
  - status: 200
    url: http://web.archive.org/web/20260419112516id_/https://drinkotec.ch/drinkotec-api/
  - status: 404
    url: https://api.drinkotec.ch/openapi.json
  - status: 404
    url: https://api.drinkotec.ch/.well-known/agent-card.json
  - status: 200
    url: https://info.drinkotec.ch/en/blog
  reason: sales-gate
  state: gated
created: '2025-03-01'
description: DRINKOTEC is a Swiss beverage technology company headquartered in Nyon, Vaud, that designs, builds and services connected beverage dispensing systems and the software that runs them. Its hardware line covers all-in-one and modern postmix dispensers (NEO, VISION PX), compact premix dispensing (DRAFTER), cocktails and blends (MANHATTAN), self-service walls, contactless payment (BEVPAY), beer and wine counting and control (LEVELUP, BEERMAX), automatic keg switching, cellar cooling monitoring and water fountains. LOOP360, its cloud beverage productivity and analytics platform, connects dispensed beverages to a central system and is marketed as integrating with ERP and CRM platforms. DRINKOTEC sells into breweries, bars, pubs, nightclubs, restaurants, hotels, festivals, sports arenas, cruise ships, offices, schools and healthcare, and markets a RESTful DRINKOTEC API for third-party integration whose reference documentation is not published publicly.
finops:
- has_sources: false
  method: generated
  name: DRINKOTEC Finops
  primary_unit: request
  service_category: API
  slug: drinkotec-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drinkotec.png
layout: provider
modified: '2026-09-16'
name: DRINKOTEC
nav: Providers
network: true
overview: 'DRINKOTEC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Beverage Dispensing, Hospitality, Point-of-Sale, and IoT.


  DRINKOTEC''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: DRINKOTEC Plans Pricing
  plan_count: 0
  slug: drinkotec-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: DRINKOTEC Rate Limits
  slug: drinkotec-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 8.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drinkotec/drinkotec-2026-06-20T180234.png
security:
- kind: authentication
  name: DRINKOTEC Authentication
  slug: drinkotec-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DRINKOTEC Domain Security
  slug: drinkotec-domain-security
  summary_line: TLSv1.3
slug: drinkotec
tags:
- Beverages
- Beverage Dispensing
- Hospitality
- Point-of-Sale
- IoT
- Analytics
- Payments
website: https://drinkotec.ch
---
