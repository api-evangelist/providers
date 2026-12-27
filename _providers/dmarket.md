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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: DMarket Agentic Access
  operation_count: 43
  slug: dmarket-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: User profile and balance.
  name: DMarket Account API
  slug: dmarket-account-api
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: Aggregated market price data.
  name: DMarket Aggregator API
  slug: dmarket-aggregator-api
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: Browse marketplace offers and buy orders (targets), and purchase items.
  name: DMarket Buy items API
  slug: dmarket-buy-items-api
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: User inventory, deposits and withdrawals.
  name: DMarket Inventory/items API
  slug: dmarket-inventory-items-api
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: Create, edit, delete and list your sell offers.
  name: DMarket Sell Items API
  slug: dmarket-sell-items-api
- baseURL: https://api.dmarket.com
  baseurl_source: declared
  description: History of your completed sales.
  name: DMarket Sold user items API
  slug: dmarket-sold-user-items-api
artifact_total: 45
collections:
- collection_type: open
  name: DMarket trading Account API
  slug: open-dmarket-account-api
- collection_type: open
  name: DMarket trading Account Aggregator API
  slug: open-dmarket-aggregator-api
- collection_type: open
  name: DMarket trading Account Buy items API
  slug: open-dmarket-buy-items-api
- collection_type: open
  name: DMarket trading Account Inventory/items API
  slug: open-dmarket-inventory-items-api
- collection_type: open
  name: DMarket trading Account Sell Items API
  slug: open-dmarket-sell-items-api
- collection_type: open
  name: DMarket trading Account Sold user items API
  slug: open-dmarket-sold-user-items-api
common:
- group: agent
  href: https://artifacts.apis.io/dmarket/agentic-access/dmarket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dmarket-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dmarket/rules/dmarket-rules.yml
  title: ''
  type: Spectral
  url: rules/dmarket-rules.yml
- group: design
  href: https://artifacts.apis.io/dmarket/json-ld/dmarket-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dmarket-context.jsonld
- group: design
  href: https://artifacts.apis.io/dmarket/vocabulary/dmarket-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dmarket-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dmarket/well-known/dmarket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dmarket-well-known.yml
- group: other
  href: https://artifacts.apis.io/dmarket/hosts/dmarket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dmarket-hosts.yml
- group: other
  href: https://artifacts.apis.io/dmarket/vendors/dmarket-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dmarket-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dmarket.com
- group: company
  title: ''
  type: BlogRSS
  url: https://dmarket.com/blog/index.xml
- group: other
  href: https://artifacts.apis.io/dmarket/overlays/dmarket-trading-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dmarket-trading-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dmarket/security/dmarket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dmarket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dmarket/authentication/dmarket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dmarket-authentication.yml
- group: build
  href: https://artifacts.apis.io/dmarket/packages/dmarket-packages.yml
  title: ''
  type: Packages
  url: packages/dmarket-packages.yml
- group: build
  href: https://artifacts.apis.io/dmarket/packages/dmarket-packages.yml
  title: ''
  type: SDKs
  url: packages/dmarket-packages.yml
- group: agent
  href: https://artifacts.apis.io/dmarket/mcp/dmarket-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dmarket-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dmarket/llms/dmarket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dmarket-llms.txt
- group: agent
  href: https://artifacts.apis.io/dmarket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://dmarket.com/ingame-items/item-list/csgo-skins
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dmarket.com/trading-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dmarket.com/v1/swagger.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dmarket.com/v1/swagger.html
- group: start
  title: ''
  type: GettingStarted
  url: https://dmarket.com/faq#tradingAPI
- group: operate
  title: ''
  type: Support
  url: https://dmarket.com/faq
- group: company
  title: ''
  type: Blog
  url: https://dmarket.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dmarket
- group: commercial
  title: ''
  type: Pricing
  url: https://dmarket.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dmarket.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dmarket.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dmarket.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/dmarket/terms/dmarket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dmarket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dmarket/privacy/dmarket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dmarket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dmarket/eligibility/dmarket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dmarket-eligibility.yml
coverage:
  checked: '2026-12-12'
  detail: Docs are served as a JavaScript-rendered Swagger UI with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 200
    url: https://docs.dmarket.com/v1/swagger.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'DMarket is a marketplace for trading in-game items and skins across titles like CS2 (CS:GO), Dota 2, Team Fortress 2, and Rust. It offers a public JSON-based Trading API that lets developers programmatically manage their DMarket inventory: read account balance, sync and deposit items from linked game inventories, create and manage sell offers, place standing buy orders (targets), buy and withdraw assets, read aggregated market prices, and pull sales history. Requests authenticate with a public API key plus a per-request Ed25519 signature. DMarket was surfaced as a portfolio company of Pantera Capital. Sector: crypto / gaming.'
