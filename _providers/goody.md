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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Goody Agentic Access
  operation_count: 28
  slug: goody-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Brands API from Goody — 1 operation(s) for brands.
  name: Goody Brands API
  phrasing_intents:
  - id: getV1Brands
    intent: List active brands
    question: Which brands are active in a given country?
  phrasing_ops: 1
  slug: goody-brands-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Cards API from Goody — 1 operation(s) for cards.
  name: Goody Cards API
  phrasing_intents:
  - id: getV1Cards
    intent: List cards
    question: What cards are available to me?
  phrasing_ops: 1
  slug: goody-cards-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Collections API from Goody — 2 operation(s) for collections.
  name: Goody Collections API
  phrasing_intents:
  - id: getV1Collections
    intent: List collections
    question: Which collections exist in my workspace?
  - id: getV1CollectionsById
    intent: Get a collection
    question: How do I look up one collection by ID?
  phrasing_ops: 2
  slug: goody-collections-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Commerce User Payment Methods API from Goody — 1 operation(s) for commerce user payment methods.
  name: Goody Commerce User Payment Methods API
  phrasing_intents:
  - id: postV1CommerceUserPaymentMethods
    intent: Add a card to a user
    question: How do I let a customer save a card for future payments?
  phrasing_ops: 1
  slug: goody-commerce-user-payment-methods-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Me API from Goody — 1 operation(s) for me.
  name: Goody Me API
  phrasing_intents:
  - id: getV1Me
    intent: Get the signed-in user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: goody-me-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Order Activities API from Goody — 1 operation(s) for order activities.
  name: Goody Order Activities API
  phrasing_intents:
  - id: getV1OrderActivities
    intent: List order activities
    question: What happened to my orders over a date range?
  phrasing_ops: 1
  slug: goody-order-activities-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Order Batches API from Goody — 5 operation(s) for order batches.
  name: Goody Order Batches API
  phrasing_intents:
  - id: postV1OrderBatches
    intent: Create an order batch
    question: How do I send a batch of gifts to recipients?
  - id: getV1OrderBatches
    intent: List order batches
    question: Which order batches have I created?
  - id: getV1OrderBatchesByIdOrders
    intent: List orders in an order batch
    question: What orders are in a particular order batch?
  - id: postV1OrderBatchesPrice
    intent: Price an order batch
    question: How much would a batch of gifts cost before I send it?
  - id: getV1OrderBatchesByIdRecipients
    intent: List recipients of an order batch
    question: Who are the recipients on an order batch?
  - id: getV1OrderBatchesById
    intent: Retrieve an order batch
    question: What are the details of one order batch?
  phrasing_ops: 6
  slug: goody-order-batches-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Orders API from Goody — 4 operation(s) for orders.
  name: Goody Orders API
  phrasing_intents:
  - id: postV1OrdersByIdCancel
    intent: Cancel an order
    question: How do I cancel a customer's order?
  - id: getV1Orders
    intent: List orders
    question: Which orders have been placed?
  - id: getV1OrdersById
    intent: Retrieve an order
    question: What are the details of one order?
  - id: postV1OrdersByIdUpdateExpiration
    intent: Extend an order's expiration
    question: Can I extend the expiration of an order?
  phrasing_ops: 4
  slug: goody-orders-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Payment Methods API from Goody — 1 operation(s) for payment methods.
  name: Goody Payment Methods API
  phrasing_intents:
  - id: getV1PaymentMethods
    intent: List saved payment methods
    question: Which cards and bank accounts have I saved for payments?
  phrasing_ops: 1
  slug: goody-payment-methods-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Products API from Goody — 2 operation(s) for products.
  name: Goody Products API
  phrasing_intents:
  - id: getV1Products
    intent: List active products
    question: What products are available to sell in my country?
  - id: getV1ProductsById
    intent: Get a product
    question: How do I look up one product's details?
  phrasing_ops: 2
  slug: goody-products-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Webhooks API from Goody — 2 operation(s) for webhooks.
  name: Goody Webhooks API
  phrasing_intents:
  - id: postV1Webhooks
    intent: Create a webhook endpoint
    question: How do I get notified when a customer pays by adding a webhook?
  - id: deleteV1WebhooksById
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 2
  slug: goody-webhooks-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Workspaces API from Goody — 1 operation(s) for workspaces.
  name: Goody Workspaces API
  phrasing_intents:
  - id: getV1Workspaces
    intent: List all workspaces
    question: Which workspaces exist in my account?
  phrasing_ops: 1
  slug: goody-workspaces-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Categories API from Goody — 1 operation(s) for categories.
  name: Goody Categories API
  phrasing_intents:
  - id: getV1Categories
    intent: List categories in the storefront
    question: What categories are available in the Goody storefront?
  phrasing_ops: 1
  slug: goody-categories-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Gift Templates API from Goody — 2 operation(s) for gift templates.
  name: Goody Gift Templates API
  phrasing_intents:
  - id: getV1GiftTemplates
    intent: List gift templates
    question: What gift templates are available to send?
  - id: getV1GiftTemplatesById
    intent: Retrieve a gift template
    question: How do I fetch one gift template by ID?
  phrasing_ops: 2
  slug: goody-gift-templates-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Gifts of Choice API from Goody — 1 operation(s) for gifts of choice.
  name: Goody Gifts of Choice API
  phrasing_intents:
  - id: getV1GiftsOfChoice
    intent: List Gifts of Choice
    question: Which Gifts of Choice are available?
  phrasing_ops: 1
  slug: goody-gifts-of-choice-api
