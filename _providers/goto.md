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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/goto/security/goto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goto-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/goto/llms/goto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goto-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.gotocompany.com/en
- group: company
  title: ''
  type: About
  url: https://www.gotocompany.com/en/about-us
- group: other
  title: ''
  type: Products
  url: https://www.gotocompany.com/en/products
- group: company
  title: ''
  type: Blog
  url: https://www.gotocompany.com/en/news/press
- group: operate
  title: ''
  type: Support
  url: https://www.gotocompany.com/en/contact-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.gotocompany.com/en/investor-relations
- group: company
  title: ''
  type: Careers
  url: https://www.gotocompany.com/en/careers
- group: other
  title: ''
  type: Sustainability
  url: https://www.gotocompany.com/en/our-commitments/sustainability
created: '2026-07-17'
description: 'GoTo (PT GoTo Gojek Tokopedia Tbk, IDX: GOTO) is the largest technology group in Indonesia, formed in May 2021 through the merger of the on-demand and ride-hailing pioneer Gojek and the e-commerce marketplace Tokopedia. GoTo operates a super-app ecosystem spanning on-demand services (ride-hailing, food and grocery delivery, logistics), e-commerce, and financial technology through GoTo Financial (including GoPay, one of Indonesia''s leading digital wallets). The group serves Indonesia''s population of more than 270 million, connecting tens of millions of consumers with millions of merchants and driver-partners, and is estimated to contribute roughly 2 percent of Indonesia''s GDP. GoTo is backed by a roster of blue-chip investors including SoftBank Vision Fund, Alibaba, Google, Tencent, Temasek, and Sequoia Capital India. This company profile was surfaced as a SoftBank Vision Fund portfolio company and enriched by the API Evangelist pipeline. Note that GoTo Group''s developer
  surfaces are published per product (Gojek/GoBiz, Tokopedia, GoTo Financial/Midtrans) rather than at a single group-level developer portal; this record profiles the parent holding company.'
image: https://content.goinfra.co.id/img/OG%20Image%20-%20GoTo%20Home.jpg
layout: provider
modified: '2026-07-19'
name: GoTo
nav: Providers
network: true
overview: 'GoTo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Indonesia, Super App, and E-Commerce.


  GoTo''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.04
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
    developer_ergonomics: 7.1
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goto/goto-2026-07-25T220125.png
security:
- kind: domain-security
  name: GoTo Domain Security
  slug: goto-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: goto
tags:
- Company
- Consumer
- Indonesia
- Super App
- E-Commerce
- Ride Hailing
- On-Demand
- Fintech
- Digital Wallet
- Logistics
- Marketplace
website: https://www.gotocompany.com/en
---
