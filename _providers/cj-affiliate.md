---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 10
  name: CJ Affiliate Agentic Access
  operation_count: 24
  slug: cj-affiliate-agentic-access
  summary_line: 24 operations · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://commissions.api.cj.com/query
  baseurl_source: declared
  description: GraphQL API serving near-real-time commission and transaction data. The publisherCommissions and advertiserCommissions queries return commission records filtered by posting, event or locking date rang
  name: CJ Commission Detail API
  slug: cj-affiliate-commission-detail-api
- baseURL: https://ads.api.cj.com/query
  baseurl_source: declared
  description: 'GraphQL API for product discovery, product feeds and catalog management across advertiser feeds. Ten queries cover common products, retail shoppingProducts (including GTIN and Google product category '
  name: CJ Product Search API
  slug: cj-affiliate-product-search-api
- baseURL: https://advertiser-lookup.api.cj.com
  baseurl_source: declared
  description: Publisher-side REST API for finding advertisers in the CJ network by CID, program name, program URL or keywords, joined or not joined, returning account status, 7-day and 3-month EPC, primary category
  name: CJ Affiliate Advertiser Lookup API
  phrasing_intents:
  - id: advertiserLookup
    intent: Look up advertisers and program details
    question: How do I find an advertiser's program details by name or URL?
  phrasing_ops: 1
  slug: cj-affiliate-advertiser-lookup-api
- baseURL: https://link-search.api.cj.com
  baseurl_source: declared
  description: Publisher-side REST API for finding placeable advertiser links across the whole CJ network in one call - by keyword, sub-category, link type, promotion type and dates, language, targeted country, rela
  name: CJ Affiliate Link Search API
  phrasing_intents:
  - id: linkSearch
    intent: Search advertiser links
    question: How do I find links for a particular advertiser?
  phrasing_ops: 1
  slug: cj-affiliate-link-search-api
- baseURL: https://publisher-lookup.api.cj.com
  baseurl_source: declared
  description: Advertiser-side REST API for looking up the publishers joined to a program - program terms with accept and expiry dates and join status, promotional methods, websites and PIDs with categories, country
  name: CJ Affiliate Publisher Lookup API
  phrasing_intents:
  - id: publisherLookup
    intent: Look up joined publishers in a program
    question: Which publishers have joined my program and accepted the terms?
  phrasing_ops: 1
  slug: cj-affiliate-publisher-lookup-api
- description: GraphQL API through which advertisers submit the full transaction lifecycle - createOrders for new orders, restateOrders for changes and additions, cancelOrders for full corrections. CJ takes a determ
  name: CJ Affiliate Advertiser Tracking API
  slug: cj-affiliate-tracking-api
- baseURL: https://clicks.api.cj.com
  baseurl_source: declared
  description: Server-to-server JSON REST API through which CJ partners register a consumer click and receive back the final landing-page URL carrying the cjevent tracking parameter. Supports bounceless tracking exp
  name: CJ Affiliate Click Events API
  phrasing_intents:
  - id: createClickEvent
    intent: Register a click and get a tracked URL
    question: How do I track a consumer click on a publisher link server-side?
  phrasing_ops: 1
  slug: cj-affiliate-click-events-api
- baseURL: https://publishertracking.api.cj.com
  baseurl_source: declared
  description: Server-to-server JSON REST API through which publishers exchange a standard CJ tracking link for a final destination URL, taking the consumer straight to the advertiser where a bounceless journey is a
  name: CJ Affiliate Publisher Tracking API
  phrasing_intents:
  - id: resolveClickDestination
    intent: Resolve a publisher click to a bounceless destination
    question: How do I turn a publisher click URL into a bounceless advertiser destination?
  phrasing_ops: 1
  slug: cj-affiliate-publisher-tracking-api
