---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Whop Agentic Access
  operation_count: 51
  slug: whop-agentic-access
  summary_line: 51 operations · 29 acting
api_count: 1
apis:
- description: Whop's GraphQL API at api.whop.com/public-graphql, positioned as the current primary interface for building apps - search/discovery, access passes, plans, memberships, users, and messaging - authentic
  name: Whop GraphQL API
  slug: whop-graphql-api
- baseURL: wss://realtime.whop.com
  baseurl_source: declared
  description: 'Bidirectional realtime WebSocket for Whop apps - custom app messages and chat/feed updates - connected and authenticated through the @whop/react and @whop/api SDKs. Whop does not publish a raw wss:// '
  name: Whop Realtime WebSocket API
  slug: whop-realtime-websocket-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Reusable checkout / payment flow configurations.
  name: Whop Checkout Configurations API
  phrasing_intents:
  - id: listCheckoutConfigurations
    intent: List checkout configurations
    question: Which checkout configurations exist for my account?
  - id: createCheckoutConfiguration
    intent: Create a checkout configuration
    question: How do I create a new checkout configuration for a plan?
  - id: retrieveCheckoutConfiguration
    intent: Get a checkout configuration
    question: What plan and redirect URL does a given checkout configuration use?
  - id: deleteCheckoutConfiguration
    intent: Delete a checkout configuration
    question: How do I delete a checkout configuration?
  phrasing_ops: 4
  slug: whop-checkout-configurations-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Seller companies (whops) and sub-merchant onboarding.
  name: Whop Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List sub-merchant companies
    question: Which companies are onboarded as sub-merchants under my platform account?
  - id: createCompany
    intent: Onboard a sub-merchant company
    question: How do I onboard a new company as a sub-merchant under my platform?
  - id: retrieveCompany
    intent: Get a company's details
    question: What details are stored for one of my sub-merchant companies?
  - id: updateCompany
    intent: Update a company's details
    question: Can I change the logo or route of an existing company?
  - id: createChildCompanyApiKey
    intent: Mint an API key for a company
    question: How do I get an API key for a sub-merchant company?
  phrasing_ops: 5
  slug: whop-companies-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: A user's access to a product; lifecycle and access management.
  name: Whop Memberships API
  phrasing_intents:
  - id: listMemberships
    intent: List memberships
    question: Which memberships are active for a given product?
  - id: retrieveMembership
    intent: Get a membership
    question: What are the details of one membership?
  - id: updateMembership
    intent: Update a membership
    question: Can I change the metadata on a membership?
  - id: addFreeDaysMembership
    intent: Give a member free days
    question: Can I extend a member's membership for a number of free days?
  - id: cancelMembership
    intent: Cancel a membership
    question: Can I cancel a membership immediately instead of at the end of the billing period?
  - id: uncancelMembership
    intent: Reverse a membership cancellation
    question: Can I undo a scheduled membership cancellation?
  - id: pauseMembership
    intent: Pause a membership
    question: Can I pause a membership temporarily?
  - id: resumeMembership
    intent: Resume a paused membership
    question: Can I resume a membership that was paused?
  phrasing_ops: 8
  slug: whop-memberships-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Charges, refunds, retries, and voids.
  name: Whop Payments API
  phrasing_intents:
  - id: listPayments
    intent: List a member's payments
    question: Which payments has a member made?
  - id: createPayment
    intent: Charge a saved payment method
    question: How do I charge a member's saved card off-session?
  - id: retrievePayment
    intent: Get a payment
    question: What's the status of a specific payment?
  - id: refundPayment
    intent: Refund a payment
    question: How do I refund a failed payment?
  - id: retryPayment
    intent: Retry a failed payment
    question: How do I retry a payment that failed?
  - id: voidPayment
    intent: Void a payment
    question: How do I void a payment before it settles?
  phrasing_ops: 6
  slug: whop-payments-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Pricing plans attached to products.
  name: Whop Plans API
  phrasing_intents:
  - id: listPlans
    intent: List product plans
    question: What plans are available for my products?
  - id: createPlan
    intent: Create a product plan
    question: How do I add a new plan to a product?
  - id: retrievePlan
    intent: Get a product plan
    question: What price and billing period does a plan have?
  - id: updatePlan
    intent: Update a product plan
    question: Can I change the renewal price of an existing plan?
  - id: deletePlan
    intent: Delete a product plan
    question: How do I remove a plan from a product?
  - id: calculateTax
    intent: Estimate tax for a plan
    question: What tax will a customer pay on a plan at a given address?
  phrasing_ops: 6
  slug: whop-plans-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Products (access passes) that companies sell.
  name: Whop Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: What products are available in my company?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my company?
  - id: retrieveProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProduct
    intent: Update a product
    question: Can I change a product's title or route?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product?
  phrasing_ops: 5
  slug: whop-products-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Discount / promo codes applied at checkout.
  name: Whop Promo Codes API
  phrasing_intents:
  - id: listPromoCodes
    intent: List promo codes
    question: What discount codes have I created?
  - id: createPromoCode
    intent: Create a promo code
    question: How do I create a discount code for my store?
  - id: retrievePromoCode
    intent: Get a promo code
    question: What amount or percent does a particular promo code give?
  - id: updatePromoCode
    intent: Update a promo code
    question: Can I change the amount off on an existing promo code?
  - id: deletePromoCode
    intent: Delete a promo code
    question: How do I remove a discount code?
  phrasing_ops: 5
  slug: whop-promo-codes-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Programmatic payouts to users and connected accounts.
  name: Whop Transfers API
  phrasing_intents:
  - id: listTransfers
    intent: List payout transfers
    question: Which payouts have been sent to my connected accounts?
  - id: createTransfer
    intent: Pay out to a connected account
    question: How do I pay out a user's earnings to their connected account?
  - id: retrieveTransfer
    intent: Get a payout transfer
    question: What is the status of a specific payout?
  phrasing_ops: 3
  slug: whop-transfers-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Whop users and their access checks.
  name: Whop Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users of my Whop company?
  - id: retrieveUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or email?
  - id: checkUserAccess
    intent: Check a user's access to an experience
    question: Does a user have access to a given experience?
  phrasing_ops: 4
  slug: whop-users-api
