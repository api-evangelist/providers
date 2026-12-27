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
  href: https://artifacts.apis.io/china-southern-air-logistics/security/china-southern-air-logistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/china-southern-air-logistics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/china-southern-air-logistics/llms/china-southern-air-logistics-llms.txt
  title: Generated llms.txt for this company profile
  type: LLMsTxt
  url: llms/china-southern-air-logistics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://cargo.csair.com/pages/home
- group: company
  title: Company profile
  type: About
  url: https://cargo.csair.com/pages/CargoIntroduction.do
- group: operate
  title: Customer service and FAQ
  type: Support
  url: https://cargo.csair.com/pages/questionAndAnswer.do
- group: operate
  title: Contact information
  type: Contact
  url: https://cargo.csair.com/pages/contactInfo.do
- group: start
  title: Register a cargo account
  type: SignUp
  url: https://cargo.csair.com/pages/signupPersonal.do
- group: commercial
  title: Freight rate query
  type: Pricing
  url: http://cargo.csair.com/WebFace/Tang.WebFace.RatePolicy/FreightRateCN.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cargo.csair.com/pages/privacyNotice.do
- group: company
  title: News and announcements
  type: News
  url: https://cargo.csair.com/pages/portalList.do
- group: other
  title: Air waybill cargo tracking
  type: Tracking
  url: http://cargo.csair.com/WebFace/Tang.WebFace.Cargo/AgentAwbBrower.aspx
- group: other
  title: China Southern Air Holding Company
  type: ParentCompany
  url: https://www.csairgroup.cn/en/
- group: other
  title: Hiive secondary-market listing
  type: SecondaryMarket
  url: https://www.hiive.com/securities/china-southern-air-logistics-stock
- group: other
  href: https://artifacts.apis.io/china-southern-air-logistics/privacy/china-southern-air-logistics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/china-southern-air-logistics-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: The Tang (唐翼) cargo portal at cargo.csair.com is the company's only system surface and it 302-redirects every unknown path back to /pages/home, so nothing under /.well-known/, /openapi.json or /api-docs exists; the one developer-shaped host linked from its own homepage, cargodev.csair.com, does not resolve in public DNS, and there is no developer portal, API reference or SDK page anywhere on cargo.csair.com, tang.csair.com or csairgroup.cn.
  evidence:
  - status: 200
    url: https://cargo.csair.com/pages/home
  - status: 302
    url: https://cargo.csair.com/openapi.json
  - status: 302
    url: https://cargo.csair.com/.well-known/agent-card.json
  - status: 404
    url: https://tang.csair.com/.well-known/agent-card.json
  - status: 404
    url: https://www.csairgroup.cn/openapi.json
  - status: 0
    url: https://cargodev.csair.com/publish_index/
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: China Southern Air Logistics Co., Ltd. (南航物流, CSAL) is the air cargo and logistics arm of China Southern Airlines, established in December 2018 and headquartered in Guangzhou. It combines the airline's freighter fleet with passenger belly capacity into an integrated air logistics network, and sells express (CZ Speed), standard, special cargo, whole-aircraft charter, intermodal truck and door-to-door products through its Tang (唐翼) online cargo system at cargo.csair.com, where agents and shippers book capacity, query freight rates, track air waybills, manage dangerous-goods accounts and request invoices. As of this profile the company publishes no developer program, no public API reference and no machine-readable specification; system-to-system integration is arranged bilaterally with agents and forwarders.
image: https://cargo.csair.com/images/tab-icon.ico
layout: provider
modified: '2026-08-09'
name: China Southern Air Logistics
nav: Providers
network: true
overview: 'China Southern Air Logistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Cargo, Air Freight, Logistics, and Freight.


  China Southern Air Logistics'' developer surface includes support, signup flow, pricing, product news, and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/china-southern-air-logistics/china-southern-air-logistics-2026-09-02T145054.png
security:
- kind: domain-security
  name: China Southern Air Logistics Domain Security
  slug: china-southern-air-logistics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: china-southern-air-logistics
tags:
- Company
- Air Cargo
- Air Freight
- Logistics
- Freight
- Shipping
- Transportation
- Supply Chain
- Aviation
- China
- Cargo Tracking
website: https://cargo.csair.com/pages/home
---
