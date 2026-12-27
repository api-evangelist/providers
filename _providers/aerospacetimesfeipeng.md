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
  type: Website
  url: https://www.htsdfp.com/
- group: company
  title: ''
  type: About
  url: https://www.htsdfp.com/About
- group: other
  title: ''
  type: Products
  url: https://www.htsdfp.com/Product
- group: operate
  title: ''
  type: Support
  url: https://www.htsdfp.com/ContactUs
- group: company
  title: ''
  type: Blog
  url: https://www.htsdfp.com/New
- group: company
  title: ''
  type: Press
  url: https://www.htsdfp.com/Media
- group: company
  title: ''
  type: Careers
  url: https://www.htsdfp.com/Job/list
- group: company
  title: ''
  type: Partners
  url: https://www.htsdfp.com/Cooperate
- group: other
  title: ''
  type: Copyright
  url: https://www.htsdfp.com/Copyright
- group: commercial
  title: ''
  type: Legal
  url: https://www.htsdfp.com/Disclaimer
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/aerospacetimesfeipeng
- group: auth
  href: https://artifacts.apis.io/aerospacetimesfeipeng/security/aerospacetimesfeipeng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerospacetimesfeipeng-domain-security.yml
coverage:
  checked: '2026-09-12'
  detail: Aerospace Times Feipeng is a CASC/SF Express cargo-UAV manufacturer whose entire public web presence (www.htsdfp.com, Chinese and English) is a hardware marketing site — products, scenarios, news, an AOPA pilot training centre and a sales contact form — with no developer, API, SDK or integration section anywhere in the navigation, no occurrence of "API", "SDK", "接口" or "开发者" in the page source, no GitHub organisation, and NXDOMAIN on api./developer./docs./open.htsdfp.com; its "无人机运行管控系统" (UAV operation control system) is sold as a delivered enterprise system, not as a callable service.
  evidence:
  - status: 200
    url: https://www.htsdfp.com/
  - status: 200
    url: https://www.htsdfp.com/En
  - status: 404
    url: https://www.htsdfp.com/openapi.json
  - status: 404
    url: https://www.htsdfp.com/llms.txt
  - status: 404
    url: https://www.htsdfp.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/htsdfp
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: Aerospace Times Feipeng Co., Ltd. (航天时代飞鹏有限公司) is a Chinese unmanned transport aircraft manufacturer founded in 2020 in the Huaqiao Economic Development Zone of Kunshan, Jiangsu, as a mixed-ownership enterprise launched by the China Aerospace Science and Technology Corporation (CASC) together with SF Express. It designs, manufactures and operates cargo UAV systems across three payload/range classes — the Double 1000 (1000 kg / 1000 km trunk-line), Double 100 (branch-line) and Double 10 (last-mile) series — alongside special aircraft, ground control stations, an unmanned aircraft operation control system, and an AOPA-certified UAV pilot training centre. Its FP-98 "Leo" large fixed-wing UAV received a CAAC type certificate in April 2024. The company publishes a corporate marketing website in Chinese and English; it operates no public developer program and publishes no machine-readable API contract.
image: https://www.htsdfp.com/UploadFiles/2025-07-11/etwwzchg62n8xnq3.png
layout: provider
modified: '2026-09-12'
name: Aerospace Times Feipeng
nav: Providers
network: true
overview: 'Aerospace Times Feipeng is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Drones, UAV, and Logistics.


  Aerospace Times Feipeng''s developer surface includes support, engineering blog, legal docs, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.35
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aerospacetimesfeipeng/aerospacetimesfeipeng-2026-10-11T093017.png
security:
- kind: domain-security
  name: Aerospace Times Feipeng Domain Security
  slug: aerospacetimesfeipeng-domain-security
  summary_line: DNSSEC
slug: aerospacetimesfeipeng
tags:
- Company
- Aerospace
- Drones
- UAV
- Logistics
- Manufacturing
- Aviation
- Low-Altitude Economy
- China
website: https://www.htsdfp.com/
---