- baseURL: https://api.whop.com/api/v1
  baseurl_source: declared
  description: Webhook endpoint registration for platform events.
  name: Whop Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhooks
    question: Which webhooks are configured on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send events to my own URL when a purchase happens?
  - id: retrieveWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: whop-webhooks-api
artifact_total: 51
asyncapis:
- description: AsyncAPI 2.6 description of Whop's **realtime WebSocket** surface, used by Whop apps for bidirectional realtime messaging (custom app messages plus chat / feed updates) between connected clients and W
  name: Whop Realtime WebSocket
  slug: whop-asyncapi
- description: ''
  name: Whop Webhooks
  slug: whop-webhooks
collections:
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations API
  slug: open-whop-checkout-configurations-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Companies API
  slug: open-whop-companies-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Memberships API
  slug: open-whop-memberships-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Payments API
  slug: open-whop-payments-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Plans API
  slug: open-whop-plans-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Products API
  slug: open-whop-products-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Promo Codes API
  slug: open-whop-promo-codes-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Transfers API
  slug: open-whop-transfers-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Users API
  slug: open-whop-users-api
- collection_type: open
  name: Whop REST API (v1) Checkout Configurations Webhooks API
  slug: open-whop-webhooks-api
- collection_type: open
  name: Whop REST API (v1)
  slug: open-whop
common:
- group: design
  href: https://artifacts.apis.io/whop/rules/whop-rules.yml
  title: ''
  type: Spectral
  url: rules/whop-rules.yml
- group: design
  href: https://artifacts.apis.io/whop/rules/whop-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/whop-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/whop/json-ld/whop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whop-context.jsonld
- group: design
  href: https://artifacts.apis.io/whop/vocabulary/whop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whop/asyncapi/whop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whop-webhooks.yml
- group: design
  href: https://artifacts.apis.io/whop/data-model/whop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whop-data-model.yml
- group: build
  href: https://artifacts.apis.io/whop/cli/whop-cli.yml
  title: ''
  type: CLI
  url: cli/whop-cli.yml
- group: operate
  href: https://artifacts.apis.io/whop/changelog/whop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whop-changelog.yml
- group: design
  href: https://artifacts.apis.io/whop/conventions/whop-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whop-conventions.yml
- group: design
  href: https://artifacts.apis.io/whop/conventions/whop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whop-conventions.yml
- group: start
  href: https://artifacts.apis.io/whop/sandbox/whop-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/whop-sandbox.yml
- group: design
  href: https://artifacts.apis.io/whop/lifecycle/whop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whop/errors/whop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whop/conformance/whop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whop-conformance.yml
- group: other
  href: https://artifacts.apis.io/whop/overlays/whop-checkout-configurations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whop-checkout-configurations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/whop/llms/whop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whop-llms.txt
- group: agent
  href: https://artifacts.apis.io/whop/mcp/whop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whop/well-known/whop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whop-well-known.yml
- group: other
  href: https://artifacts.apis.io/whop/hosts/whop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whop-hosts.yml
- group: build
  href: https://artifacts.apis.io/whop/integrations/whop-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/whop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/whop/vendors/whop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whop-vendors.yml
- group: build
  href: https://artifacts.apis.io/whop/packages/whop-packages.yml
  title: ''
  type: SDKs
  url: packages/whop-packages.yml
- group: build
  href: https://artifacts.apis.io/whop/packages/whop-packages.yml
  title: ''
  type: Packages
  url: packages/whop-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whop.com/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whop.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://whop.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://whop.com/network/pricing/
