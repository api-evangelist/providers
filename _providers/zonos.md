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
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The Zonos Graph is the company's supported integration surface — a single GraphQL endpoint covering landed cost, classification, country of origin, export control, item and party restriction screening
  name: Zonos Graph (GraphQL API)
  slug: zonos-graph-graphql-api
- description: Legacy REST endpoint that returns a complete breakdown of the duties, taxes and fees making up a total landed cost for a shipment. Requires a `zonos-version` request header. Zonos documents its REST l
  name: Zonos Landed Cost REST API (legacy)
  slug: zonos-landed-cost-rest-api
- description: Legacy REST endpoints for harmonizing a catalog to HS codes one item at a time or in bulk, with a group identifier for retrieving bulk results. Documented paths are /v1/classify, /v1/classify/:id, /v1
  name: Zonos Classify REST API (legacy)
  slug: zonos-classify-rest-api
- description: Legacy REST endpoint returning international shipping rates for carriers and service levels. Documented path is /v1/shipment_rating. Declared end-of-life in favor of the Graph.
  name: Zonos Rating REST API (legacy)
  slug: zonos-rating-rest-api
- description: Legacy REST endpoint that accepts the details of a shopper's completed order and returns the Zonos-specific order ID. Documented path is /v1/orders. Declared end-of-life in favor of the Graph.
  name: Zonos Order Complete REST API (legacy)
  slug: zonos-order-complete-rest-api
- description: Legacy REST integration surface for Zonos Checkout, listed on the Zonos REST API reference index. No base URL or endpoint path was resolvable from the public reference page on 2026-07-30, so none is a
  name: Zonos Checkout REST API (legacy)
  slug: zonos-checkout-rest-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/zonos/security/zonos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zonos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zonos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zonos.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://zonos.com/developer
- group: docs
  href: https://artifacts.apis.io/zonos/graphql/zonos-graphql-schema.json
  title: ''
  type: GraphQL
  url: graphql/zonos-graphql-schema.json
- group: auth
  title: ''
  type: Authentication
  url: https://zonos.com/docs/account/retrieve-graphql-key
- group: auth
  title: ''
  type: OAuth
  url: https://zonos.com/docs/supply-chain/oauth
- group: operate
  title: ''
  type: RateLimits
  url: https://zonos.com/docs/supply-chain/rate-limiting
- group: design
  title: ''
  type: Webhooks
  url: https://zonos.com/docs/supply-chain/webhooks
- group: commercial
  title: ''
  type: Pricing
  url: https://zonos.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://account.zonos.com/register
- group: start
  title: ''
  type: Portal
  url: https://dashboard.zonos.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zonos.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zonos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zonos
- group: company
  title: ''
  type: Blog
  url: https://zonos.com/all-posts
- group: company
  title: ''
  type: About
  url: https://zonos.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://zonos.com/contact-support
- group: agent
  title: ''
  type: LLMSTxt
  url: https://zonos.com/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://zonos.com/sitemap.xml
created: '2026-07-30'
description: Zonos is a cross-border trade technology company headquartered in St. George, Utah, United States, that sells customs and trade compliance as an API. Its products calculate landed cost (duty, tax, brokerage and carrier fees), classify goods to HS codes with AI, screen parties and items against restricted and denied lists, rate and label international parcels, generate customs documents, submit postal PDDP declarations to destination posts, and file CBP entries for consolidated air consignments. It sits in the middle of the chain — between merchants, carriers, postal operators and freight consolidators on one side and customs authorities on the other — and is one of the few organizations in this tier whose integration surface is genuinely public rather than a customer-contract portal. A single unified GraphQL endpoint at https://api.zonos.com/graphql answers unauthenticated introspection (1,396 types, 170 queries, 153 mutations, harvested 2026-07-30), the reference is browsable
  without login at https://zonos.com/developer, and a legacy REST v1 layer remains documented but is declared end-of-life. Calling anything real still requires a credential token from the Zonos Dashboard, which is self-serve only for Shopify merchants; every other platform is routed through sales and an account agreement.
image: https://zonos.com/images/zonos-logo-social-sharing.webp
layout: provider
modified: '2026-07-30'
name: Zonos
nav: Providers
network: true
overview: 'Zonos is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, United States, Customs, and Trade Compliance.


  Zonos'' developer surface includes documentation, API reference, authentication, pricing, signup flow, developer portal, engineering blog, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.3
  provenance: null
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
screenshot: https://apis.io/screenshots/zonos/zonos-2026-09-02T171834.png
security:
- kind: domain-security
  name: Zonos Domain Security
  slug: zonos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zonos
tags:
- Logistics
- Supply Chain
- United States
- Customs
- Trade Compliance
- Landed Cost
- Duty and Tax
- HS Classification
- Cross-Border Commerce
- Parcel
- Postal
- Track and Trace
- Standards
website: https://zonos.com/
---
