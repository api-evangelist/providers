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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/herman-miller/security/herman-miller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herman-miller-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hermanmiller.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.millerknoll.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.millerknoll.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/herman-miller
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Herman_Miller
created: '2026-05-23'
description: 'Herman Miller is an American furniture company founded in 1905 and headquartered in Zeeland, Michigan, known for iconic office and residential designs including the Aeron chair and the Eames lounge chair. On July 19, 2021, Herman Miller closed its acquisition of Knoll Inc. in a $1.8 billion cash-and-stock deal and rebranded the combined company as MillerKnoll (NASDAQ: MLKN). Herman Miller continues as a consumer-facing brand within the MillerKnoll collective alongside Knoll, Design Within Reach, HAY, Muuto, Geiger, Holly Hunt, Maharam, Naughtone, DatesWeiser, Edelman Leather, and Colebrook Bosson Saunders. Herman Miller sells through retail, contract, and dealer channels and does not publish a public developer API portal — partner ordering, dealer pricing, and supply-chain integrations are private B2B channels run through MillerKnoll.'
layout: provider
modified: '2026-05-23'
name: Herman Miller
nav: Providers
network: true
overview: Herman Miller is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Furniture, Design, Office Furnishings, Workplace, and Contract Furniture.
random_paper: 5
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.16
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herman-miller/herman-miller-2026-07-25T221022.png
security:
- kind: domain-security
  name: Herman Miller Domain Security
  slug: herman-miller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herman-miller
tags:
- Furniture
- Design
- Office Furnishings
- Workplace
- Contract Furniture
website: https://www.hermanmiller.com
---
