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
- group: auth
  href: https://artifacts.apis.io/fujian-deer-technology/security/fujian-deer-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fujian-deer-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fjdeertech.com/
- group: company
  title: ''
  type: About
  url: https://fjdeertech.com/text_10.html
- group: other
  title: ''
  type: Products
  url: https://fjdeertech.com/pic_3.html
- group: company
  title: ''
  type: News
  url: https://fjdeertech.com/news_15.html
- group: company
  title: ''
  type: Careers
  url: https://fjdeertech.com/text_8.html
- group: operate
  title: ''
  type: Contact
  url: https://fjdeertech.com/text_9.html
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/fujian-deer-technology-stock
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/%E7%A6%8F%E5%BB%BA%E5%BE%B7%E5%B0%94%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/fujian-deer-technology
coverage:
  checked: '2026-08-16'
  detail: Fujian Deer Technology manufactures fluorine-based electronic gases and high-purity semiconductor wet chemicals as physical products; its only web presence is a static ASP brochure site at fjdeertech.com with six nav pages (about, products, news, careers, contact) and no developer, API or documentation section anywhere on it.
  evidence:
  - status: 200
    url: https://fjdeertech.com/
  - status: 404
    url: https://fjdeertech.com/openapi.json
  - status: 404
    url: https://fjdeertech.com/.well-known/agent-card.json
  - status: 404
    url: https://fjdeertech.com/llms.txt
  - status: 0
    url: https://api.fjdeertech.com/
  reason: not-a-software-company
  state: none
created: '2026-08-16'
description: Fujian Deer Technology (福建德尔科技股份有限公司) is a Chinese specialty-chemicals manufacturer founded in June 2014 and headquartered in the Jiaoyang Industrial Concentration Zone, Shanghang County, Longyan City, Fujian Province. The company pursues a full fluorine-chemistry industry-chain strategy, researching, producing and selling basic chemical materials, fluorine-containing electronic gases, high-purity semiconductor wet electronic chemicals, new-energy (lithium battery) materials and other fluorinated advanced materials. Its electronic-grade gases include trifluoromethane, carbon tetrafluoride, sulfur hexafluoride, hexafluoroethane, chlorine trifluoride and octafluorocyclobutane, supplied into semiconductor chips, LED chips, flat-panel displays, communications optical fibre, power and energy-storage batteries, ultra-high-voltage transmission and transformation, and photovoltaic power generation. It is a designated national high-tech enterprise and is privately held; its shares appear
  on secondary-market venues. It manufactures physical materials and publishes no public API, developer program or machine-readable interface.
image: https://fjdeertech.com/public/upfileimg/image/20230602/20230602161894089408.jpg
layout: provider
modified: '2026-08-16'
name: Fujian Deer Technology
nav: Providers
network: true
overview: 'Fujian Deer Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemicals, Advanced Materials, Semiconductors, and Electronic Gases.


  Fujian Deer Technology''s developer surface includes product news and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.74
      facet: regulatory
      mean: 13.2
      score: 1.6
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 4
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fujian-deer-technology/fujian-deer-technology-2026-09-02T145618.png
security:
- kind: domain-security
  name: Fujian Deer Technology Domain Security
  slug: fujian-deer-technology-domain-security
  summary_line: no transport/DNS hardening detected
slug: fujian-deer-technology
tags:
- Company
- Chemicals
- Advanced Materials
- Semiconductors
- Electronic Gases
- New Energy Materials
- Fluorochemicals
- Manufacturing
- China
website: https://fjdeertech.com/
---