- baseURL: https://commission-detail.api.cj.com
  baseurl_source: declared
  description: DEPRECATED XML REST API for near-real-time commission and item-detail data. CJ's own documentation states it was to be removed on 1 June 2019 and directs integrators to the GraphQL Commission Detail A
  name: CJ Affiliate Commission Detail API (Legacy)
  phrasing_intents:
  - id: commissionDetailLegacy
    intent: Get near-real-time commission records (legacy)
    question: Can I still pull near-real-time commission data with the legacy v3 endpoint?
  - id: commissionItemDetailLegacy
    intent: Get item-level detail for a commission (legacy)
    question: Can I still see the item-level detail behind a commission with the legacy endpoint?
  phrasing_ops: 2
  slug: cj-affiliate-commission-detail-legacy-api
artifact_total: 29
asyncapis:
- description: 'CJ Affiliate''s ONLY event/streaming surface: the GraphQL subscriptions declared on the ads API at https://ads.api.cj.com/query. These are bulk catalog downloads — a subscription requests an advertiser'
  name: CJ Affiliate Product Catalog Streaming API
  slug: cj-affiliate-ads-asyncapi
collections:
- collection_type: open
  name: CJ Affiliate Advertiser Lookup API
  slug: open-cj-affiliate-advertiser-lookup-api
- collection_type: open
  name: CJ Affiliate Click Events API
  slug: open-cj-affiliate-click-events-api
- collection_type: open
  name: CJ Affiliate Commission Detail (Legacy) API
  slug: open-cj-affiliate-commission-detail-legacy-api
- collection_type: open
  name: CJ Affiliate Link Search API
  slug: open-cj-affiliate-link-search-api
- collection_type: open
  name: CJ Affiliate Publisher Lookup API
  slug: open-cj-affiliate-publisher-lookup-api
- collection_type: open
  name: CJ Affiliate Publisher Tracking API
  slug: open-cj-affiliate-publisher-tracking-api
- collection_type: open
  name: CJ Affiliate APIs
  slug: open-cj-affiliate
common:
- group: agent
  href: https://artifacts.apis.io/cj-affiliate/agentic-access/cj-affiliate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cj-affiliate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cj-affiliate/security/cj-affiliate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cj-affiliate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cj-affiliate/authentication/cj-affiliate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cj-affiliate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cj.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cj-affiliate-by-conversant
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cj.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.cj.com/account/personal-access-tokens
- group: commercial
  href: https://artifacts.apis.io/cj-affiliate/plans/cj-affiliate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cj-affiliate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cj-affiliate/rate-limits/cj-affiliate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cj-affiliate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cj-affiliate/finops/cj-affiliate-finops.yml
  title: ''
  type: FinOps
  url: finops/cj-affiliate-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://junction.cj.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cj.com/docs/rest-apis/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cj.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cj.com/graphql/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cj.com/account/personal-access-tokens
- group: operate
  title: ''
  type: Support
  url: https://www.cj.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.cj.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cj.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cj.com/legal/privacy
- group: company
  title: ''
  type: Partners
  url: https://www.cj.com/advertiser/tech-partners
- group: docs
  href: https://artifacts.apis.io/cj-affiliate/graphql/cj-affiliate-graphql.md
  title: ''
  type: GraphQL
  url: graphql/cj-affiliate-graphql.md
- group: design
  href: https://artifacts.apis.io/cj-affiliate/conventions/cj-affiliate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cj-affiliate-conventions.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/conventions/cj-affiliate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cj-affiliate-conventions.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/errors/cj-affiliate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cj-affiliate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/lifecycle/cj-affiliate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cj-affiliate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cj-affiliate/lifecycle/cj-affiliate-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cj-affiliate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/conformance/cj-affiliate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cj-affiliate-conformance.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/data-model/cj-affiliate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cj-affiliate-data-model.yml
- group: start
  href: https://artifacts.apis.io/cj-affiliate/sandbox/cj-affiliate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cj-affiliate-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cj-affiliate/components/cj-affiliate-components.yml
  title: ''
  type: Components
  url: components/cj-affiliate-components.yml
- group: build
  href: https://artifacts.apis.io/cj-affiliate/packages/cj-affiliate-packages.yml
  title: ''
  type: Packages
  url: packages/cj-affiliate-packages.yml
- group: agent
  href: https://artifacts.apis.io/cj-affiliate/llms/cj-affiliate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cj-affiliate-llms.txt
