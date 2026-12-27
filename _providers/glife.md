---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API backing the Glife food-tech commerce and supply-chain platform. Exposes 535 queries, 870 mutations, and 139 subscriptions across ecommerce (customers, products, categories, orders, article
  name: Glife GraphQL API
  slug: graphql-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/glife/security/glife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glife.com.sg
- group: company
  title: ''
  type: Blog
  url: https://glife.com.sg/articles
- group: start
  title: ''
  type: SignUp
  url: https://glife.com.sg/register
- group: start
  title: ''
  type: Login
  url: https://glife.com.sg/login
- group: operate
  title: ''
  type: Support
  url: https://glife.com.sg/contact-us
- group: auth
  href: https://artifacts.apis.io/glife/authentication/glife-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glife-authentication.yml
- group: design
  href: https://artifacts.apis.io/glife/conventions/glife-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glife-conventions.yml
- group: design
  href: https://artifacts.apis.io/glife/data-model/glife-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glife-data-model.yml
- group: agent
  href: https://artifacts.apis.io/glife/mcp/glife-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/glife-mcp.yml
- group: agent
  href: https://artifacts.apis.io/glife/llms/glife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glife-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/glifetech
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/glifesg
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/glifegroup/
created: '2026-07-17'
description: Glife Technologies Pte Ltd is a Singapore-based food-tech company on a mission to grow a better food future across Southeast Asia. Glife operates a farm-to-table commerce and supply-chain platform that connects farmers and suppliers with restaurants, retailers, and consumers — spanning sourcing, pricing, ordering, inventory, warehousing, and delivery. Its web and mobile applications are backed by a GraphQL API (api-sg.glifeware.com) exposing commerce, content, and supply-chain operations. Glife is backed by 500 Global.
graphqls:
- description: GraphQL API backing the [Glife](https://glife.com.sg) food-tech commerce and supply-chain platform.
  name: Glife Technologies GraphQL API
  slug: glife-graphql
image: https://glife.com.sg/img/seo/og/Home.webp
layout: provider
modified: '2026-07-19'
name: Glife
nav: Providers
network: true
overview: 'Glife is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Grocery, Supply Chain, and E-Commerce.


  Glife''s developer surface includes engineering blog, signup flow, support, authentication, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glife/glife-2026-07-25T215902.png
security:
- kind: authentication
  name: Glife Authentication
  slug: glife-authentication
  summary_line: token · 0 schemes
- kind: domain-security
  name: Glife Domain Security
  slug: glife-domain-security
  summary_line: TLSv1.3 · DMARC
slug: glife
tags:
- Company
- Food Tech
- Grocery
- Supply Chain
- E-Commerce
- GraphQL
- Southeast Asia
- AgTech
- Logistics
website: https://glife.com.sg
---
