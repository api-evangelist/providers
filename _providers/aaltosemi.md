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
  href: https://artifacts.apis.io/aaltosemi/security/aaltosemi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aaltosemi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aaltosemi.com/en/
- group: company
  title: ''
  type: About
  url: https://www.aaltosemi.com/en/
- group: other
  title: ''
  type: Solutions
  url: https://www.aaltosemi.com/en/h-col-104.html
- group: company
  title: ''
  type: Blog
  url: https://www.aaltosemi.com/en/h-col-106.html
- group: company
  title: ''
  type: Careers
  url: https://www.aaltosemi.com/en/h-col-113.html
- group: operate
  title: ''
  type: Contact
  url: https://www.aaltosemi.com/en/h-col-107.html
- group: other
  title: ''
  type: Sustainability
  url: https://www.aaltosemi.com/en/h-col-105.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aaltosemi-inc
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://equityzen.com/company/aaltosemi/
- group: agent
  href: https://artifacts.apis.io/aaltosemi/llms/aaltosemi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aaltosemi-llms.txt
coverage:
  checked: '2026-09-05'
  detail: 'AaltoSemi is an IC packaging-substrate fab in Nanjing that sells physical BT and ABF substrates to chip makers, not software: www.aaltosemi.com is a six-page corporate CMS site with a Product Center, ESG, News, Careers and Contact section and no developer, API, or download area anywhere in it, and api./developer./developers./docs./portal. aaltosemi.com do not resolve in DNS.'
  evidence:
  - status: 200
    url: https://www.aaltosemi.com/en/
  - status: 404
    url: https://www.aaltosemi.com/openapi.json
  - status: 404
    url: https://www.aaltosemi.com/api-docs
  - status: 404
    url: https://www.aaltosemi.com/graphql
  - status: 404
    url: https://www.aaltosemi.com/llms.txt
  - status: 404
    url: https://www.aaltosemi.com/.well-known/agent-card.json
  - status: 404
    url: https://www.aaltosemi.com/.well-known/api-catalog
  - status: 0
    url: https://api.aaltosemi.com/openapi.json
  - status: 404
    url: https://github.com/aaltosemi
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: 'AaltoSemi (Chinese name 芯爱科技（南京）有限公司) is an integrated-circuit packaging substrate manufacturer founded on 8 May 2021 and headquartered in the Pukou Economic Development Zone in Nanjing, Jiangsu, China. The company designs and fabricates the organic substrates that carry the electrical connection between a semiconductor die and the printed circuit board, covering both BT and ABF material systems across Coreless, ETS, FCCSP, FCBGA (BT) and FCBGA (ABF) product families for consumer electronics, high-performance computing, communications, automotive and medical applications, and it offers those as an end-to-end service spanning R&D, design, production and test. Its Nanjing fab is a high-automation plant with a stated annual capacity of roughly 1.45 million substrate panels, and the company holds IATF 16949 and VDA 6.3 quality certifications and has filed more than twenty patents since founding. The name is taken from the Finnish designer Alvar Aalto. AaltoSemi is a hardware manufacturer:
  it sells physical substrates to chip makers and OSATs, and it publishes no public API, developer portal, SDK or machine-readable contract of any kind.'
image: https://www.aaltosemi.com/favicon.ico
layout: provider
modified: '2026-09-05'
name: Aaltosemi
nav: Providers
network: true
overview: 'Aaltosemi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Semiconductor Packaging, IC Substrates, and Advanced Packaging.


  Aaltosemi''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aaltosemi/aaltosemi-2026-10-11T092348.png
security:
- kind: domain-security
  name: Aaltosemi Domain Security
  slug: aaltosemi-domain-security
  summary_line: TLSv1.2
slug: aaltosemi
tags:
- Company
- Semiconductors
- Semiconductor Packaging
- IC Substrates
- Advanced Packaging
- Electronics Manufacturing
- Hardware
- FCBGA
- Nanjing
- China
website: https://www.aaltosemi.com/en/
---