- group: agent
  href: https://artifacts.apis.io/cj-affiliate/mcp/cj-affiliate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cj-affiliate-mcp.yml
- group: build
  href: https://artifacts.apis.io/cj-affiliate/mcp/cj-affiliate-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cj-affiliate-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cj-affiliate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/cj-affiliate/asyncapi/cj-affiliate-ads-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/cj-affiliate-ads-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/cj-affiliate/terms/cj-affiliate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cj-affiliate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cj-affiliate/eligibility/cj-affiliate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cj-affiliate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cj-affiliate/ai-preferences/cj-affiliate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cj-affiliate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cj-affiliate/data-license/cj-affiliate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cj-affiliate-data-license.yml
created: '2026-07-05'
description: CJ Affiliate (formerly Commission Junction) is one of the largest affiliate marketing networks, connecting publishers with thousands of advertiser programs. Its current developer platform is three GraphQL APIs - Commission Detail at commissions.api.cj.com for near-real-time commission and transaction data, Product Search / Ads at ads.api.cj.com for product discovery, product feeds and catalog writes, and Advertiser Tracking at tracking.api.cj.com for submitting, restating and cancelling orders. Alongside them CJ still documents a family of classic XML REST APIs - Link Search, Advertiser Lookup, Publisher Lookup, the Automated Offer Feed and a deprecated Commission Detail - plus two JSON click-tracking APIs, the Click Events API and the Publisher Tracking API. Everything authenticates with a single long-lived personal access token minted by hand in the CJ developer portal; there is no OAuth, no scopes and no programmatic token issuance. GraphQL introspection is open and unauthenticated
  on all three endpoints.
finops:
- has_sources: true
  method: derived
  name: CJ Affiliate Finops
  primary_unit: ''
  service_category: ''
  slug: cj-affiliate-finops
  template: true
graphqls:
- description: CJ Affiliate's current developer surface is **GraphQL**. There are **three**
  name: CJ Affiliate GraphQL APIs
  slug: cj-affiliate-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cj-affiliate.png
layout: provider
modified: '2026-08-13'
name: CJ Affiliate
nav: Providers
network: true
overview: 'CJ Affiliate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including CJ Commission Detail API, CJ Product Search API, Advertiser Lookup API, and 6 more. Tagged areas include Affiliate Marketing, Affiliate Network, Commissions, Product Search, and Publishers.


  The CJ Affiliate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CJ Affiliate''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, signup flow, and 33 more developer resources.'
plans:
- name: CJ Affiliate Plans Pricing
  plan_count: 2
  slug: cj-affiliate-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 6
  name: CJ Affiliate Rate Limits
  slug: cj-affiliate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: CJ Affiliate API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: cj-affiliate-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.13
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 67.0
    developer_ergonomics: 16.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cj-affiliate/cj-affiliate-2026-07-25T205448.png
security:
- kind: authentication
  name: CJ Affiliate Authentication
  slug: cj-affiliate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CJ Affiliate Domain Security
  slug: cj-affiliate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: cj-affiliate-discover-products
  slug: cj-affiliate-discover-products
  url: https://artifacts.apis.io/cj-affiliate/skills/cj-affiliate-discover-products.md
- name: cj-affiliate-find-links-to-promote
  slug: cj-affiliate-find-links-to-promote
  url: https://artifacts.apis.io/cj-affiliate/skills/cj-affiliate-find-links-to-promote.md
- name: cj-affiliate-reconcile-commissions
  slug: cj-affiliate-reconcile-commissions
  url: https://artifacts.apis.io/cj-affiliate/skills/cj-affiliate-reconcile-commissions.md
- name: cj-affiliate-submit-orders
  slug: cj-affiliate-submit-orders
  url: https://artifacts.apis.io/cj-affiliate/skills/cj-affiliate-submit-orders.md
slug: cj-affiliate
tags:
- Affiliate Marketing
- Affiliate Network
- Commissions
- Product Search
- Publishers
- Advertisers
- GraphQL
- E-Commerce
- Product Feeds
- Conversion Tracking
- Attribution
- Performance Marketing
- Retail
- Coupons
website: https://www.cj.com/
---
