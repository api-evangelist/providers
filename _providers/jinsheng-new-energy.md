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
  url: https://www.zqjs.cn/news/
- group: auth
  href: https://artifacts.apis.io/jinsheng-new-energy/security/jinsheng-new-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jinsheng-new-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zqjs.cn/
- group: company
  title: ''
  type: About
  url: https://www.zqjs.cn/about.html
- group: other
  title: ''
  type: Products
  url: https://www.zqjs.cn/product.html
- group: company
  title: ''
  type: News
  url: https://www.zqjs.cn/news.html
- group: operate
  title: ''
  type: Contact
  url: https://www.zqjs.cn/contact.html
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/jinsheng-new-energy-stock
coverage:
  checked: '2026-08-23'
  detail: Jinsheng New Energy is a lithium-battery recycling and cathode-materials manufacturer; its only web property is a Chinese corporate CMS site (about / products / news / contact, no developer section), and every REST, GraphQL, MCP and A2A discovery path probed on www.zqjs.cn returned the same 3,679-byte CMS catch-all HTML page rather than a spec.
  evidence:
  - status: 200
    url: https://www.zqjs.cn/openapi.json
  - status: 200
    url: https://www.zqjs.cn/swagger.json
  - status: 200
    url: https://www.zqjs.cn/graphql
  - status: 404
    url: https://www.zqjs.cn/.well-known/agent-card.json
  - status: 404
    url: https://www.zqjs.cn/.well-known/api-catalog
  - status: 403
    url: https://en.zqjs.cn/
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Guangdong Jinsheng New Energy Co., Ltd. (广东金晟新能源股份有限公司) is a Chinese lithium-battery recycling and materials company headquartered in Zhaoqing, Guangdong, founded in 2010 and originally focused on nickel sulfate production. It operates a closed-loop "urban mine" business: harmless treatment, echelon (second-life) use and hydrometallurgical regeneration of retired lithium-ion batteries into battery-grade nickel sulfate, cobalt sulfate, manganese sulfate and lithium carbonate, plus ternary and iron-phosphate precursors and LFP cathode material, and downstream cells for light mobility, commercial and industrial storage, outdoor power stations and solar street lighting. Production is split across Zhaoqing (Gaoyao) in Guangdong and Yichun/Ganzhou in Jiangxi through the wholly owned subsidiary Jiangxi Ruida New Energy Technology, with approved processing capacity of about 204,000 tonnes of spent lithium battery per year. Both the parent and Jiangxi Ruida appear on MIIT''s echelon-use
  and regeneration white lists. The company completed a Series C, is a Hurun and Forbes unicorn-list member, and has pursued a public listing. It is an industrial materials manufacturer and publishes no developer program, API, or machine-readable API contract of any kind.'
image: https://www.zqjs.cn/upload/sysconfigs/2024-03/6602168302365.png
layout: provider
modified: '2026-10-06'
name: Jinsheng New Energy
nav: Providers
network: true
overview: 'Jinsheng New Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Batteries, Lithium-Ion, and Recycling.


  Jinsheng New Energy''s developer surface includes engineering blog, product news, and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 13.2
      score: 1.2
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.66
  coverage:
    artifact_dirs: 5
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jinsheng-new-energy/jinsheng-new-energy-2026-12-08T221906.png
security:
- kind: domain-security
  name: Jinsheng New Energy Domain Security
  slug: jinsheng-new-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: jinsheng-new-energy
tags:
- Company
- Energy
- Batteries
- Lithium-Ion
- Recycling
- Circular Economy
- Materials
- Manufacturing
- Electric Vehicles
- Energy Storage
- China
website: https://www.zqjs.cn/
---
