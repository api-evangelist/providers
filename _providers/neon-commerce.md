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
  - sandbox
  trial: false
  try_now: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Neon Commerce Agentic Access
  operation_count: 48
  slug: neon-commerce-agentic-access
  summary_line: 48 operations · 28 acting
api_count: 10
apis:
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Account API from Neon Commerce — 2 operation(s) for account.
  name: Neon Commerce Account API
  phrasing_intents:
  - id: mergeAccounts
    intent: Merge two player accounts
    question: How do I merge a player's duplicate accounts into one?
  - id: unmergeAccounts
    intent: Unmerge a merged player account
    question: How do I split a merged player account back into separate accounts?
  phrasing_ops: 2
  slug: neon-commerce-account-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Assets API from Neon Commerce — 4 operation(s) for assets.
  name: Neon Commerce Assets API
  phrasing_intents:
  - id: createBrandImage
    intent: Upload a brand image
    question: How do I upload a logo image for my store?
  - id: getBrandImages
    intent: List brand images
    question: Which brand images are available for my storefront?
  - id: createInventoryImage
    intent: Upload an inventory image
    question: How do I upload a product photo?
  - id: getInventoryImages
    intent: List inventory images
    question: Which product images are available?
  - id: deleteBrandImage
    intent: Delete a brand image
    question: How do I remove a brand image?
  - id: deleteInventoryImage
    intent: Delete an inventory image
    question: How do I remove a product image?
  phrasing_ops: 6
  slug: neon-commerce-assets-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Auth API from Neon Commerce — 1 operation(s) for auth.
  name: Neon Commerce Auth API
  phrasing_intents:
  - id: createToken
    intent: Link a player code to an account and get a token
    question: How do I authenticate a shop player who bought an item?
  phrasing_ops: 1
  slug: neon-commerce-auth-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Checkout API from Neon Commerce — 3 operation(s) for checkout.
  name: Neon Commerce Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Create a standalone checkout
    question: How do I create a checkout for a customer to pay for a product?
  - id: expireCheckout
    intent: Expire a checkout
    question: How do I cancel a checkout that is still open?
  - id: getCheckout
    intent: Get a checkout's status
    question: Has a customer's checkout been paid or failed?
  phrasing_ops: 3
  slug: neon-commerce-checkout-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Client API from Neon Commerce — 4 operation(s) for client.
  name: Neon Commerce Client API
  phrasing_intents:
  - id: createClientToken
    intent: Issue a client token for the Neon APIs
    question: How do I get a client token to make client-side requests to Neon?
  - id: createCheckoutClient
    intent: Create a checkout from a client token
    question: How do I create a checkout for a user from their client token?
  - id: clientClaimPurchase
    intent: Mark an unclaimed purchase as claimed
    question: How do I mark a purchase as claimed after the user finishes?
  - id: clientGetPurchasesUnclaimed
    intent: List a user's unclaimed purchases
    question: Which purchases has the user not claimed yet?
  phrasing_ops: 4
  slug: neon-commerce-client-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Payouts API from Neon Commerce — 1 operation(s) for payouts.
  name: Neon Commerce Payouts API
  phrasing_intents:
  - id: getPayouts
    intent: List payouts
    question: Which payouts have I sent out?
  phrasing_ops: 1
  slug: neon-commerce-payouts-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Prices API from Neon Commerce — 1 operation(s) for prices.
  name: Neon Commerce Prices API
  phrasing_intents:
  - id: getLocalizedPricingByIpAddressOrCountry
    intent: Get localized prices by IP or country
    question: How much does a product cost in a given country?
  phrasing_ops: 1
  slug: neon-commerce-prices-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Pricing Sheet API from Neon Commerce — 1 operation(s) for pricing sheet.
  name: Neon Commerce Pricing Sheet API
  phrasing_intents:
  - id: getActivePricingSheet
    intent: Get the active pricing sheet
    question: What is the active pricing sheet for my environment?
  phrasing_ops: 1
  slug: neon-commerce-pricing-sheet-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Purchases API from Neon Commerce — 6 operation(s) for purchases.
  name: Neon Commerce Purchases API
  phrasing_intents:
  - id: findPurchase
    intent: Find a purchase by checkout ID or order number
    question: How do I find a purchase when I only have the checkout ID?
  - id: getPurchase
    intent: Get a purchase
    question: What does a single purchase record contain?
  - id: getPurchaseRefunds
    intent: List refunds on purchases
    question: What refunds have been issued on purchases in my store?
  - id: getPurchases
    intent: List all purchases
    question: What purchases exist in my environment?
  - id: refundPurchase
    intent: Refund a purchase
    question: How do I refund a customer's purchase?
  - id: subscribeToWebhooks
    intent: Subscribe to purchase webhooks
    question: How do I get notified when a purchase is refunded?
  phrasing_ops: 6
  slug: neon-commerce-purchases-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Reports API from Neon Commerce — 1 operation(s) for reports.
  name: Neon Commerce Reports API
  phrasing_intents:
  - id: getReport
    intent: Get a report's details
    question: How do I fetch the details of a report by its ID?
  phrasing_ops: 1
  slug: neon-commerce-reports-api
