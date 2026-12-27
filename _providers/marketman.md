---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: MarketMan Agentic Access
  operation_count: 24
  slug: marketman-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Authorised buyer accounts and connected POS systems.
  name: MarketMan Accounts API
  phrasing_intents:
  - id: getAuthorisedAccounts
    intent: List buyer accounts I can operate on
    question: Which buyer accounts can my API credentials access?
  phrasing_ops: 1
  slug: marketman-accounts-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Token acquisition and token status.
  name: MarketMan Authentication API
  phrasing_intents:
  - id: getToken
    intent: Exchange an API key for an access token
    question: How do I get an access token to call the MarketMan API?
  - id: getTokenDetails
    intent: Get details about the current access token
    question: What account and permissions does my current access token cover?
  phrasing_ops: 2
  slug: marketman-authentication-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Vendor delivery notes and document submission.
  name: MarketMan Deliveries API
  phrasing_intents:
  - id: getDeliveryNotesByDate
    intent: Get delivery notes for a date range
    question: Can I pull delivery notes issued between two dates?
  - id: validateDoc
    intent: Validate a delivery or invoice document
    question: Can I check a delivery note is valid before submitting it?
  - id: setDocs
    intent: Submit delivery or invoice documents
    question: How do I submit delivery notes or invoices to MarketMan?
  phrasing_ops: 3
  slug: marketman-deliveries-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Invoices and accounting documents.
  name: MarketMan Docs API
  phrasing_intents:
  - id: getDocsByDocDate
    intent: Get invoices by document date range
    question: How do I pull invoices issued between two dates?
  - id: setDocsExported
    intent: Mark documents as exported
    question: How do I mark invoices as exported so they aren't pulled again?
  phrasing_ops: 2
  slug: marketman-docs-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Inventory items, counts, transfers, waste, and UOM types.
  name: MarketMan Inventory API
  phrasing_intents:
  - id: getItems
    intent: Get a buyer's product catalog
    question: Which products does a buyer have in their catalog?
  - id: getInventoryItems
    intent: Get a buyer's on-hand inventory items
    question: What inventory items does a buyer currently have in stock?
  - id: setInventoryCount
    intent: Submit an inventory count
    question: How do I report a physical inventory count for a buyer?
  - id: getUOMTypes
    intent: List units of measure for inventory
    question: What units of measure can inventory items be counted in?
  phrasing_ops: 4
  slug: marketman-inventory-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Vendors connected to a buyer account.
  name: MarketMan Items API
  phrasing_intents:
  - id: getVendors
    intent: List vendors connected to a buyer
    question: Which vendors are connected to a buyer account?
  phrasing_ops: 1
  slug: marketman-items-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Purchase orders and vendor catalog items.
  name: MarketMan Orders API
  phrasing_intents:
  - id: getOrdersByDeliveryDate
    intent: Get purchase orders by delivery date
    question: Which purchase orders are scheduled to be delivered between two dates?
  - id: getOrdersBySentDate
    intent: Get purchase orders by sent date
    question: Which purchase orders did my buyers send out in a given date range?
  - id: getCatalogItems
    intent: Get a vendor catalog
    question: What products does a vendor offer to my buyer account?
  - id: createOrder
    intent: Create a purchase order
    question: How do I place a purchase order for a vendor's catalog items?
  phrasing_ops: 4
  slug: marketman-orders-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Menu items, availability, and menu profitability.
  name: MarketMan Recipes API
  phrasing_intents:
  - id: getMenuItems
    intent: List a buyer's recipes
    question: What recipes are on a buyer's menu?
  - id: getMenuItemsAvailability
    intent: Check recipe availability
    question: Are the recipes on a buyer's menu available?
  - id: getMenuProfitability
    intent: Get a buyer's recipe profitability
    question: How profitable are the recipes on a buyer's menu?
  phrasing_ops: 3
  slug: marketman-recipes-api
- baseURL: https://api.marketman.com/v3
  baseurl_source: declared
  description: Webhook subscriptions for order and account events.
  name: MarketMan Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe a URL to buyer events
    question: How do I get notified at a URL when an order is created for a buyer?
  - id: getWebhooks
    intent: List a buyer's webhook subscriptions
    question: Which webhooks are currently subscribed for a buyer?
  - id: getWebhookEventByOrder
    intent: Get webhook events for an order
    question: What webhook events have been sent for a particular order?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 4
  slug: marketman-webhooks-api
artifact_total: 46
collections:
- collection_type: open
  name: MarketMan API V3 Accounts API
  slug: open-marketman-accounts-api
- collection_type: open
  name: MarketMan API V3 Accounts Authentication API
  slug: open-marketman-authentication-api
- collection_type: open
  name: MarketMan API V3 Accounts Deliveries API
  slug: open-marketman-deliveries-api
- collection_type: open
  name: MarketMan API V3 Accounts Docs API
  slug: open-marketman-docs-api
- collection_type: open
  name: MarketMan API V3 Accounts Inventory API
  slug: open-marketman-inventory-api
- collection_type: open
  name: MarketMan API V3 Accounts Items API
  slug: open-marketman-items-api
- collection_type: open
  name: MarketMan API V3 Accounts Orders API
  slug: open-marketman-orders-api
- collection_type: open
  name: MarketMan API V3 Accounts Recipes API
  slug: open-marketman-recipes-api
