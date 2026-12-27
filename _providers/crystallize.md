---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Read-optimized GraphQL API for fetching structured product data, shapes, topics, price variants, stock, and rich content for storefronts. Queries are scoped to a tenant identifier and return path-base
  name: Crystallize Catalogue API
  slug: catalogue-api
- description: Semantic GraphQL API combining browse, search, and autocomplete in a single endpoint. Supports filtering, faceting, ranking, and rich product discovery experiences for storefronts.
  name: Crystallize Discovery / Search API
  slug: discovery-search-api
- description: Edge-distributed GraphQL API for cart, promotions, and checkout flows. Optimized for low-latency storefront writes during the buying journey.
  name: Crystallize Shop API
  slug: shop-api
- description: GraphQL API for creating, reading, and managing orders linked to a Crystallize tenant. Used by storefronts and back-office tooling to persist completed transactions.
  name: Crystallize Order API
  slug: order-api
- description: GraphQL API for managing recurring orders, subscription contracts, and renewal events for Crystallize-powered commerce experiences.
  name: Crystallize Subscription API
  slug: subscription-api
- description: 'Read/write GraphQL API for managing the product information model: shapes, items, topics, language, price variants, stock locations, and tenant configuration. Powers PIM tooling and back-office automa'
  name: Crystallize Core / PIM API
  slug: core-pim-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/crystallize/plans/crystallize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crystallize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crystallize/rate-limits/crystallize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crystallize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crystallize/finops/crystallize-finops.yml
  title: ''
  type: FinOps
  url: finops/crystallize-finops.yml
- group: auth
  href: https://artifacts.apis.io/crystallize/security/crystallize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crystallize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crystallize.com
- group: start
  title: ''
  type: Portal
  url: https://crystallize.com/learn
- group: docs
  title: ''
  type: Documentation
  url: https://crystallize.com/learn
- group: start
  title: ''
  type: Signup
  url: https://crystallize.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.crystallize.com
- group: commercial
  title: ''
  type: Pricing
  url: https://crystallize.com/plans
- group: company
  title: ''
  type: Blog
  url: https://crystallize.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CrystallizeAPI
- group: build
  title: ''
  type: SDKs
  url: https://crystallize.com/learn/open-source/sdks-and-libraries/js-api-client
- group: build
  title: ''
  type: CLI
  url: https://crystallize.com/learn/open-source/cli
- group: other
  title: ''
  type: Playground
  url: https://crystallize.com/learn/developer-guides/query-explorer/graphql-playground
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crystallize.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crystallize.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crystallize.com
- group: agent
  title: ''
  type: LlmsText
  url: https://crystallize.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crystallizeapi/ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crystallizeapi/ai-labs
created: '2026-05-23'
description: Crystallize is a headless product information management (PIM) and commerce platform built around a set of GraphQL APIs. It separates product storytelling from the commerce engine, exposing a Catalogue API for reading structured product data, a Discovery (Search) API for browse and search, a Shop API for cart and checkout, an Order/Subscription API, and a Core/PIM API for managing shapes, items, and tenants.
finops:
- has_sources: false
  method: generated
  name: Crystallize Finops
  primary_unit: ''
  service_category: API
  slug: crystallize-finops
  template: true
graphqls:
- description: Read-optimized GraphQL API for fetching structured product data, shapes, topics, price variants, stock, and rich content for storefronts. Queries are scoped to a tenant identifier and return path-base
  name: Crystallize GraphQL API
  slug: crystallize-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crystallize.png
layout: provider
modified: '2026-05-23'
name: Crystallize
nav: Providers
network: true
overview: 'Crystallize is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Commerce, Headless Commerce, Product Information Management, GraphQL, and Catalog.


  Crystallize''s developer surface includes developer portal, documentation, signup flow, pricing, engineering blog, GitHub presence, CLI, and 14 more developer resources.'
plans:
- name: Crystallize Plans Pricing
  plan_count: 1
  slug: crystallize-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Crystallize Rate Limits
  slug: crystallize-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crystallize/crystallize-2026-06-20T175316.png
security:
- kind: domain-security
  name: Crystallize Domain Security
  slug: crystallize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crystallize
tags:
- Commerce
- Headless Commerce
- Product Information Management
- GraphQL
- Catalog
- Search
- Order
- Subscription
website: https://crystallize.com
---
