---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ShipMonk Agentic Access
  operation_count: 19
  slug: shipmonk-agentic-access
  summary_line: 19 operations · 9 acting
api_count: 6
apis:
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: 'The ShipMonk event surface: four HTTP callback events (order shipment notification, order status change, return status change, receiving status change) declared in the OpenAPI 3.1 webhooks block. Deli'
  name: ShipMonk Webhooks
  slug: shipmonk-webhooks
- description: 'A live Model Context Protocol endpoint served from ShipMonk''s own developer-docs host. tools/list responds anonymously with five spec-driven tools: four OpenAPI introspection tools plus execute-reques'
  name: ShipMonk MCP Server
  slug: shipmonk-mcp
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: The Orders API from ShipMonk — 5 operation(s) for orders.
  name: ShipMonk Orders API
  phrasing_intents:
  - id: post-v1-integrations-order
    intent: Create or update an order from a store
    question: How do I push an order from my store into ShipMonk?
  - id: get-v1-integrations-orders
    intent: Look up one order by its key
    question: Can I fetch a single order by its external order key?
  - id: get-v1-integrations-orders-list
    intent: List orders across stores
    question: How do I pull all the orders from my stores?
  - id: post-v1-integrations-sandbox-complete-order
    intent: Ship an order in the sandbox
    question: How do I simulate a warehouse shipment of an order in my sandbox?
  - id: post-v1-integrations-submit-order
    intent: Submit an order for fulfillment
    question: How do I release an order into the fulfillment queue?
  phrasing_ops: 5
  slug: shipmonk-orders-api
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: The Products API from ShipMonk — 4 operation(s) for products.
  name: ShipMonk Products API
  phrasing_intents:
  - id: post-v1-integrations-product
    intent: Create a product for inventory sync
    question: How do I add a product to ShipMonk so it shows up in inventory sync?
  - id: post-v1-integrations-products-search
    intent: Search products for inventory sync
    question: Which products have changed inventory since a certain date, for inventory sync?
  - id: get-v1-integrations-products-search-paginate
    intent: Fetch inventory sync search results
    question: How do I fetch the next page of products from an inventory sync search?
  - id: get-v1-products
    intent: List products
    question: What products are in my account, sorted by last update?
  phrasing_ops: 4
  slug: shipmonk-products-api
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: The Receivings API from ShipMonk — 4 operation(s) for receivings.
  name: ShipMonk Receivings API
  phrasing_intents:
  - id: get-v1-integrations-receiving
    intent: Get a receiving by ASN or receiving key
    question: How do I look up a receiving when I only have its ASN?
  - id: post-v1-integrations-receiving
    intent: Create or update a receiving
    question: How do I push an incoming shipment into ShipMonk from my ERP?
  - id: get-v1-integrations-receipts-list
    intent: List inbound receipts
    question: Which inbound receipts have been processed at a particular warehouse?
  - id: get-v1-integrations-receivings-list
    intent: List incoming shipments (receivings)
    question: What incoming shipments are waiting to be received at a warehouse?
  - id: post-v1-integrations-sandbox-complete-receiving
    intent: Complete a receiving in sandbox
    question: How do I test receiving completion in the sandbox?
  phrasing_ops: 5
  slug: shipmonk-receivings-api
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: The Returns API from ShipMonk — 3 operation(s) for returns.
  name: ShipMonk Returns API
  phrasing_intents:
  - id: get-v1-integrations-returns
    intent: Look up a return by RMA (deprecated)
    question: How do I look up a return by its RMA number using the older returns endpoint?
  - id: post-v1-integrations-returns
    intent: Create or update a return
    question: How do I record a customer return with a reason and items?
  - id: get-v1-integrations-returns-list
    intent: List returns
    question: Which returns have arrived at a warehouse?
  - id: post-v1-integrations-sandbox-complete-return
    intent: Complete a return in sandbox
    question: How do I simulate a return being received and completed in sandbox?
  phrasing_ops: 4
  slug: shipmonk-returns-api
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: The Warehouses API from ShipMonk — 1 operation(s) for warehouses.
  name: ShipMonk Warehouses API
  phrasing_intents:
  - id: get-v1-integrations-warehouses
    intent: List enabled warehouses
    question: Which of my warehouses are enabled for my account?
  phrasing_ops: 1
  slug: shipmonk-warehouses-api
