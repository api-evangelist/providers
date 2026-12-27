---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Bolt Financial Agentic Access
  operation_count: 58
  slug: bolt-financial-agentic-access
  summary_line: 58 operations · 41 acting
api_count: 4
apis:
- description: 'Bolt exposes two Model Context Protocol surfaces: a hosted documentation MCP server advertised at help.boltapp.com/mcp with search_docs, get_doc_page and list_doc_sections tools, and a Speakeasy-gener'
  name: Bolt MCP Servers
  slug: mcp
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Use the Account endpoint to view and manage customer accounts. Perform actions such as creating an account, updating an address, or adding a payment method. This endpoint is for merchants using the Ac
  name: Bolt Financial Account API
  phrasing_intents:
  - id: getAccount
    intent: Get a shopper's account details
    question: How do I pre-fill checkout fields with a shopper's saved addresses and payment methods?
  - id: createAccount
    intent: Create a Bolt shopping account
    question: How do I create a Bolt account for a shopper from my backend?
  - id: updateAccountProfile
    intent: Update a shopper's profile
    question: How do I change a shopper's first or last name in their account?
  - id: addAddress
    intent: Add an address to a shopper's account
    question: How do I add a new shipping address to a shopper's account?
  - id: deleteAddress
    intent: Delete an address from a shopper's account
    question: How do I remove an address from a shopper's account?
  - id: replaceAddress
    intent: Replace an address in a shopper's account
    question: How do I replace an address in a shopper's account with a new one?
  - id: editAddress
    intent: Edit an existing address in a shopper's account
    question: How do I change the city or postal code on an address already in a shopper's account?
  - id: detectAccount
    intent: Check whether a shopper has a Bolt account
    question: How do I check if a shopper already has a Bolt account before creating one?
  phrasing_ops: 16
  slug: bolt-financial-account-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Implement Callback endpoints on your servers to power Bolt experiences. Different Bolt packages require different callbacks to be implemented. Consult your relevant product documentation for a list of
  name: Bolt Financial Callbacks API
  phrasing_intents:
  - id: callbackAccountUpsert
    intent: Create or update a shopper account
    question: How do I create a shopper account from a callback?
  phrasing_ops: 1
  slug: bolt-financial-callbacks-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Use this resource to retrieve and set Merchant Callback URLs. Bolt uses these URLs to exchange information with your commerce server. See our related guide [About the Merchant Callback API](https://he
  name: Bolt Financial Configuration API
  phrasing_intents:
  - id: getMerchantCallbacks
    intent: Get a merchant division's callback URLs
    question: Which URLs does Bolt send payment events to for a division?
  - id: setMerchantCallbacks
    intent: Set a merchant division's callback URLs
    question: How do I tell Bolt where to send payment events for a division?
  - id: getMerchantIdentifiers
    intent: Get a merchant division's public ID and publishable key
    question: What is my Bolt merchant division's public ID and publishable key?
  phrasing_ops: 3
  slug: bolt-financial-configuration-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Use the Orders API to interact with the customer's cart throughout the checkout process. Pre-checkout, perform actions such as validating inventory, verifying discounts, and calculating taxes. Post-ch
  name: Bolt Financial Orders API
  phrasing_intents:
  - id: createOrderToken
    intent: Create a Bolt order token for checkout
    question: How do I start a Bolt checkout by creating an order token?
  - id: trackOrder
    intent: Send tracking details for a shipment
    question: How do I tell Bolt the carrier and tracking number for a shipment?
  - id: ordersCreate
    intent: Create an order prepared outside Bolt
    question: Can I create an order that was prepared outside the Bolt checkout?
  phrasing_ops: 3
  slug: bolt-financial-orders-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Use the Payments API to process credit card and alternative payment methods with Bolt.
  name: Bolt Financial Payments API
  phrasing_intents:
  - id: paymentsInitialize
    intent: Initialize a logged-in shopper's payment
    question: How do I start a payment for a logged-in shopper?
  - id: paymentsAction
    intent: Finalize a logged-in shopper's pending payment
    question: How does a logged-in shopper confirm a pending payment?
  - id: guestPaymentsInitialize
    intent: Initialize a guest shopper's payment
    question: How do I start a payment for a guest shopper?
  - id: guestPaymentsAction
    intent: Finalize a guest shopper's pending payment
    question: How does a Bolt guest checkout payment get finalized once it's pending?
  phrasing_ops: 4
  slug: bolt-financial-payments-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: '[Statements](/merchants/references/financials/statements/) are available in the Merchant Dashboard for merchants who use Bolt Payments as their processor. Merchants using other processors do not recei'
  name: Bolt Financial Statements API
  phrasing_intents:
  - id: getStatements
    intent: Get a pre-signed URL for a statement file
    question: How do I download my funding statement for a date?
  phrasing_ops: 1
  slug: bolt-financial-statements-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: 'Use the Subscriptions endpoint to manage merchant-side recurring subscriptions created through Bolt Charge: list and retrieve subscriptions, cancel or pause/unpause them, view generated orders, and co'
  name: Bolt Financial Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List a merchant's subscriptions
    question: Which subscriptions belong to my merchant division?
  - id: getSubscription
    intent: Get one subscription
    question: What are the details of a single subscription?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription so no further orders are placed?
  - id: pauseSubscription
    intent: Pause a subscription
    question: Can I skip a subscription's next billing cycle?
  - id: unpauseSubscription
    intent: Unpause a paused subscription
    question: How do I resume a subscription after pausing it?
  - id: getSubscriptionOrders
    intent: List subscription billing cycles
    question: Which billing cycles have been placed for my subscriptions?
  - id: getDunningSettings
    intent: View a merchant division's dunning settings
    question: What dunning settings does my merchant division use to recover failed payments?
  - id: updateDunningSettings
    intent: Update dunning settings
    question: How do I change the retry schedule for failed payments?
  phrasing_ops: 8
  slug: bolt-financial-subscriptions-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: The testing endpoint allows you to test various functionality within Bolt. Create a test credit card to process a test payment in your store. You can also simulate tracking an order’s shipment and pro
  name: Bolt Financial Testing API
  slug: bolt-financial-testing-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: The Tokenizer API from Bolt Financial — 2 operation(s) for tokenizer.
  name: Bolt Financial Tokenizer API
  phrasing_intents:
  - id: tokenizerPublicKey
    intent: Get the public key for tokenizing cards
    question: Where do I get the public key needed to tokenize a card?
  - id: tokenizerToken
    intent: Tokenize a card with the public key
    question: How do I tokenize a card using the public key?
  phrasing_ops: 2
  slug: bolt-financial-tokenizer-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Use the Transactions endpoint to authorize payments when the shopper checks out and handle post authorization actions such as captures and refunds. You can use a shopper's existing saved payment infor
  name: Bolt Financial Transactions API
  phrasing_intents:
  - id: authorizeTransaction
    intent: Authorize a card payment
    question: How do I charge a guest shopper's card without saving it?
  - id: captureTransaction
    intent: Capture funds from an authorized transaction
    question: How do I pull funds from a transaction I authorized earlier?
  - id: refundTransaction
    intent: Refund a captured transaction
    question: How do I issue a refund to a customer?
  - id: reviewTransaction
    intent: Approve or reject a transaction manually
    question: How do I manually approve a transaction that was held for review?
  - id: voidTransaction
    intent: Cancel an authorization before capture
    question: How do I cancel a card authorization that hasn't been captured yet?
  - id: getTransactionDetails
    intent: Get full details of a transaction
    question: What are the full details of a given transaction?
  - id: updateTransaction
    intent: Update a transaction after authorization
    question: How do I update a transaction's metadata after authorization?
  - id: proxyTransaction
    intent: Authorize a card through a PSP using TaaS
    question: Can I pass raw card data through a proxy to my payment processor without touching it?
  phrasing_ops: 8
  slug: bolt-financial-transactions-api
- baseURL: https://api.boltapp.com
  baseurl_source: declared
  description: Set up webhooks to notify your backend of events within Bolt. These webhooks can communicate with your OMS or other systems to keep them up to date with Bolt. See our related guide on [Webhooks](https
  name: Bolt Financial Webhooks API
  phrasing_intents:
  - id: queryWebhooks
    intent: List a merchant division's webhooks
    question: Which Bolt webhooks are configured for my merchant division?
  - id: createWebhook
    intent: Create a webhook to receive payment events
    question: How do I get notified when a payment fails or is captured?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: getWebhook
    intent: Get a webhook's configuration
    question: What URL and events does a specific webhook send to?
  phrasing_ops: 4
  slug: bolt-financial-webhooks-api
- baseURL: https://help.boltapp.com/mcp
  baseurl_source: declared
  description: Use this endpoint to retrieve an OAuth token. Use the token to allow your ecommerce server to make calls to the Account endpoint and create a one-click checkout experience for shoppers. See related gu
  name: Bolt Financial O Auth API
  phrasing_intents:
  - id: OAuthToken
    intent: Get an OAuth access token
    question: How do I exchange an authorization code for an access token?
  - id: oauthGetToken
    intent: Get or refresh an OAuth token
    question: Can I get a new OAuth token or refresh an existing one in one call?
  phrasing_ops: 2
  slug: bolt-financial-oauth-api
artifact_total: 33
asyncapis:
- description: ''
  name: Bolt Financial Webhooks
  slug: bolt-financial-webhooks
collections:
- collection_type: open
  name: Bolt API Reference
  slug: open-bolt-financial-bolt-api
- collection_type: open
  name: Embedded API Reference
  slug: open-bolt-financial-embeddable-checkout-v1
- collection_type: open
  name: Bolt API Reference
  slug: open-bolt-financial-embeddable-checkout-v3
- collection_type: open
  name: Tokenizer Endpoint
  slug: open-bolt-financial-tokenizer
common:
- group: other
  href: https://artifacts.apis.io/bolt-financial/capabilities/bolt-financial-capability-edges.yml
  title: Bolt Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/bolt-financial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial/agentic-access/bolt-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bolt-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bolt-financial/security/bolt-financial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bolt-financial-trust-center.yml
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BoltApp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bolt-com
- group: other
  title: ''
  type: X
  url: https://x.com/bolt
- group: commercial
  href: https://artifacts.apis.io/bolt-financial/plans/bolt-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bolt-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bolt-financial/rate-limits/bolt-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bolt-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bolt-financial/finops/bolt-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/bolt-financial-finops.yml
- group: other
  title: ''
  type: MerchantDashboard
  url: https://merchant.bolt.com
- group: other
  href: https://artifacts.apis.io/bolt-financial/overlays/bolt-financial-bolt-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolt-financial-bolt-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bolt-financial/overlays/bolt-financial-embeddable-checkout-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolt-financial-embeddable-checkout-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bolt-financial/overlays/bolt-financial-embeddable-checkout-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolt-financial-embeddable-checkout-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bolt-financial/overlays/bolt-financial-tokenizer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolt-financial-tokenizer-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bolt-financial/security/bolt-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolt-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bolt.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.boltapp.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://help.boltapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.boltapp.com/api-bolt/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.boltapp.com/getting-started/introduction/
- group: operate
  title: ''
  type: Support
  url: https://help.boltapp.com/support
- group: company
  title: ''
  type: Blog
  url: https://boltapp.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BoltApp
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bolt-inc/bolt-public
- group: commercial
  title: ''
  type: Pricing
  url: https://help.boltapp.com/dashboard/billing/fees/
- group: start
  title: ''
  type: SignUp
  url: https://merchant.boltapp.com/onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boltapp.com/end-user-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boltapp.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bolt.com
- group: operate
  href: https://artifacts.apis.io/bolt-financial/changelog/bolt-financial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bolt-financial-changelog.yml
- group: build
  href: https://artifacts.apis.io/bolt-financial/packages/bolt-financial-packages.yml
  title: ''
  type: Packages
  url: packages/bolt-financial-packages.yml
- group: build
  href: https://artifacts.apis.io/bolt-financial/packages/bolt-financial-packages.yml
  title: ''
  type: SDKs
  url: packages/bolt-financial-packages.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial/well-known/bolt-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bolt-financial-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial/llms/bolt-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bolt-financial-llms.txt
- group: auth
  href: https://artifacts.apis.io/bolt-financial/authentication/bolt-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bolt-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bolt-financial/scopes/bolt-financial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bolt-financial-scopes.yml
- group: other
  href: https://artifacts.apis.io/bolt-financial/well-known/bolt-financial-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/bolt-financial-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/bolt-financial/conventions/bolt-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bolt-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/conventions/bolt-financial-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bolt-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/errors/bolt-financial-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bolt-financial-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/lifecycle/bolt-financial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bolt-financial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/conformance/bolt-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bolt-financial-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bolt-financial/conformance/bolt-financial-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bolt-financial-conformance.yml
- group: start
  href: https://artifacts.apis.io/bolt-financial/sandbox/bolt-financial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bolt-financial-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/components/bolt-financial-components.yml
  title: ''
  type: Components
  url: components/bolt-financial-components.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/data-model/bolt-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bolt-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/bolt-financial/asyncapi/bolt-financial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bolt-financial-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bolt-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bolt-financial/terms/bolt-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bolt-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bolt-financial/privacy/bolt-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bolt-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bolt-financial/eligibility/bolt-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bolt-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bolt-financial/ai-preferences/bolt-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bolt-financial-ai-preferences.yml
created: '2026-07-31'
description: 'Bolt Financial, Inc. is an American commerce technology company that gives retailers a one-click, identity-powered checkout backed by a shopper account network, payments processing, tokenization and fraud protection. Merchants integrate Bolt either through platform plugins (Adobe Commerce/Magento, BigCommerce, Salesforce Commerce Cloud, Shopify, WooCommerce) or directly against a REST API surface that covers shopper accounts, order tokens, transaction authorize/capture/refund/void, subscriptions, product catalog, merchant statements, webhooks and a hosted card tokenizer. Bolt publishes OpenAPI 3.0 definitions for its Bolt API, Embeddable Checkout v1 and v3, and Tokenizer endpoints, ships first-party SDKs for TypeScript, Python, C#, Go, PHP, iOS/Swift, Android/Kotlin, React Native, Unity and Unreal, and maintains an explicit agent-facing surface: an llms.txt index, a hosted documentation MCP server and two published agent skills.'
finops:
- has_sources: true
  method: derived
  name: Bolt Financial Finops
  primary_unit: ''
  service_category: ''
  slug: bolt-financial-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company-images/bolt-financial.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.boltapp.com.
  name: Bolt Financial MCP Server
  slug: bolt-financial-mcp-yml
modified: '2026-07-31'
name: Bolt Financial
nav: Providers
network: true
overview: 'Bolt Financial publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Callbacks API, Configuration API, and 10 more. Tagged areas include Company, Payments, Checkout, E-Commerce, and Fintech.


  The Bolt Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bolt Financial''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Bolt Financial Plans Pricing
  plan_count: 0
  slug: bolt-financial-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Bolt Financial Rate Limits
  slug: bolt-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Bolt Financial API Rules
  rule_count: 65
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 16
  slug: bolt-financial-rules
scopes:
- name: Bolt Financial Scopes
  scope_count: 4
  slug: bolt-financial-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.41
  coverage:
    artifact_dirs: 41
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 77.9
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/bolt-financial/bolt-financial-2026-08-07T162709.png
security:
- kind: authentication
  name: Bolt Financial Authentication
  slug: bolt-financial-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Bolt Financial Domain Security
  slug: bolt-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bolt Financial Trust Center
  slug: bolt-financial-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: bolt-api-verify
  slug: bolt-financial-bolt-api-verify
  url: https://artifacts.apis.io/bolt-financial/skills/bolt-financial-bolt-api-verify.md
- name: bolt-gaming-docs
  slug: bolt-financial-bolt-gaming-docs
  url: https://artifacts.apis.io/bolt-financial/skills/bolt-financial-bolt-gaming-docs.md
- name: bolt-financial-charge-and-settle
  slug: bolt-financial-charge-and-settle
  url: https://artifacts.apis.io/bolt-financial/skills/bolt-financial-charge-and-settle.md
- name: bolt-financial-shopper-account-oauth
  slug: bolt-financial-shopper-account-oauth
  url: https://artifacts.apis.io/bolt-financial/skills/bolt-financial-shopper-account-oauth.md
- name: bolt-financial-webhooks-and-tokenizer
  slug: bolt-financial-webhooks-and-tokenizer
  url: https://artifacts.apis.io/bolt-financial/skills/bolt-financial-webhooks-and-tokenizer.md
slug: bolt-financial
tags:
- Company
- Payments
- Checkout
- E-Commerce
- Fintech
- Subscription
- Tokenization
- Fraud Prevention
- Identity
- Webhook
website: https://www.bolt.com
---
