---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Olo Agentic Access
  operation_count: 12
  slug: olo-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 2
apis:
- description: The Olo Dispatch API orchestrates direct delivery for restaurants by routing orders to a network of delivery service providers (DSPs) such as DoorDash Drive, Uber Direct, Postmates, and Relay. Dispatc
  name: Olo Dispatch API
  slug: olo-dispatch
- description: The Olo POS Interface Specification (commonly OloCloud) is the contract POS vendors implement to make their point-of-sale system natively integrable with Olo's ordering platform. The interface defines
  name: Olo POS Interface (OloCloud)
  slug: olo-pos-interface
- description: Omnivore (acquired by Olo in 2019) is a universal POS API that abstracts 12+ point-of-sale systems behind a single REST surface, handling 5.6M API calls per day across 23,000+ restaurant locations. En
  name: Omnivore POS API
  slug: olo-omnivore
- description: 'Olo Pay is the platform''s embedded payments solution, providing PCI-compliant card capture, tokenization, Apple Pay / Google Pay digital wallet acceptance, network tokenization, fraud prevention, and '
  name: Olo Pay API
  slug: olo-pay
- description: The Olo Network is a second-party ordering ecosystem that exposes participating restaurant brands' menus and ordering surfaces to high-intent guest channels (super-apps, wallets, voice agents, AI assi
  name: Olo Network API
  slug: olo-network
- description: Olo Marketing and the Guest Data Platform (GDP) unify first-party guest data captured across ordering, payments, loyalty, host, and sentiment signals into a single guest profile that powers segmentati
  name: Olo Marketing & Guest Data Platform API
  slug: olo-marketing
- description: Olo Host (acquired from Wisely) provides reservations, waitlist, table management, and host-stand workflows for restaurants. The Host API exposes reservation creation, waitlist updates, table state, a
  name: Olo Host API
  slug: olo-host
- description: Olo Sentiment aggregates guest feedback signals - post-order surveys, public reviews (Google, Yelp), and social mentions - and exposes them through a sentiment API used for reputation management dashb
  name: Olo Sentiment API
  slug: olo-sentiment
- description: Olo exposes outbound webhooks that fire on order lifecycle events (placed, confirmed, ready, completed, refunded), gift-card activity, loyalty accrual / redemption, tender events, and marketplace stat
  name: Olo Webhooks
  slug: olo-webhooks
- baseURL_template: https://{providerHost}
  baseurl_source: spec_template
  description: Loyalty account creation and lookup
  name: Olo Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create a guest's loyalty account
    question: How do I create a loyalty account for a guest in the promotions system?
  - id: findAccounts
    intent: Find a guest's loyalty account
    question: How do I find a guest's loyalty account by membership number?
  - id: getAccount
    intent: Get a loyalty account
    question: How do I retrieve a guest's loyalty account by its ID?
  phrasing_ops: 3
  slug: olo-accounts-api
- baseURL_template: https://{providerHost}
  baseurl_source: spec_template
  description: Loyalty point accrual and void
  name: Olo Accruals API
  phrasing_intents:
  - id: accruePoints
    intent: Accrue loyalty points for an order
    question: How do I give a guest loyalty points for a purchase?
  - id: voidAccrual
    intent: Void a loyalty point accrual
    question: Can I undo loyalty points I already accrued?
  phrasing_ops: 2
  slug: olo-accruals-api
- baseURL: https://ordering.api.olosandbox.com
  baseurl_source: spec
  description: Brand-level configuration and metadata
  name: Olo Brand API
  phrasing_intents:
  - id: getBrand
    intent: Get the authenticated brand's configuration
    question: Which brand am I authenticated as?
  phrasing_ops: 1
  slug: olo-brand-api