- baseURL: https://status-api.neonpay.com
  baseurl_source: contract
  conformant_ops: 1
  description: The Status API from Neon Commerce — 1 operation(s) for status.
  name: Neon Commerce Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of the Neon API
    question: Is the Neon API up and responding right now?
  phrasing_ops: 1
  slug: neon-commerce-status-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Storefront API from Neon Commerce — 9 operation(s) for storefront.
  name: Neon Commerce Storefront API
  phrasing_intents:
  - id: createStorefrontItems
    intent: Create items for the storefront
    question: How do I add new items to my game's storefront?
  - id: createStorefrontOfferGroups
    intent: Create offer groups
    question: How do I group offers together in the storefront?
  - id: createStorefrontOffers
    intent: Create offers
    question: How do I add a new offer that players can buy?
  - id: getStorefrontOffers
    intent: List offers in the storefront
    question: What offers are currently available in the storefront?
  - id: deleteStorefrontItem
    intent: Delete a storefront item
    question: How do I remove an item from the storefront?
  - id: getStorefrontItem
    intent: Get a storefront item by code
    question: How do I look up one item in the storefront by its code?
  - id: updateStorefrontItem
    intent: Update a storefront item
    question: How do I change an item's image or description in the storefront?
  - id: deleteStorefrontOffer
    intent: Delete a storefront offer
    question: How do I remove an offer from the storefront?
  phrasing_ops: 17
  slug: neon-commerce-storefront-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Subscriptions API from Neon Commerce — 4 operation(s) for subscriptions.
  name: Neon Commerce Subscriptions API
  phrasing_intents:
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a player's subscription?
  - id: generateUpdatePaymentMethodUrl
    intent: Generate a payment method update link
    question: How does a player change their credit card on a subscription?
  - id: getSubscription
    intent: Get a subscription's details
    question: What is the status of a subscription?
  - id: postSubscription
    intent: Create a subscription
    question: How do I create a subscription for a player?
  phrasing_ops: 4
  slug: neon-commerce-subscriptions-api
artifact_total: 35
asyncapis:
- description: ''
  name: Neon Commerce Webhooks Asyncapi
  slug: neon-commerce-webhooks-asyncapi
collections:
- collection_type: open
  name: Account API
  slug: open-neon-commerce-account-api
- collection_type: open
  name: Account Assets API
  slug: open-neon-commerce-assets-api
- collection_type: open
  name: Account Auth API
  slug: open-neon-commerce-auth-api
- collection_type: open
  name: Account Checkout API
  slug: open-neon-commerce-checkout-api
- collection_type: open
  name: Account Client API
  slug: open-neon-commerce-client-api
- collection_type: open
  name: Account Payouts API
  slug: open-neon-commerce-payouts-api
- collection_type: open
  name: Account Prices API
  slug: open-neon-commerce-prices-api
- collection_type: open
  name: Account Pricing Sheet API
  slug: open-neon-commerce-pricing-sheet-api
- collection_type: open
  name: Account Purchases API
  slug: open-neon-commerce-purchases-api
- collection_type: open
  name: Account Reports API
  slug: open-neon-commerce-reports-api
- collection_type: open
  name: Account Status API
  slug: open-neon-commerce-status-api
- collection_type: open
  name: Account Storefront API
  slug: open-neon-commerce-storefront-api
- collection_type: open
  name: Account Subscriptions API
  slug: open-neon-commerce-subscriptions-api