- group: start
  title: ''
  type: Login
  url: https://whop.com/login/?next=%2F&newUserNext=%2Fstart%3Fnew_user%3D1%26entry%3Dhome
- group: operate
  title: ''
  type: ChangeLog
  url: https://whop.com/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.whop.com/developer/websites/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.whop.com/api-reference/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://whop.com/blog/rss/
- group: other
  href: https://artifacts.apis.io/whop/capabilities/whop-capability-edges.yml
  title: Whop Business Capability Map
  type: CapabilityMap
  url: capabilities/whop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whop/agentic-access/whop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whop/security/whop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whop/authentication/whop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whop-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whopio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whop
- group: company
  title: ''
  type: Website
  url: https://whop.com
- group: other
  title: ''
  type: Checkout
  url: https://apis.io/tags/checkout/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whop.com/developer/api/getting-started
- group: commercial
  href: https://artifacts.apis.io/whop/plans/whop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whop/rate-limits/whop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whop/finops/whop-finops.yml
  title: ''
  type: FinOps
  url: finops/whop-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://whop.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whopio/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whopio/whop-payments-network-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whopio/plugins
created: '2026-07-05'
description: 'Whop is a marketplace and commerce platform for selling digital products, memberships, and access to online communities, courses, software, and other creator offerings. Sellers ("companies") list products (access passes) with pricing plans, take payments, and manage member access - often gating Discord or Telegram communities, apps, and content. Whop exposes a public developer platform: a current REST API (v1) at api.whop.com/api/v1 and a GraphQL API at api.whop.com/public-graphql, covering memberships, products, plans, payments, users, companies, checkout, transfers/payouts, webhooks, and more, plus an app framework, JavaScript/Python/Ruby SDKs, OAuth, and a realtime WebSocket for apps. Whop is free to start and monetizes through transaction fees rather than a subscription for API access.'
finops:
- has_sources: true
  method: generated
  name: Whop Finops
  primary_unit: ''
  service_category: Commerce and Payments
  slug: whop-finops
  template: false
graphqls:
- description: Whop exposes a public GraphQL API alongside its REST v1 API. GraphQL is
  name: Whop GraphQL API
  slug: whop-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whop.png
json_schemas:
- name: CheckoutConfiguration
  property_count: 5
  slug: whop-checkout-configuration
- name: Company
  property_count: 5
  slug: whop-company
- name: Membership
  property_count: 19
  slug: whop-membership
- name: PageInfo
  property_count: 4
  slug: whop-page-info
- name: Payment
  property_count: 20
  slug: whop-payment
- name: Plan
  property_count: 10
  slug: whop-plan
- name: Product
  property_count: 10
  slug: whop-product
- name: PromoCode
  property_count: 6
  slug: whop-promo-code
- name: Transfer
  property_count: 6
  slug: whop-transfer
- name: User
  property_count: 6
  slug: whop-user
- name: Webhook
  property_count: 5
  slug: whop-webhook
jsonld:
- class_count: 12
  name: Whop Context
  property_count: 63
  slug: whop-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.whop.com over HTTP.
  name: Whop MCP Server
  slug: whop
modified: '2026-10-06'
name: Whop
nav: Providers
network: true
overview: 'Whop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Realtime WebSocket API, Checkout Configurations API, Companies API, and 9 more. Tagged areas include Membership, Payments, Checkout, Creator Economy, and Marketplace.


  The Whop catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Whop''s developer surface includes CLI, changelog, sandbox, pricing, getting-started guide, API reference, authentication, and 42 more developer resources.'
plans:
- name: Whop Plans Pricing
  plan_count: 3
  slug: whop-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Whop Rate Limits
  slug: whop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Whop — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: whop-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Whop API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: whop-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.43
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 31.6
    developer_ergonomics: 68.0
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whop/whop-2026-09-02T170731.png
security:
- kind: authentication
  name: Whop Authentication
  slug: whop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Whop Domain Security
  slug: whop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: whop-company-management
  slug: whop-company-management
  url: https://artifacts.apis.io/whop/skills/whop-company-management.md
- name: whop-create-and-retrieve-payment
  slug: whop-create-and-retrieve-payment
  url: https://artifacts.apis.io/whop/skills/whop-create-and-retrieve-payment.md
- name: whop-transfer-create-and-view
  slug: whop-transfer-create-and-view
  url: https://artifacts.apis.io/whop/skills/whop-transfer-create-and-view.md
- name: whop-webhook-management
  slug: whop-webhook-management
  url: https://artifacts.apis.io/whop/skills/whop-webhook-management.md
slug: whop
tags:
- Membership
- Payments
- Checkout
- Creator Economy
- Marketplace
- Digital Products
- Access Control
- Commerce
- Real-Time
website: https://whop.com
---