- baseURL: https://api.shipmonk.com
  baseurl_source: declared
  description: 'ShipMonk supports webhooks to help you stay updated in real time as key events happen in our system. Currently, we provide webhooks for the following areas: - Orders - Returns - Receivings ## Webhooks'
  name: ShipMonk Webhooks API
  slug: shipmonk-webhooks-api
artifact_total: 29
asyncapis:
- description: AsyncAPI 3.0 model of the ShipMonk webhook event surface, derived from the `webhooks` block of ShipMonk's own OpenAPI 3.1 document (https://apidocs.shipmonk.com/openapi/public_api.json) plus the publi
  name: ShipMonk Webhooks
  slug: shipmonk-webhooks-asyncapi
collections:
- collection_type: open
  name: ShipMonk Orders API
  slug: open-shipmonk-orders-api
- collection_type: open
  name: ShipMonk Products API
  slug: open-shipmonk-products-api
- collection_type: open
  name: ShipMonk Receivings API
  slug: open-shipmonk-receivings-api
- collection_type: open
  name: ShipMonk Returns API
  slug: open-shipmonk-returns-api
- collection_type: open
  name: ShipMonk Warehouses API
  slug: open-shipmonk-warehouses-api
common:
- group: commercial
  href: https://artifacts.apis.io/shipmonk/plans/shipmonk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipmonk-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shipmonk.com/feed
- group: other
  href: https://artifacts.apis.io/shipmonk/capabilities/shipmonk-capability-edges.yml
  title: ShipMonk Business Capability Map
  type: CapabilityMap
  url: capabilities/shipmonk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/shipmonk/overlays/shipmonk-orders-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipmonk-orders-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.shipmonk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.shipmonk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.shipmonk.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.shipmonk.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.shipmonk.com/reference/common
- group: docs
  title: ''
  type: OpenAPI
  url: https://apidocs.shipmonk.com/openapi/public_api.json
- group: operate
  title: ''
  type: Support
  url: https://support.shipmonk.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.shipmonk.com/resources/content-hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipmonk-rnd
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipmonk.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.shipmonk.com/get-a-quote
- group: start
  title: ''
  type: Login
  url: https://app.shipmonk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipmonk.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipmonk.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipmonk.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.shipmonk.com/changelog
- group: operate
  href: https://artifacts.apis.io/shipmonk/changelog/shipmonk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipmonk-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.shipmonk.com/resources/content-hub/soc-2-type-ii-compliance
- group: auth
  href: https://artifacts.apis.io/shipmonk/security/shipmonk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shipmonk-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://app.shipmonk.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/shipmonk/security/shipmonk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shipmonk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipmonk/well-known/shipmonk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipmonk-security.txt
- group: auth
  href: https://artifacts.apis.io/shipmonk/security/shipmonk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipmonk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shipmonk/well-known/shipmonk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipmonk-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipmonk/well-known/shipmonk-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/shipmonk-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/shipmonk/authentication/shipmonk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipmonk-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/conventions/shipmonk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipmonk-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/conventions/shipmonk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shipmonk-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/errors/shipmonk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipmonk-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/shipmonk/rate-limits/shipmonk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipmonk-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/lifecycle/shipmonk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipmonk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/conformance/shipmonk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipmonk-conformance.yml
- group: start
  href: https://artifacts.apis.io/shipmonk/sandbox/shipmonk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipmonk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shipmonk/data-model/shipmonk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipmonk-data-model.yml
- group: build
  href: https://artifacts.apis.io/shipmonk/packages/shipmonk-packages.yml
  title: ''
  type: Packages
  url: packages/shipmonk-packages.yml
- group: docs
  href: https://artifacts.apis.io/shipmonk/asyncapi/shipmonk-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/shipmonk-webhooks-asyncapi.yml
- group: design
  title: ''
  type: Webhooks
  url: https://apidocs.shipmonk.com/reference/webhooks
- group: agent
  href: https://artifacts.apis.io/shipmonk/mcp/shipmonk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipmonk-mcp.yml