- baseURL: https://api.ongoody.com
  baseurl_source: declared
  description: The Shipping Countries API from Goody — 1 operation(s) for shipping countries.
  name: Goody Shipping Countries API
  phrasing_intents:
  - id: getV1ShippingCountries
    intent: List countries Goody ships to
    question: Which countries does Goody ship to?
  phrasing_ops: 1
  slug: goody-shipping-countries-api
artifact_total: 53
asyncapis:
- description: ''
  name: Goody Webhooks
  slug: goody-webhooks
collections:
- collection_type: postman
  name: Goody Brands API
  slug: postman-goody-brands-api
- collection_type: postman
  name: Goody Brands Cards API
  slug: postman-goody-cards-api
- collection_type: postman
  name: Goody Brands Collections API
  slug: postman-goody-collections-api
- collection_type: postman
  name: Goody Brands Commerce User Payment Methods API
  slug: postman-goody-commerce-user-payment-methods-api
- collection_type: postman
  name: Goody Brands Me API
  slug: postman-goody-me-api
- collection_type: postman
  name: Goody Brands Order Activities API
  slug: postman-goody-order-activities-api
- collection_type: postman
  name: Goody Brands Order Batches API
  slug: postman-goody-order-batches-api
- collection_type: postman
  name: Goody Brands Orders API
  slug: postman-goody-orders-api
- collection_type: postman
  name: Goody Brands Payment Methods API
  slug: postman-goody-payment-methods-api
- collection_type: postman
  name: Goody Brands Products API
  slug: postman-goody-products-api
- collection_type: postman
  name: Goody Brands Webhooks API
  slug: postman-goody-webhooks-api
- collection_type: postman
  name: Goody Brands Workspaces API
  slug: postman-goody-workspaces-api
- collection_type: open
  name: Goody Brands API
  slug: open-goody-brands-api
- collection_type: open
  name: Goody Brands Cards API
  slug: open-goody-cards-api
- collection_type: open
  name: Goody Brands Collections API
  slug: open-goody-collections-api
- collection_type: open
  name: Goody Brands Commerce User Payment Methods API
  slug: open-goody-commerce-user-payment-methods-api
- collection_type: open
  name: Goody Brands Me API
  slug: open-goody-me-api
- collection_type: open
  name: Goody Brands Order Activities API
  slug: open-goody-order-activities-api
- collection_type: open
  name: Goody Brands Order Batches API
  slug: open-goody-order-batches-api
- collection_type: open
  name: Goody Brands Orders API
  slug: open-goody-orders-api
- collection_type: open
  name: Goody Brands Payment Methods API
  slug: open-goody-payment-methods-api
- collection_type: open
  name: Goody Brands Products API
  slug: open-goody-products-api
- collection_type: open
  name: Goody Brands Webhooks API
  slug: open-goody-webhooks-api
- collection_type: open
  name: Goody Brands Workspaces API
  slug: open-goody-workspaces-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ongoody.com/business/pricing
- group: commercial
  href: https://artifacts.apis.io/goody/plans/goody-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goody-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/goody/capabilities/goody-capability-edges.yml
  title: Goody Business Capability Map
  type: CapabilityMap
  url: capabilities/goody-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/goody/overlays/goody-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goody-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/goody/overview
- group: commercial
  href: https://artifacts.apis.io/goody/terms/goody-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goody-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goody/privacy/goody-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goody-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goody/compliance/goody-compliance.yml
  title: ''
  type: Attestations
  url: compliance/goody-compliance.yml
- group: other
  href: https://artifacts.apis.io/goody/eligibility/goody-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goody-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goody/ai-preferences/goody-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goody-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ongoody/goody-skills
