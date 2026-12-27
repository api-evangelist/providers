---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: StockX Agentic Access
  operation_count: 32
  slug: stockx-agentic-access
  summary_line: 32 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.stockx.com/v2
  baseurl_source: declared
  description: Batch APIs enable a user to create, update, delete listings in bulk. Batch APIs are asynchronous in nature and we provide mechanisms to poll the API so that you can keep track of the batch completion.
  name: StockX Batch API
  phrasing_intents:
  - id: CreateListings
    intent: Create a batch of listings
    question: How do I list many items at once?
  - id: GetListingCreateBatch
    intent: Check a listing creation batch
    question: Has my batch of new listings finished processing?
  - id: GetListingCreateBatchItems
    intent: See results of a listing creation batch
    question: Which items in my listing batch succeeded or failed?
  - id: DeleteListings
    intent: Delete a batch of listings
    question: How do I remove many listings in one call?
  - id: GetListingDeleteBatch
    intent: Check a listing deletion batch
    question: Has my batch of deleted listings finished?
  - id: GetListingDeleteBatchItems
    intent: Get a batch of listing deletions
    question: Which items in a listing deletion batch succeeded?
  - id: UpdateListings
    intent: Update a batch of listings
    question: How do I update many listings in one call?
  - id: GetListingUpdateBatch
    intent: Check a listing update batch
    question: Has my batch of updated listings finished?
  phrasing_ops: 9
  slug: stockx-batch-api
- baseURL: https://api.stockx.com/v2
  baseurl_source: declared
  description: The StockX Catalog API provides a means for partners to search for catalog data, and request products to be added. Partners can search our Catalog to get StockX product and variant IDs for various pur
  name: StockX Catalog API
  phrasing_intents:
  - id: Ingestion
    intent: Create a catalog ingestion job
    question: How do I push my product catalog into StockX?
  - id: IngestionItems
    intent: Check a catalog ingestion job
    question: Has my catalog ingestion job finished?
  - id: GetProduct
    intent: Get a product's details
    question: What are the details of a product in the catalog?
  - id: GetVariant
    intent: Get a product variant's details
    question: What are the details of a specific variant of a product?
  - id: GetVariants
    intent: List a product's variants
    question: What variants exist for a product?
  - id: GetVariantMarketData
    intent: Get market data for a variant
    question: What is the highest bid and lowest ask for a variant?
  - id: GetProductMarketData
    intent: Get market data for all variants of a product
    question: What is the best sell price across all variants of a product?
  - id: GetVariantsByGtin
    intent: Find a variant by GTIN
    question: Can I find a product variant by its GTIN?
  phrasing_ops: 9
  slug: stockx-catalog-api
- baseURL: https://api.stockx.com/v2
  baseurl_source: declared
  description: Listings APIs enable a seller to programmatically sell on StockX. The APIs enable a user to create, update and delete listings on the marketplace, as well as view and fetch live market data for any li
  name: StockX Listings API
  phrasing_intents:
  - id: Create
    intent: List a product for sale
    question: How do I list a sneaker for sale?
  - id: GetAllListings
    intent: List my seller listings
    question: Which of my listings are still active?
  - id: ActivateListing
    intent: Activate a listing
    question: How do I turn an inactive listing back on?
  - id: DeactivateListing
    intent: Deactivate a listing
    question: How do I take a listing off the marketplace?
  - id: Update
    intent: Change a listing's price or expiry
    question: Can I lower the price on an existing listing?
  - id: DeleteListing
    intent: Delete a listing
    question: How do I permanently remove a listing?
  - id: FindById
    intent: Get one listing
    question: What is the current ask on a specific listing?
  - id: FindOperationById
    intent: Get one listing operation
    question: What did a specific action on a listing do?
  phrasing_ops: 9
  slug: stockx-listings-api
- baseURL: https://api.stockx.com/v2
  baseurl_source: declared
  description: Order APIs enable a user to view all their active orders / sales as well as details for a single order.
  name: StockX Order API
  phrasing_intents:
  - id: GetOrders
    intent: List active selling orders
    question: Which of my active selling orders are still waiting on a shipment?
  - id: GetHistoricalOrders
    intent: List past selling orders
    question: What selling orders have I completed or canceled in the past?
  - id: GetOrder
    intent: Get a selling order
    question: What are the shipping and payout details for one selling order?
  - id: GetOrderShipment
    intent: Download a shipping document
    question: Can I download the shipping document for an order?
  - id: GetOrderShipmentDocuments
    intent: List shipping documents for an order
    question: Which shipping documents exist for an order?
  phrasing_ops: 5
  slug: stockx-order-api