- group: build
  href: https://artifacts.apis.io/shipmonk/mcp/shipmonk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/shipmonk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shipmonk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/shipmonk/agentic-access/shipmonk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipmonk-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/shipmonk/llms/shipmonk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipmonk-llms.txt
- group: commercial
  href: https://artifacts.apis.io/shipmonk/terms/shipmonk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shipmonk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shipmonk/privacy/shipmonk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shipmonk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shipmonk/eligibility/shipmonk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shipmonk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shipmonk/ai-preferences/shipmonk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shipmonk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shipmonk/data-license/shipmonk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shipmonk-data-license.yml
created: '2026-08-02'
description: ShipMonk is a Florida-headquartered third-party logistics (3PL) and ecommerce fulfillment provider operating a network of fulfillment centres across the United States, Canada, Mexico, the United Kingdom and Czechia. It runs an order management system for direct-to-consumer, retail/B2B and marketplace brands covering inbound receiving, inventory and lot control, pick-and-pack fulfillment, multi-carrier shipping and returns. Its public API is a single REST surface at api.shipmonk.com, described by a self-published OpenAPI 3.1 document covering orders, products and inventory, receivings, returns and warehouses, with four HTTP webhook events for shipment, order, return and receiving status changes and a contract-only sandbox environment with warehouse simulation endpoints.
finops:
- has_sources: true
  method: derived
  name: ShipMonk Finops
  primary_unit: ''
  service_category: ''
  slug: shipmonk-finops
  template: true
image: https://files.readme.io/742121760e9d1bfa2dd7dd9dc8fb20dba2f79207e8c192facb4681cdb2bb5c23-logo.svg
layout: provider
mcp_servers:
- description: ShipMonk serves a live MCP endpoint from its own developer-docs host. tools/list responds anonymously over streamable HTTP (SSE) with five spec-driven tools. These are ReadMe's documentation-MCP tools
  name: ShipMonk MCP Server
  slug: shipmonk-api
modified: '2026-10-06'
name: ShipMonk
nav: Providers
network: true
overview: 'ShipMonk publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Webhooks, Orders API, Products API, and 5 more. Tagged areas include Logistics, Fulfillment, 3PL, E-Commerce, and Warehousing.


  The ShipMonk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShipMonk''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 44 more developer resources.'
plans:
- name: ShipMonk Plans Pricing
  plan_count: 0
  slug: shipmonk-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: ShipMonk Rate Limits
  slug: shipmonk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ShipMonk API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: shipmonk-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 44.8
    discoverability: 76.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/shipmonk/shipmonk-2026-08-17T081833.png
security:
- kind: authentication
  name: ShipMonk Authentication
  slug: shipmonk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ShipMonk Domain Security
  slug: shipmonk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ShipMonk Vulnerability Disclosure
  slug: shipmonk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: ShipMonk Trust Center
  slug: shipmonk-trust-center
  summary_line: SOC 2 Type II
skill_count: 5
skills:
- name: Consume ShipMonk webhooks
  slug: shipmonk-consume-webhooks
  url: https://artifacts.apis.io/shipmonk/skills/shipmonk-consume-webhooks.md
- name: Create and fulfill a ShipMonk order
  slug: shipmonk-create-and-fulfill-order
  url: https://artifacts.apis.io/shipmonk/skills/shipmonk-create-and-fulfill-order.md
- name: Send inbound stock to ShipMonk (receiving)
  slug: shipmonk-inbound-receiving
  url: https://artifacts.apis.io/shipmonk/skills/shipmonk-inbound-receiving.md
- name: Process a ShipMonk return (RMA)
  slug: shipmonk-process-return
  url: https://artifacts.apis.io/shipmonk/skills/shipmonk-process-return.md
- name: Sync ShipMonk inventory and catalog
  slug: shipmonk-sync-inventory
  url: https://artifacts.apis.io/shipmonk/skills/shipmonk-sync-inventory.md
slug: shipmonk
tags:
- Logistics
- Fulfillment
- 3PL
- E-Commerce
- Warehousing
- Inventory
- Shipping
- Returns
- Supply Chain
- Direct to Consumer
- Order Management
website: https://www.shipmonk.com/
---