common:
- group: other
  href: https://artifacts.apis.io/neon-commerce/capabilities/neon-commerce-capability-edges.yml
  title: Neon Commerce Business Capability Map
  type: CapabilityMap
  url: capabilities/neon-commerce-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/overlays/neon-commerce-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neon-commerce-account-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/neon-commerce/security/neon-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neon-commerce-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/agentic-access/neon-commerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neon-commerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neon-commerce/authentication/neon-commerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neon-commerce-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.neonpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.neonpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neonpay.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neonpay.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neonpay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.neonpay.com
- group: company
  title: ''
  type: Blog
  url: https://www.neonpay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.neonpay.com/docs/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.neonpay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neonpay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neonpay.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neon-xyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neonpay
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.neonpay.com/changelog
- group: agent
  href: https://artifacts.apis.io/neon-commerce/llms/neon-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neon-commerce-llms.txt
- group: design
  href: https://artifacts.apis.io/neon-commerce/conventions/neon-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neon-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/errors/neon-commerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neon-commerce-problem-types.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/errors/neon-commerce-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/neon-commerce-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/neon-commerce/sandbox/neon-commerce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/neon-commerce-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/neon-commerce/changelog/neon-commerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neon-commerce-changelog.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/lifecycle/neon-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neon-commerce-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/neon-commerce/lifecycle/neon-commerce-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/neon-commerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/asyncapi/neon-commerce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/neon-commerce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/data-model/neon-commerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neon-commerce-data-model.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/mcp/neon-commerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neon-commerce-mcp.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/packages/neon-commerce-packages.yml
  title: ''
  type: Packages
  url: packages/neon-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/packages/neon-commerce-packages.yml
  title: ''
  type: SDKs
  url: packages/neon-commerce-packages.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/components/neon-commerce-components.yml
  title: ''
  type: Components
  url: components/neon-commerce-components.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/conformance/neon-commerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neon-commerce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/privacy/neon-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neon-commerce-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/neon-commerce/terms/neon-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neon-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/eligibility/neon-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neon-commerce-eligibility.yml
created: '2026-07-17'
description: Neon Commerce (Neon) is the direct-to-consumer commerce and payments platform for mobile and PC game developers, backed by a16z Games, Thrive Capital, Griffin Gaming Partners and Ribbit Capital. Neon lets studios launch a branded web storefront (Neon Shop), embed or host checkout (Neon Checkout), and accept global payments across 50+ markets and 30+ payment methods as merchant of record — shifting revenue away from app-store fees to owned direct-to-consumer channels. The Neon API (base https://api.neonpay.com) exposes storefront/offer/item management, checkout and subscription creation, purchase and refund lookups, payouts, reports, player authentication, brand/inventory image assets, and a full webhook/callback event surface, with sandbox and production environments scoped by API key.
image: https://www.neonpay.com/api/media/file/meta-image-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 48 tools listed. A candidate, not confirmed as published by the provider.
  name: Neon Commerce MCP Server
  slug: neon-commerce
modified: '2026-07-20'
name: Neon Commerce
nav: Providers
network: true
overview: 'Neon Commerce publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Assets API, Auth API, and 10 more. Tagged areas include Commerce, Payments, Gaming, Checkout, and Storefront.


  The Neon Commerce catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Neon Commerce''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Neon Commerce API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: neon-commerce-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.04
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neon-commerce/neon-commerce-2026-08-17T082605.png
security:
- kind: authentication
  name: Neon Commerce Authentication
  slug: neon-commerce-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Neon Commerce Domain Security
  slug: neon-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Refund and reconcile a Neon purchase
  slug: neon-commerce-refund-and-reconcile
  url: https://artifacts.apis.io/neon-commerce/skills/neon-commerce-refund-and-reconcile.md
- name: Sell a game item with Neon Checkout
  slug: neon-commerce-sell-via-checkout
  url: https://artifacts.apis.io/neon-commerce/skills/neon-commerce-sell-via-checkout.md
- name: Set up a Neon storefront catalog
  slug: neon-commerce-setup-storefront
  url: https://artifacts.apis.io/neon-commerce/skills/neon-commerce-setup-storefront.md
slug: neon-commerce
tags:
- Commerce
- Payments
- Gaming
- Checkout
- Storefront
- Direct to Consumer
- Subscription
- Merchant of Record
- Game Monetization
- Company
website: https://www.neonpay.com/
---