image: https://dmarket.com/apple-touch-icon.png
json_schemas:
- name: entity.ListFeeResponse
  property_count: 2
  slug: dmarket-entity-list-fee-response
- name: entity.OfferBuyResponse
  property_count: 6
  slug: dmarket-entity-offer-buy-response
- name: entity.WithdrawAssetsRequest
  property_count: 2
  slug: dmarket-entity-withdraw-assets-request
- name: entity.WithdrawResponse
  property_count: 1
  slug: dmarket-entity-withdraw-response
- name: marketplaceCreateTargetsRequest
  property_count: 2
  slug: dmarket-marketplace-create-targets-request
- name: marketplaceDepositAssetsRequest
  property_count: 1
  slug: dmarket-marketplace-deposit-assets-request
- name: marketplaceGetDepositStatusResponse
  property_count: 6
  slug: dmarket-marketplace-get-deposit-status-response
- name: marketplaceGetUserClosedOffersResponse
  property_count: 3
  slug: dmarket-marketplace-get-user-closed-offers-response
- name: marketplaceGetUserClosedTargetsResponse
  property_count: 3
  slug: dmarket-marketplace-get-user-closed-targets-response
- name: marketplaceGetUserInventoryResponse
  property_count: 3
  slug: dmarket-marketplace-get-user-inventory-response
- name: marketplaceGetUserOffersResponse
  property_count: 3
  slug: dmarket-marketplace-get-user-offers-response
- name: marketplaceGetUserTargetsResponse
  property_count: 3
  slug: dmarket-marketplace-get-user-targets-response
- name: marketplaceListAggregatedPricesResponse
  property_count: 2
  slug: dmarket-marketplace-list-aggregated-prices-response
- name: marketplaceUserInventorySyncRequest
  property_count: 2
  slug: dmarket-marketplace-user-inventory-sync-request
- name: marketplaceUserInventorySyncResponse
  property_count: 0
  slug: dmarket-marketplace-user-inventory-sync-response
- name: marketplacev2BatchCreateOffersResponse
  property_count: 2
  slug: dmarket-marketplacev2-batch-create-offers-response
- name: marketplacev2BatchDeleteOffersResponse
  property_count: 2
  slug: dmarket-marketplacev2-batch-delete-offers-response
- name: marketplacev2BatchUpdateOffersResponse
  property_count: 2
  slug: dmarket-marketplacev2-batch-update-offers-response
- name: marketplacev2GetMarketplaceOffersResponse
  property_count: 3
  slug: dmarket-marketplacev2-get-marketplace-offers-response
- name: marketplacev2GetUserInventoryResponse
  property_count: 3
  slug: dmarket-marketplacev2-get-user-inventory-response
- name: marketplacev2GetUserOffersResponse
  property_count: 3
  slug: dmarket-marketplacev2-get-user-offers-response
- name: marketplacev2GetUserTargetsResponse
  property_count: 3
  slug: dmarket-marketplacev2-get-user-targets-response
- name: representation.UserAccountResponse
  property_count: 22
  slug: dmarket-representation-user-account-response
- name: representation.UserBalance
  property_count: 4
  slug: dmarket-representation-user-balance
- name: tradeGetLastSalesResponse
  property_count: 1
  slug: dmarket-trade-get-last-sales-response
jsonld:
- class_count: 118
  name: Dmarket Context
  property_count: 228
  slug: dmarket-context
layout: provider
modified: '2026-10-06'
name: DMarket
nav: Providers
network: true
overview: 'DMarket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Aggregator API, Buy items API, and 3 more. Tagged areas include Company, Cryptocurrency, Gaming, Marketplace, and Trading.


  The DMarket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DMarket''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: DMarket API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 7
  slug: dmarket-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dmarket/dmarket-2026-07-25T212204.png
security:
- kind: authentication
  name: DMarket Authentication
  slug: dmarket-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: DMarket Domain Security
  slug: dmarket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: buy-an-item-on-the-dmarket-marketplace
  slug: dmarket-buy-item
  url: https://artifacts.apis.io/dmarket/skills/dmarket-buy-item.md
- name: place-a-buy-order-target-on-dmarket
  slug: dmarket-place-buy-target
  url: https://artifacts.apis.io/dmarket/skills/dmarket-place-buy-target.md
- name: deposit-and-list-an-inventory-item-for-sale-on-dmarket
  slug: dmarket-sell-inventory
  url: https://artifacts.apis.io/dmarket/skills/dmarket-sell-inventory.md
slug: dmarket
tags:
- Company
- Cryptocurrency
- Gaming
- Marketplace
- Trading
- Skins
- In-Game Items
- Blockchain
website: https://dmarket.com
---
