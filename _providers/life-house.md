---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.lifehousehotels.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.larkhotels.com/ — a different registrable domain (lifehousehotels.com -> larkhotels.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.larkhotels.com/blog
- group: agent
  href: https://artifacts.apis.io/life-house/llms/life-house-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/life-house-llms.txt
- group: agent
  href: https://artifacts.apis.io/life-house/well-known/life-house-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/life-house-well-known.yml
- group: auth
  href: https://artifacts.apis.io/life-house/security/life-house-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/life-house-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lifehousehotels.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/life-house-stock
- group: other
  title: ''
  type: Successor
  url: https://www.larkhospitality.com/
- group: other
  title: ''
  type: SuccessorProduct
  url: https://www.diamo.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Life-House
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/life-house-hotels
coverage:
  checked: '2026-08-25'
  detail: Life House was absorbed into the Lark Hospitality joint venture in December 2024 and its own domain lifehousehotels.com now returns HTTP 301 to www.larkhotels.com for every path, including /openapi.json and all eight /.well-known/ discovery paths; no api/developer/docs subdomain resolves in DNS, and its GitHub organization — renamed to Diamo after the revenue-management platform was spun out — holds one public repository, a fork of the third-party Numeral-js library.
  evidence:
  - status: 301
    url: https://www.lifehousehotels.com/
  - status: 403
    url: https://www.lifehousehotels.com/openapi.json
  - status: 404
    url: https://www.lifehousehotels.com/llms.txt
  - status: 404
    url: https://www.lifehousehotels.com/.well-known/agent-card.json
  - status: 404
    url: https://www.lifehousehotels.com/.well-known/security.txt
  - status: 200
    url: https://api.github.com/orgs/Life-House
  - status: 404
    url: https://www.diamo.ai/openapi.json
  - status: 200
    url: https://www.hiive.com/securities/life-house-stock
  reason: defunct
  state: none
created: '2026-08-25'
description: 'Life House was a vertically integrated hotel software, brand and management company founded in 2017 and headquartered in Miami Beach, Florida. It built its own back-of-house operating system — property management, revenue management, digital marketing and financial operations — for independent hotels, ran more than 50 properties across the United States, Mexico and Canada, and from 2021 sold the platform to third-party hoteliers. It raised over $100M from Inovia Capital, KAYAK, Tiger Global, Trinity Ventures, Sound Ventures and JLL. In December 2024 Life House combined its management portfolio with Lark Hotels to form Lark Hospitality — in which Lark holds the controlling interest — and spun its AI revenue-management platform out as Diamo. Life House never operated a public developer program: it was a consumer of hotel APIs (notably the Mews Open API) rather than a publisher of one, lifehousehotels.com now 301-redirects to larkhotels.com, no api/developer/docs subdomain resolves
  in DNS, and its GitHub organization holds a single fork of a third-party JavaScript library.'
layout: provider
modified: '2026-10-06'
name: Life House
nav: Providers
network: true
overview: 'Life House is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Travel, and Hotel Management Software.


  Life House''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.49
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/life-house/life-house-2026-09-02T150258.png
security:
- kind: domain-security
  name: Life House Domain Security
  slug: life-house-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: life-house
tags:
- Company
- Hospitality
- Hotels
- Travel
- Hotel Management Software
- Property Management
- Revenue Management
- Real Estate
website: https://www.lifehousehotels.com/
---
