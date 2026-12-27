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
- group: other
  href: https://artifacts.apis.io/vertaxi/hosts/vertaxi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vertaxi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vertaxi/security/vertaxi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertaxi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vertaxi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vertaxi.com/News/index.html
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/vertaxi
coverage:
  checked: '2026-12-24'
  detail: Vertaxi (御风未来) builds eVTOL aircraft and www.vertaxi.com is a corporate/news site (公司简介, 产品介绍, 新闻资讯) with no developer, docs or API links, and no OpenAPI, AsyncAPI, GraphQL or MCP contract answered on www.vertaxi.com or api.vertaxi.com.
  evidence:
  - status: 200
    url: https://www.vertaxi.com/
  - status: 200
    url: https://www.vertaxi.com/News/index.html
  - status: 404
    url: https://www.vertaxi.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Vertaxi (御风未来; legal entity 御风未来飞行科技（广东）有限公司) is a Chinese air-mobility company developing safe, cost-effective, green and intelligent electric vertical take-off and landing (eVTOL) aircraft under the vision of "air travel everyone can enjoy". Its Matrix 1 is a five-seat, all-electric compound-wing eVTOL with a self-developed, loosely coupled multi-redundant flight-control architecture and a domestically sourced core supply chain. The company has research, manufacturing and flight-test bases in Shanghai and the Guangdong-Hong Kong-Macao Greater Bay Area. Its public website is a corporate and news site; no public developer API is advertised there.
image: https://www.vertaxi.com/vancheerfile/images/2023/1/20230130144929134.png
layout: provider
modified: '2026-12-24'
name: Vertaxi
nav: Providers
network: true
overview: 'Vertaxi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eVTOL, Aviation, Urban Air Mobility, and Electric Aircraft.


  Vertaxi''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vertaxi Domain Security
  slug: vertaxi-domain-security
  summary_line: DMARC
slug: vertaxi
tags:
- Company
- eVTOL
- Aviation
- Urban Air Mobility
- Electric Aircraft
- Low-Altitude Economy
- China
website: https://www.vertaxi.com/
---