- baseURL_template: https://{providerHost}
  baseurl_source: spec_template
  description: Validation and redemption of coupons and loyalty rewards
  name: Olo Promotions API
  phrasing_intents:
  - id: validatePromotions
    intent: Validate coupons and loyalty rewards on a basket
    question: How do I check whether a customer's coupon or loyalty reward will apply to their order?
  - id: redeemPromotions
    intent: Redeem coupons and loyalty rewards on a placed order
    question: How do I finalize the discounts a customer's coupon earned once the order is placed?
  - id: voidRedemption
    intent: Void a redeemed set of coupons and rewards
    question: How do I undo the discounts a customer's coupon earned after the order was placed?
  phrasing_ops: 3
  slug: olo-promotions-api
- baseURL: https://ordering.api.olosandbox.com
  baseurl_source: spec
  description: Marketplace Rails partner export and order injection operations
  name: Olo Rails API
  phrasing_intents:
  - id: getVendorExportStatus
    intent: Check the Rails vendor export status
    question: Has the Rails export of my restaurant vendors finished?
  - id: createBasket
    intent: Create a basket for a vendor location
    question: How do I start building an order for a restaurant location?
  phrasing_ops: 2
  slug: olo-rails-api
- baseURL: https://ordering.api.olosandbox.com
  baseurl_source: spec
  description: Guest account lookups
  name: Olo Users API
  phrasing_intents:
  - id: checkUserExists
    intent: Check whether a guest account exists
    question: Does a guest account already exist for this email address?
  phrasing_ops: 1
  slug: olo-users-api
