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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wix Site MCP endpoint served from the official AVATR Hong Kong site. Answers an anonymous JSON-RPC tools/list with 9 tools over the public marketing site (business details, in-site search, plus Wix do
  name: AVATR Hong Kong site MCP
  slug: avatr-hong-kong-site-mcp
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.avatr.com/en
- group: agent
  href: https://artifacts.apis.io/avatr-technology/llms/avatr-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avatr-technology-llms.txt
- group: agent
  href: https://artifacts.apis.io/avatr-technology/mcp/avatr-technology-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avatr-technology-mcp.yml
- group: auth
  href: https://artifacts.apis.io/avatr-technology/security/avatr-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avatr-technology-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.avatr.com/en/about
- group: other
  title: AVATR 11
  type: Product
  url: https://www.avatr.com/en/11
- group: other
  title: AVATR 12
  type: Product
  url: https://www.avatr.com/en/12
- group: other
  title: AVATR 06
  type: Product
  url: https://www.avatr.com/en/06
- group: other
  title: AVATR 07
  type: Product
  url: https://www.avatr.com/en/07
- group: other
  title: CHN smart-EV platform
  type: Product
  url: https://www.avatr.com/en/chn
- group: other
  title: ''
  type: Design
  url: https://www.avatr.com/en/design
- group: company
  title: ''
  type: Newsroom
  url: https://www.avatr.com/newscenter
- group: operate
  title: ''
  type: Contact
  url: mailto:contactus@avatr.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avatr.com/protocol?type=10181001
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avatr.com/protocol?type=10181009
- group: other
  title: ''
  type: MobileApp
  url: https://www.avatr.com/en/download
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/%E9%98%BF%E7%BB%B4%E5%A1%94%E7%A7%91%E6%8A%80/
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/avatr_design
- group: other
  title: Hiive
  type: SecondaryMarket
  url: https://www.hiive.com/securities/avatr-technology-stock
- group: other
  href: https://artifacts.apis.io/avatr-technology/privacy/avatr-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avatr-technology-privacy-policy.yml
created: '2026-08-06'
description: 'AVATR Technology (Chongqing) Co., Ltd. (阿维塔科技) is a Chinese premium intelligent electric-vehicle manufacturer headquartered in Chongqing, founded in 2018 as a joint venture in which Changan Automobile and CATL are the two largest shareholders and Huawei supplies the smart-cockpit and advanced driver-assistance stack. Its vehicles — the AVATR 11 and 12, the volume 06 and 07 (battery-electric and range-extended), and the limited 011 and 012 — are built on the jointly developed CHN smart-EV platform, a six-layer architecture spanning the mechanical, energy, electronic/electrical architecture, vehicle operating system, vehicle function application and cloud big-data layers. AVATR produced 73,606 vehicles in 2024 and sells through mainland China plus overseas markets including Hong Kong, Singapore, Thailand, Sri Lanka, the UAE and Qatar, with design and engineering offices in Shanghai and Munich. AVATR is a vehicle manufacturer, not a software vendor: www.avatr.com is a marketing
  and configurator site with no developer portal, no public API, no SDK and no machine-readable specification. The only live agent surface anywhere on an AVATR hostname is platform-provided — the official Hong Kong site runs on Wix and exposes the Wix Site MCP endpoint plus a Wix-generated llms.txt over its public marketing content.'
image: https://static.avatr.com/pc-website/favicon.ico
layout: provider
mcp_servers:
- description: The AVATR Hong Kong site (www.avatr.hk) is built on Wix and exposes the Wix Site MCP endpoint at https://www.avatr.hk/_api/mcp. It answers an anonymous JSON-RPC tools/list with 9 tools. This is a PLAT
  name: Avatr Hong Kong site MCP server
  slug: avatr-hong-kong-site-mcp-server
modified: '2026-08-06'
name: Avatr Technology
nav: Providers
network: true
overview: Avatr Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Smart Cockpit, and Autonomous Driving.
random_paper: 31
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 12.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avatr-technology/avatr-technology-2026-08-07T162016.png
security:
- kind: domain-security
  name: Avatr Technology Domain Security
  slug: avatr-technology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: avatr-technology
tags:
- Company
- Automotive
- Electric Vehicles
- Smart Cockpit
- Autonomous Driving
- Manufacturing
- China
- Consumer
website: https://www.avatr.com/en
---