- group: company
  title: ''
  type: Website
  url: https://www.ongoody.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ongoody.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ongoody.com/introduction/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ongoody.com/api-reference/order-batches/create-an-order-batch
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ongoody.com/commerce-api/authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ongoody
- group: company
  title: ''
  type: Blog
  url: https://www.ongoody.com/blog
- group: operate
  title: ''
  type: Support
  url: https://goody.kustomer.help/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ongoody.com/business/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ongoody.com/business/gift-api
- group: start
  title: ''
  type: Login
  url: https://www.ongoody.com/business/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.ongoody.com/static/terms/PlusTermsAndConditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ongoody.com/privacy
- group: operate
  href: https://artifacts.apis.io/goody/changelog/goody-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goody-changelog.yml
- group: design
  href: https://artifacts.apis.io/goody/lifecycle/goody-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goody-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/goody/authentication/goody-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goody-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goody/scopes/goody-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/goody-scopes.yml
- group: agent
  href: https://artifacts.apis.io/goody/mcp/goody-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goody-mcp.yml
- group: design
  href: https://artifacts.apis.io/goody/asyncapi/goody-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goody-webhooks.yml
- group: design
  href: https://artifacts.apis.io/goody/conventions/goody-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goody-conventions.yml
- group: design
  href: https://artifacts.apis.io/goody/conventions/goody-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goody-conventions.yml
- group: design
  href: https://artifacts.apis.io/goody/errors/goody-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goody-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goody/conformance/goody-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goody-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ongoody.com/
- group: auth
  href: https://artifacts.apis.io/goody/security/goody-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/goody-trust-center.yml
- group: design
  href: https://artifacts.apis.io/goody/data-model/goody-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goody-data-model.yml
- group: start
  href: https://artifacts.apis.io/goody/sandbox/goody-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goody-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/goody/well-known/goody-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goody-well-known.yml
- group: agent
  href: https://artifacts.apis.io/goody/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/goody/agentic-access/goody-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goody-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goody/security/goody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goody-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/goody/llms/goody-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goody-llms.txt
created: '2026-07-17'
description: Goody (ongoody.com) is a business and personal gifting platform that lets senders deliver physical products and gift cards without needing a recipient's address — the recipient accepts via a shareable gift link and can swap the gift. For developers, Goody exposes a REST Commerce/Automation API (base https://api.ongoody.com, with a separate sandbox at api.sandbox.ongoody.com) to browse a curated product catalog, price and send gift order-batches to one or many recipients, manage contacts and autogift rules, and track order lifecycle. Bearer API-key auth for the REST API, plus an official hosted MCP server (OAuth2 + PKCE) exposing 28 tools so agents can discover, draft, price, and send gifts in natural language. Webhooks (via Svix) cover the full order lifecycle. SOC 2 certified. Backed by Index Ventures.
finops:
- has_sources: true
  method: derived
  name: Goody Finops
  primary_unit: user
  service_category: ''
  slug: goody-finops
  template: false
image: https://www.ongoody.com/assets/frontend/assets/goody-logo-jy0bt7ba.digested.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.ongoody.com over HTTP; 28 tools listed.
  name: Goody MCP Server
  slug: goody
modified: '2026-07-19'
name: Goody
nav: Providers
network: true
overview: 'Goody publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Brands API, Cards API, Collections API, and 13 more. Tagged areas include Company, Retail, Gifting, Gift Cards, and E-Commerce.


  The Goody catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Goody''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 36 more developer resources.'
plans:
- name: Goody Plans Pricing
  plan_count: 3
  slug: goody-plans-pricing
- name: Goody Price Estimates
  plan_count: 0
  slug: goody-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Goody API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 6
  slug: goody-rules
scopes:
- name: Goody Scopes
  scope_count: 4
  slug: goody-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.27
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goody/goody-2026-07-25T220106.png
security:
- kind: authentication
  name: Goody Authentication
  slug: goody-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Goody Domain Security
  slug: goody-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Goody Trust Center
  slug: goody-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Send a Goody gift batch
  slug: goody-send-gift-batch
  url: https://artifacts.apis.io/goody/skills/goody-send-gift-batch.md
- name: Track and manage Goody orders
  slug: goody-track-orders
  url: https://artifacts.apis.io/goody/skills/goody-track-orders.md
slug: goody
tags:
- Company
- Retail
- Gifting
- Gift Cards
- E-Commerce
- Commerce
- Payments
- MCP
- Webhook
- Rewards
website: https://www.ongoody.com/
---