artifact_total: 100
asyncapis:
- description: Olo emits outbound HTTP webhooks to partner-registered endpoints for order lifecycle, loyalty, gift-card, tender, and marketplace status events. Each delivery includes an X-Olo-Message-Id header (a un
  name: Olo Webhooks
  slug: olo-webhooks-asyncapi
collections:
- collection_type: postman
  name: Olo Ordering Accounts API
  slug: postman-olo-accounts-api
- collection_type: postman
  name: Olo Ordering Accounts Accruals API
  slug: postman-olo-accruals-api
- collection_type: postman
  name: Olo Ordering Accounts Brand API
  slug: postman-olo-brand-api
- collection_type: postman
  name: Olo Ordering Accounts Promotions API
  slug: postman-olo-promotions-api
- collection_type: postman
  name: Olo Ordering Accounts Rails API
  slug: postman-olo-rails-api
- collection_type: postman
  name: Olo Ordering Accounts Users API
  slug: postman-olo-users-api
- collection_type: open
  name: Olo Ordering Accounts API
  slug: open-olo-accounts-api
- collection_type: open
  name: Olo Ordering Accounts Accruals API
  slug: open-olo-accruals-api
- collection_type: open
  name: Olo Ordering Accounts Brand API
  slug: open-olo-brand-api
- collection_type: open
  name: Olo Ordering API
  slug: open-olo-ordering
- collection_type: open
  name: Olo Ordering Accounts Promotions API
  slug: open-olo-promotions-api
- collection_type: open
  name: Olo Promotions API
  slug: open-olo-promotions
- collection_type: open
  name: Olo Ordering Accounts Rails API
  slug: open-olo-rails-api
- collection_type: open
  name: Olo Ordering Accounts Users API
  slug: open-olo-users-api
common:
- group: other
  href: https://artifacts.apis.io/olo/overlays/olo-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/olo-accounts-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/olo/rules/olo-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/olo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/olo/rules/olo-rules.yml
  title: ''
  type: Spectral
  url: rules/olo-rules.yml
- group: design
  href: https://artifacts.apis.io/olo/rules/olo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/olo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/olo/rules/olo-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/olo-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/olo/vocabulary/olo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/olo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/olo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/olo/asyncapi/olo-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/olo-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/olo/data-model/olo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/olo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.olo.com/
- group: design
  href: https://artifacts.apis.io/olo/errors/olo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/olo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/olo/conformance/olo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olo-conformance.yml
- group: build
  href: https://artifacts.apis.io/olo/mcp/olo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/olo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/olo/mcp/olo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/olo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/olo/well-known/olo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olo-well-known.yml
- group: other
  href: https://artifacts.apis.io/olo/hosts/olo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/olo-hosts.yml
- group: build
  href: https://artifacts.apis.io/olo/integrations/olo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/olo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/olo/vendors/olo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/olo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.olo.com/newsroom
- group: commercial
  href: https://artifacts.apis.io/olo/finops/olo-finops.yml
  title: ''
  type: FinOps
  url: finops/olo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.olo.com/
- group: other
  href: https://artifacts.apis.io/olo/capabilities/olo-capability-edges.yml
  title: Olo Business Capability Map
  type: CapabilityMap
  url: capabilities/olo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ololabs/promotions-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ololabs/promotions-sdk/releases
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/olo/overview
- group: agent
  href: https://artifacts.apis.io/olo/agentic-access/olo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/olo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/olo/security/olo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/olo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/olo/security/olo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/olo/authentication/olo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olo-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.olo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.olo.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.olo.com/Account/Register
- group: start
  title: ''
  type: Login
  url: https://developer.olo.com/Account/Login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.olo.com/
- group: company
  title: ''
  type: Partners
  url: https://partners.olo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.olo.com/api-usage-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.olo.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.olo.com/
- group: operate
  title: ''
  type: Support
  url: https://olosupport.zendesk.com/hc/en-us
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://olosupport.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.olo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ololabs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ololabs/dev-support-code-samples
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ololabs/promotions-sdk
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ololabs/olo-serve-gtm-templates
- group: design
  href: https://artifacts.apis.io/olo/rules/olo-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/olo-spectral-rules.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/olo
- group: other
  title: ''
  type: X
  url: https://twitter.com/olo
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.olo.com/
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/ololabs/dev-support-code-samples
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/olo-pay-ios-sdk-releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/olo-pay-android-sdk-releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/olo-pay-flutter-sdk-releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/pay-digitalwallets-ios-sdk-releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/pay-digitalwallets-android-sdk-releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ololabs/pay-digitalwallets-flutter-sdk-releases
- group: commercial
  href: https://artifacts.apis.io/olo/plans/olo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/olo/rate-limits/olo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/olo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/olo/vocabulary/olo-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/olo-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/olo/json-ld/olo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/olo-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/olo/terms/olo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/olo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/olo/privacy/olo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/olo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/olo/eligibility/olo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/olo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/olo/ai-preferences/olo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/olo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/olo/data-license/olo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/olo-data-license.yml
created: '2026-05-25'
description: Olo is a leading on-demand commerce platform powering the digital experience for restaurant brands, serving approximately 750+ enterprise and emerging chains across 90,000+ restaurant locations. The Olo platform combines online ordering, delivery dispatch, marketplace integration (Rails), payments (Olo Pay), guest data (GDP / Marketing), loyalty, and POS connectivity (Omnivore) into a single restaurant commerce stack. Developers and certified Olo Connect partners build against the Ordering API (custom order injection), Rails API (third-party marketplace order delivery), Dispatch API (delivery orchestration), the POS Interface (OloCloud) for direct POS integrations, the Omnivore API (multi-POS abstraction), the Olo Pay SDKs (iOS, Android, Flutter, Digital Wallets), and a webhook surface that fires order, loyalty, gift-card, and tender events. APIs use signature-based request authorization (HMAC) for ordering/rails plus webhook signature validation; sample code is published for
  C#, Java, PHP, Ruby, JavaScript, and Python. Olo (NYSE - OLO) is headquartered in New York City and went public in March 2021.
examples:
- key_count: 1
  name: Olo Ordering Check User Exists Example
  slug: olo-ordering-check-user-exists-example
- key_count: 1
  name: Olo Ordering Create Basket Example
  slug: olo-ordering-create-basket-example
- key_count: 4
  name: Olo Promotions Account Example
  slug: olo-promotions-account-example
- key_count: 20
  name: Olo Promotions Validate Example
  slug: olo-promotions-validate-example
features:
- description: White-label web, mobile, and kiosk ordering surfaces backed by the Olo Ordering API for 800+ enterprise restaurant brands.
  name: Direct Online Ordering
- description: Bidirectional integration with DoorDash, Uber Eats, Grubhub, Google, and 25+ marketplaces for menu sync and order injection.
  name: Rails Marketplace Integration
- description: Multi-DSP delivery orchestration across DoorDash Drive, Uber Direct, Postmates, and Relay with quote-and-tender routing.
  name: Dispatch Direct Delivery
- description: Curated ordering distribution to super-apps, voice agents, and AI assistants while restaurants retain the guest relationship.
  name: Olo Network (Second-Party Distribution)
- description: Single REST interface abstracting 12+ POS systems (Aloha, PAR Brink, Micros, POSitouch, etc.) for partner integrations.
  name: Omnivore Universal POS API
- description: PCI-compliant card capture, network tokenization, Apple Pay / Google Pay, and fraud prevention via native iOS, Android, and Flutter SDKs.
  name: Olo Pay Embedded Payments
- description: Unified first-party guest profile combining ordering, payments, loyalty, host, and sentiment signals for segmentation and personalization.
  name: Guest Data Platform (GDP)
- description: Lifecycle campaigns and personalization driven by GDP audiences and integrations with Attentive, Infobip, and email providers.
  name: Olo Marketing
- description: Native loyalty plus integrations with Punchh, Paytronix, and Thanx with loyalty SSO bound to ordering and POS.
  name: Olo Loyalty
- description: Reservations, waitlist, and table management (formerly Wisely) feeding GDP for unified guest profiles.
  name: Olo Host
- description: Aggregated post-order surveys, public review monitoring, and automated guest recovery workflows.
  name: Sentiment and Reputation
- description: Catering order management with capacity controls, lead times, and large-order workflows on top of the Ordering API.
  name: Catering+
- description: Digitized phone-order capture that routes voice orders into Olo Ordering and the POS Interface.
  name: Switchboard
- description: Front-end ordering kit and passwordless guest checkout that reduce friction across guest channels.
  name: Serve and Olo Accounts
- description: Local listing management across Google, Yelp, and search surfaces tied to restaurant store data.
  name: Sync (Local Listings)
- description: Outbound HMAC-signed webhooks for order lifecycle, loyalty, gift-card, and tender events.
  name: Webhooks for Order and Loyalty Events
- description: Dedicated sandbox issued through the Olo Developer Portal for partner certification and integration testing.
  name: Sandbox Environment
- description: Tiered (Standard, Gold, Platinum) partner program governing certification, co-marketing, and integration distribution.
  name: Olo Connect Partner Program
finops:
- has_sources: true
  method: generated
  name: Olo Finops
  primary_unit: ''
  service_category: Restaurant Commerce Platform
  slug: olo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/olo.png
integrations:
- description: Marketplace ordering via Rails and direct delivery via Dispatch.
  name: DoorDash
- description: Marketplace integration via Rails and Uber Direct via Dispatch.
  name: Uber Eats
- description: Marketplace order injection via Rails.
  name: Grubhub
- description: Order with Google integration and Sync local listings.
  name: Google
- description: POS interoperability for shared restaurant brands.
  name: Toast
- description: POS Interface and Omnivore-supported point-of-sale.
  name: NCR Aloha
- description: POS Interface and Omnivore-supported point-of-sale.
  name: PAR Brink
- description: POS Interface support for Simphony and SimphonyCloud.
  name: Oracle Micros Simphony
- description: POS Interface and Omnivore-supported point-of-sale.
  name: POSitouch
- description: Labor scheduling integration consuming Olo restaurant and order data.
  name: 7shifts
- description: SMS marketing activation driven by GDP audiences.
  name: Attentive
- description: Conversational messaging integration for marketing and order updates.
  name: Infobip
- description: Third-party loyalty engine integrated via Olo Loyalty.
  name: Punchh
- description: Loyalty and gift-card integration via Olo Loyalty.
  name: Paytronix
- description: Loyalty engine integration.
  name: Thanx
- description: Digital wallet acceptance via Olo Pay SDKs.
  name: Apple Pay
- description: Digital wallet acceptance via Olo Pay SDKs.
  name: Google Pay
json_schemas:
- name: Olo Promotions Account
  property_count: 4
  slug: olo-promotions-account
- name: Olo Promotions Request
  property_count: 20
  slug: olo-promotions-request
json_structures:
- name: Olo Promotions Structure
  property_count: 3
  slug: olo-promotions-structure
jsonld:
- class_count: 56
  name: Olo Context
  property_count: 0
  slug: olo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.olo.com over HTTP; 17 tools listed.
  name: Olo MCP Server
  slug: olo
modified: '2026-06-03'
name: Olo
nav: Providers
network: true
overview: 'Olo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Webhooks, Accounts API, Accruals API, and 12 more. Tagged areas include Food Service, Restaurant, Online Ordering, Delivery, and Point-of-Sale.


  The Olo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Olo''s developer surface includes authentication, developer portal, signup flow, documentation, support, engineering blog, code examples, and 58 more developer resources.'
plans:
- name: Olo Plans Pricing
  plan_count: 4
  slug: olo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Olo Rate Limits
  slug: olo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Olo — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: olo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Olo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: olo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Olo API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: olo-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Olo API Rules
  rule_count: 36
  severity_counts:
    error: 8
    hint: 0
    info: 10
    warn: 18
  slug: olo-spectral-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.58
  coverage:
    artifact_dirs: 43
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 75.3
    developer_ergonomics: 56.4
    discoverability: 61.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/olo/olo-2026-06-20T190700.png
security:
- kind: authentication
  name: Olo Authentication
  slug: olo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Olo Domain Security
  slug: olo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Olo Trust Center
  slug: olo-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 2
skills:
- name: olo-accrue-and-void
  slug: olo-accrue-and-void
  url: https://artifacts.apis.io/olo/skills/olo-accrue-and-void.md
- name: olo-promotions-redeem
  slug: olo-promotions-redeem
  url: https://artifacts.apis.io/olo/skills/olo-promotions-redeem.md
slug: olo
solutions:
- description: Ordering, Serve, Dispatch, Rails, Catering+, Loyalty, Order with Google, Switchboard, and Olo Network.
  name: Increase Orders
- description: Olo Pay, Host, and Sync to streamline payments, reservations, and local listings.
  name: Streamline Operations
- description: Marketing, GDP, Sentiment, and Olo Accounts for unified, personalized guest journeys.
  name: Improve Guest Experiences
tags:
- Food Service
- Restaurant
- Online Ordering
- Delivery
- Point-of-Sale
- Hospitality
- Payments
- Loyalty
- Marketing
use_cases:
- description: Power web, app, kiosk, and voice ordering for chains like Five Guys, P.F. Chang's, Portillo's, and First Watch.
  name: Branded Direct Ordering for Enterprise Restaurant Chains
- description: Inject DoorDash, Uber Eats, and Grubhub orders into the restaurant POS via Rails without manual tablet workflows.
  name: Marketplace Order Injection
- description: Dispatch routes direct-delivery orders to DSPs without operators running their own fleet.
  name: Restaurant-Operated Direct Delivery
- description: Loyalty, payroll, KDS, and analytics vendors integrate against Omnivore once and reach 12+ POS systems.
  name: POS Partner Integrations via Omnivore
- description: Tie accrual / redemption directly to checkout via Olo Loyalty and webhooks.
  name: Loyalty and Gift Card Programs
- description: Build first-party audiences in GDP and activate them through Olo Marketing, Attentive SMS, and email ESPs.
  name: Guest Data Activation
- description: Manage catering capacity, lead times, and corporate accounts with Catering+ on top of Ordering API.
  name: Catering and Large-Order Channels
- description: Olo Network distributes ordering capabilities into voice, super-app, and AI assistant surfaces.
  name: Voice and AI Assistant Order Channels
- description: Run host stand, waitlist, and reservation flows via Olo Host while feeding the same guest profile.
  name: Reservations and Hospitality
- description: Aggregate sentiment signals and trigger automated recovery workflows after negative experiences.
  name: Reputation and Guest Recovery
website: https://www.olo.com/
---