- collection_type: open
  name: MarketMan API V3 Accounts Webhooks API
  slug: open-marketman-webhooks-api
- collection_type: open
  name: MarketMan API V3
  slug: open-marketman
common:
- group: design
  href: https://artifacts.apis.io/marketman/rules/marketman-rules.yml
  title: ''
  type: Spectral
  url: rules/marketman-rules.yml
- group: design
  href: https://artifacts.apis.io/marketman/json-ld/marketman-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketman-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketman/vocabulary/marketman-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketman-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketman/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketman/data-model/marketman-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketman-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketman/conformance/marketman-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketman-conformance.yml
- group: other
  href: https://artifacts.apis.io/marketman/overlays/marketman-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketman-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/marketman/llms/marketman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketman-llms.txt
- group: other
  href: https://artifacts.apis.io/marketman/hosts/marketman-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketman-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketman/integrations/marketman-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/marketman-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketman/vendors/marketman-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketman-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketman.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketman.com/pricing-for-restaurant-inventory-management-system
- group: other
  href: https://artifacts.apis.io/marketman/capabilities/marketman-capability-edges.yml
  title: MarketMan Business Capability Map
  type: CapabilityMap
  url: capabilities/marketman-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marketman/agentic-access/marketman-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketman-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marketman/security/marketman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketman-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marketman/authentication/marketman-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketman-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marketman
- group: company
  title: ''
  type: Website
  url: https://www.marketman.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.marketman.com/
- group: commercial
  href: https://artifacts.apis.io/marketman/plans/marketman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marketman/rate-limits/marketman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketman/finops/marketman-finops.yml
  title: ''
  type: FinOps
  url: finops/marketman-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.marketman.com/blog
created: '2026-06-21'
description: MarketMan provides cloud‑based restaurant inventory, purchasing, and back‑of‑house management software. It helps food‑service operators control food costs, reduce waste, manage supplier catalogs, automate purchase orders, track deliveries and invoices, and perform recipe costing and menu profitability analysis. The platform includes a JSON REST API (V3) with separate buyer and vendor surfaces, token‑based authentication, and webhook notifications for order and account events.
finops:
- has_sources: true
  method: generated
  name: MarketMan Finops
  primary_unit: ''
  service_category: Management and Governance
  slug: marketman-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketman.png
json_schemas:
- name: AuthorisedAccountsResponse
  property_count: 2
  slug: marketman-authorised-accounts-response
- name: BuyerRequest
  property_count: 1
  slug: marketman-buyer-request
- name: CatalogItemsRequest
  property_count: 2
  slug: marketman-catalog-items-request
- name: CreateOrderRequest
  property_count: 8
  slug: marketman-create-order-request
- name: CreateWebhookRequest
  property_count: 3
  slug: marketman-create-webhook-request
- name: DateRangeRequest
  property_count: 3
  slug: marketman-date-range-request
- name: DeleteWebhookRequest
  property_count: 2
  slug: marketman-delete-webhook-request
- name: GenericResponse
  property_count: 2
  slug: marketman-generic-response
- name: GetItemsRequest
  property_count: 4
  slug: marketman-get-items-request
- name: GetMenuItemsRequest
  property_count: 3
  slug: marketman-get-menu-items-request
- name: GetTokenRequest
  property_count: 2
  slug: marketman-get-token-request
- name: GetTokenResponse
  property_count: 3
  slug: marketman-get-token-response
- name: InventoryItemsResponse
  property_count: 2
  slug: marketman-inventory-items-response
- name: VendorsResponse
  property_count: 2
  slug: marketman-vendors-response
jsonld:
- class_count: 8
  name: Marketman Context
  property_count: 11
  slug: marketman-context
layout: provider
modified: '2026-06-21'
name: MarketMan
nav: Providers
network: true
overview: 'MarketMan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Authentication API, Deliveries API, and 6 more. Tagged areas include Restaurant, Inventory, Purchasing, Supply Chain, and Food Service.


  The MarketMan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketMan''s developer surface includes pricing, authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: MarketMan Plans Pricing
  plan_count: 3
  slug: marketman-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: MarketMan Rate Limits
  slug: marketman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: MarketMan API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: marketman-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.34
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 26.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marketman/marketman-2026-07-25T230236.png
security:
- kind: authentication
  name: MarketMan Authentication
  slug: marketman-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MarketMan Domain Security
  slug: marketman-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: marketman-create-order
  slug: marketman-create-order
  url: https://artifacts.apis.io/marketman/skills/marketman-create-order.md
- name: marketman-deliveries-process
  slug: marketman-deliveries-process
  url: https://artifacts.apis.io/marketman/skills/marketman-deliveries-process.md
- name: marketman-get-menu-report
  slug: marketman-get-menu-report
  url: https://artifacts.apis.io/marketman/skills/marketman-get-menu-report.md
- name: marketman-inventory-update-count
  slug: marketman-inventory-update-count
  url: https://artifacts.apis.io/marketman/skills/marketman-inventory-update-count.md
- name: marketman-webhook-management
  slug: marketman-webhook-management
  url: https://artifacts.apis.io/marketman/skills/marketman-webhook-management.md
slug: marketman
tags:
- Restaurant
- Inventory
- Purchasing
- Supply Chain
- Food Service
website: https://www.marketman.com
---