artifact_total: 18
collections:
- collection_type: open
  name: StockX Public Batch API
  slug: open-stockx-batch-api
- collection_type: open
  name: StockX Public Batch Catalog API
  slug: open-stockx-catalog-api
- collection_type: open
  name: StockX Public Batch Listings API
  slug: open-stockx-listings-api
- collection_type: open
  name: StockX Public Batch Order API
  slug: open-stockx-order-api
common:
- group: other
  href: https://artifacts.apis.io/stockx/capabilities/stockx-capability-edges.yml
  title: StockX Business Capability Map
  type: CapabilityMap
  url: capabilities/stockx-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stockx/overlays/stockx-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stockx-public-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.stockx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stockx.com/portal/api-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.stockx.com/portal/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.stockx.com/portal/api-introduction
- group: auth
  href: https://artifacts.apis.io/stockx/authentication/stockx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stockx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stockx/scopes/stockx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stockx-scopes.yml
- group: design
  href: https://artifacts.apis.io/stockx/conventions/stockx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stockx-conventions.yml
- group: design
  href: https://artifacts.apis.io/stockx/errors/stockx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stockx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stockx/lifecycle/stockx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stockx-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/stockx/changelog/stockx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stockx-changelog.yml
- group: design
  href: https://artifacts.apis.io/stockx/conformance/stockx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stockx-conformance.yml
- group: design
  href: https://artifacts.apis.io/stockx/data-model/stockx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stockx-data-model.yml
- group: agent
  href: https://artifacts.apis.io/stockx/mcp/stockx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stockx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stockx/agentic-access/stockx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stockx-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/stockx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/stockx/llms/stockx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockx-llms.txt
- group: build
  href: https://artifacts.apis.io/stockx/packages/stockx-packages.yml
  title: ''
  type: Packages
  url: packages/stockx-packages.yml
- group: agent
  href: https://artifacts.apis.io/stockx/well-known/stockx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stockx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stockx/security/stockx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockx-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/stockx/rate-limits/stockx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stockx-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stockx
- group: company
  title: ''
  type: Blog
  url: https://stockx.com/news
- group: operate
  title: ''
  type: Support
  url: https://stockx.com/help
- group: start
  title: ''
  type: SignUp
  url: https://developer.stockx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockx.com/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockx.com/about/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://stockx.com
created: '2026-07-17'
description: StockX is a global online marketplace for sneakers, streetwear, electronics, collectibles, and trading cards, operating on a live bid/ask model similar to a stock exchange. The StockX Public API (v2.0.0) lets approved developers in the StockX Developer Program search the product catalog, read live market data (bids/asks), create and manage seller listings individually or in bulk via asynchronous batch operations, and track sales orders and their shipping documents. Requests authenticate with an x-api-key header plus an OAuth 2.0 bearer token issued by StockX's Auth0 tenant. StockX was surfaced as a portfolio company of Battery Ventures and GV.
image: https://developer.stockx.com/icon.png
layout: provider
modified: '2026-07-21'
name: StockX
nav: Providers
network: true
overview: 'StockX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Batch API, Catalog API, Listings API, and 1 more. Tagged areas include Company, Marketplace, E-Commerce, Sneakers, and Streetwear.


  The StockX catalog on APIs.io includes 1 Spectral governance ruleset.


  StockX''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 22 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 2
  name: StockX Rate Limits
  slug: stockx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: StockX API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: stockx-rules
scopes:
- name: StockX Scopes
  scope_count: 2
  slug: stockx-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.69
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stockx/stockx-2026-08-17T082124.png
security:
- kind: authentication
  name: StockX Authentication
  slug: stockx-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: StockX Domain Security
  slug: stockx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Bulk-list inventory on StockX with batch operations
  slug: stockx-batch-list-inventory
  url: https://artifacts.apis.io/stockx/skills/stockx-batch-list-inventory.md
- name: Create and manage a StockX seller listing
  slug: stockx-create-and-manage-listing
  url: https://artifacts.apis.io/stockx/skills/stockx-create-and-manage-listing.md
- name: Search the StockX catalog and read market data
  slug: stockx-search-and-price
  url: https://artifacts.apis.io/stockx/skills/stockx-search-and-price.md
- name: Track StockX sales orders and shipping documents
  slug: stockx-track-orders
  url: https://artifacts.apis.io/stockx/skills/stockx-track-orders.md
slug: stockx
tags:
- Company
- Marketplace
- E-Commerce
- Sneakers
- Streetwear
- Resale
- Collectibles
- Catalog
- Selling
- Order
- Fashion
website: https://stockx.com
---
