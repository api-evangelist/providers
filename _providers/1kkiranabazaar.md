---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.1knetworks.in/blog/
- group: auth
  href: https://artifacts.apis.io/1kkiranabazaar/security/1kkiranabazaar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1kkiranabazaar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.1knetworks.in/
coverage:
  checked: '2026-09-05'
  detail: '1K Kirana Bazaar sells a franchise operating system to kirana store owners as an end-user product — a PoS, a retailer app and a consumer ordering app — and has never run a developer program: its only live site, www.1knetworks.in, is a one-page Astro build whose whole navigation is in-page anchors (#home, #platform, #cta) with no /developers, /docs or /api page to reach and no occurrence of the words API, SDK, webhook or developer in its rendered text, while the former primary domain www.1knetworks.com returns HTTP 525 on every path and each of the eleven API hosts the Wayback Machine records for it (api., api-gateway., vendor-api., wms-staging-api., go-api-staging.1knetworks.com and siblings) is NXDOMAIN today.'
  evidence:
  - status: 403
    url: https://www.1knetworks.in/
  - status: 200
    url: https://www.1knetworks.in/.well-known/security.txt
  - status: 200
    url: https://www.1knetworks.in/.well-known/agent-card.json
  - status: 403
    url: https://www.1knetworks.in/this-path-cannot-exist-xyz9-1k
  - status: 403
    url: https://www.1knetworks.in/openapi.json
  - status: 200
    url: https://www.1knetworks.in/robots.txt
  - status: 525
    url: https://www.1knetworks.com/
  - status: 525
    url: https://www.1knetworks.com/openapi.json
  - status: 200
    url: https://web.archive.org/cdx/search/cdx?url=1knetworks.com&matchType=domain
  - status: 404
    url: https://registry.npmjs.org/1knetworks
  - status: 200
    url: https://equityzen.com/company/1kkiranabazaar
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: '1K Kirana Bazaar (legal entity Odicea Distribution Technologies Private Limited, also trading as 1K Networks) is a Gurugram, Haryana based Indian kirana-tech company founded in 2018 by Kumar Sangeetesh, Sachin Sharma and Abhishek Halder. It franchised neighbourhood grocery stores across Delhi NCR, Haryana, Rajasthan and Uttar Pradesh and gave them an operating stack — a point-of-sale and inventory system, direct FMCG sourcing through its own B2B distribution network, store-level analytics, payments, the Farm Gold private label, the OneClub loyalty programme, and a consumer ordering app that turned the store into a local fulfilment point. At its peak the company reported around 1,000 partner stores, more than a million customers and coverage of 25-plus districts, and it raised roughly $36-44 million across seed, Series A ($7M, 2021), Series B ($25M, 2022) and a 2023 bridge round from Info Edge Ventures, Falcon Edge Capital, Alpha Wave Global and Quiet Capital. Operations all
  but stopped in May 2024 amid a funding shortfall and reported bankruptcy and distress-sale discussions, after headcount fell from over 1,000 to roughly 30. The company never operated a public developer program: there is no developer portal, API reference, OpenAPI or other machine-readable specification, SDK, package or webhook catalogue on any domain it controls, and the API hosts it once ran internally (api., api-gateway., vendor-api., wms-*-api., go-api-staging.1knetworks.com) are all NXDOMAIN today. The company''s own surviving web presence is the single-page marketing site at www.1knetworks.in, whose WHOIS registrant organization is Odicea Distribution Technologies Private Limited.'
layout: provider
modified: '2026-10-06'
name: 1K Kirana Bazaar
nav: Providers
network: true
overview: '1K Kirana Bazaar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Commerce, and Grocery.


  1K Kirana Bazaar''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/1kkiranabazaar/1kkiranabazaar-2026-10-11T134227.png
security:
- kind: domain-security
  name: 1K Kirana Bazaar Domain Security
  slug: 1kkiranabazaar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 1kkiranabazaar
tags:
- Company
- Retail
- E-Commerce
- Commerce
- Grocery
- B2B
- Supply Chain
- Distribution
- Point-of-Sale
- India
website: https://www.1knetworks.in/
---
