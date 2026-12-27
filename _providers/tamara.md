---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Tamara Agentic Access
  operation_count: 9
  slug: tamara-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 3
apis:
- baseURL: https://api.tamara.co
  baseurl_source: declared
  description: The Captures API from Tamara — 1 operation(s) for captures.
  name: Tamara Captures API
  phrasing_intents:
  - id: captureOrder
    intent: Capture an authorized order
    question: How do I capture an authorized order after shipping the items?
  phrasing_ops: 1
  slug: tamara-captures-api
- baseURL: https://partner-api.tamara.co
  baseurl_source: contract
  description: The Channel Partner Webhooks API from Tamara — 2 operation(s) for channel partner webhooks.
  name: Tamara Channel Partner Webhooks API
  phrasing_intents:
  - id: registerChannelPartnerWebhook
    intent: Register a webhook for onboarding status
    question: How do I get notified when a merchant's onboarding status changes?
  - id: listChannelPartnerWebhooks
    intent: List registered onboarding webhooks
    question: Which webhook URLs are registered for onboarding status?
  phrasing_ops: 2
  slug: tamara-channel-partner-webhooks-api
- baseURL: https://api.tamara.co
  baseurl_source: declared
  description: Create and manage hosted-checkout sessions.
  name: Tamara Checkout Sessions API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Start a BNPL or Pay-Now checkout session
    question: How do I send a shopper's order to Tamara to get a hosted Buy Now Pay Later checkout URL?
  phrasing_ops: 1
  slug: tamara-checkout-sessions-api
- baseURL: https://partner-api.tamara.co
  baseurl_source: contract
  description: The Merchant API Keys API from Tamara — 1 operation(s) for merchant api keys.
  name: Tamara Merchant API Keys API
  phrasing_intents:
  - id: retrieveMerchantApiKeys
    intent: Get a merchant's API keys
    question: How do I get the API, public and notification keys for a merchant I onboarded?
  phrasing_ops: 1
  slug: tamara-merchant-api-keys-api
- baseURL: https://partner-api.tamara.co
  baseurl_source: contract
  description: The Merchant Onboarding API from Tamara — 2 operation(s) for merchant onboarding.
  name: Tamara Merchant Onboarding API
  phrasing_intents:
  - id: createMerchantOnboarding
    intent: Onboard a merchant for automated verification
    question: How do I submit a merchant's KYB details to start automated onboarding?
  - id: retrieveMerchantOnboarding
    intent: Check a merchant's onboarding status
    question: Has a merchant's onboarding been approved yet?
  phrasing_ops: 2
  slug: tamara-merchant-onboarding-api
- baseURL: https://api.tamara.co
  baseurl_source: declared
  description: The Refunds API from Tamara — 2 operation(s) for refunds.
  name: Tamara Refunds API
  phrasing_intents:
  - id: simplifiedRefund
    intent: Refund an order in one call
    question: Can I refund an entire order without listing each capture?
  - id: refund
    intent: Refund captures on an order
    question: How do I refund specific captures on an order?
  phrasing_ops: 2
  slug: tamara-refunds-api
arazzos:
- description: Inspect an order, authorise it when approved, then capture funds on fulfilment.
  name: Tamara Authorise and Capture Order
  slug: tamara-authorise-and-capture-order-workflow
- description: Run the full post-checkout money lifecycle — authorise, capture, then refund.
  name: Tamara Authorise, Capture and Refund Order
  slug: tamara-authorise-capture-refund-order-workflow
- description: Capture an authorised order, then refund against the returned capture id.
  name: Tamara Capture and Legacy Refund
  slug: tamara-capture-and-legacy-refund-workflow
- description: Capture funds against an authorised order, then issue a simplified refund.
  name: Tamara Capture and Refund Order
  slug: tamara-capture-and-refund-order-workflow
- description: Create a checkout session, poll the resulting order, and authorise it once approved.
  name: Tamara Create and Authorise Order
  slug: tamara-create-and-authorise-order-workflow
- description: Check pre-checkout eligibility, then create a checkout session only when eligible.
  name: Tamara Eligibility-Gated Checkout
  slug: tamara-eligibility-gated-checkout-workflow
- description: Create a checkout session, confirm approval, authorise, and capture in one flow.
  name: Tamara Full BNPL Lifecycle
  slug: tamara-full-bnpl-lifecycle-workflow
- description: Read an order's status and cancel it only when it is still cancellable.
  name: Tamara Order Status Cancel
  slug: tamara-order-status-cancel-workflow
- description: Read an order's status and refund it only when funds have been captured.
  name: Tamara Order Status Refund
  slug: tamara-order-status-refund-workflow
artifact_total: 58
collections:
- collection_type: postman
  name: Tamara Channel Partners API
  slug: postman-tamara-channel-partners-api
- collection_type: postman
  name: Tamara Checkout API
  slug: postman-tamara-checkout-api
- collection_type: postman
  name: Tamara Disputes API
  slug: postman-tamara-disputes-api
- collection_type: postman
  name: Tamara Pre-Checkout Eligibility API
  slug: postman-tamara-eligibility-api
- collection_type: postman
  name: Tamara In-Store Checkout API
  slug: postman-tamara-in-store-checkout-api
- collection_type: postman
  name: Tamara Orders API
  slug: postman-tamara-orders-api
- collection_type: postman
  name: Tamara Payments API
  slug: postman-tamara-payments-api
- collection_type: postman
  name: Tamara Webhooks API
  slug: postman-tamara-webhooks-api
- collection_type: open
  name: Tamara Channel Partners Captures API
  slug: open-tamara-captures-api
- collection_type: open
  name: Tamara Channel Partners Captures Channel Partner Webhooks API
  slug: open-tamara-channel-partner-webhooks-api
- collection_type: open
  name: Tamara Channel Partners API
  slug: open-tamara-channel-partners-api
- collection_type: open
  name: Tamara Checkout API
  slug: open-tamara-checkout-api
- collection_type: open
  name: Tamara Channel Partners Captures Checkout Sessions API
  slug: open-tamara-checkout-sessions-api
- collection_type: open
  name: Tamara Channel Partners Captures Disputes API
  slug: open-tamara-disputes-api
- collection_type: open
  name: Tamara Channel Partners Captures Eligibility API
  slug: open-tamara-eligibility-api
- collection_type: open
  name: Tamara Channel Partners Captures In-Store Checkout API
  slug: open-tamara-in-store-checkout-api
- collection_type: open
  name: Tamara Channel Partners Captures Merchant API Keys API
  slug: open-tamara-merchant-api-keys-api
- collection_type: open
  name: Tamara Channel Partners Captures Merchant Onboarding API
  slug: open-tamara-merchant-onboarding-api
- collection_type: open
  name: Tamara Channel Partners Captures Orders API
  slug: open-tamara-orders-api
- collection_type: open
  name: Tamara Payments API
  slug: open-tamara-payments-api
- collection_type: open
  name: Tamara Channel Partners Captures Refunds API
  slug: open-tamara-refunds-api
- collection_type: open
  name: Tamara Channel Partners Captures Webhooks API
  slug: open-tamara-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/tamara/capabilities/tamara-capability-edges.yml
  title: Tamara Business Capability Map
  type: CapabilityMap
  url: capabilities/tamara-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tamara.co/
- group: agent
  href: https://artifacts.apis.io/tamara/agentic-access/tamara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tamara-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tamara/security/tamara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamara-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tamara/authentication/tamara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tamara-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tamara/overview
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-authorise-and-capture-order-workflow.yml
  title: Tamara Authorise and Capture Order
  type: Arazzo
  url: arazzo/tamara-authorise-and-capture-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-authorise-capture-refund-order-workflow.yml
  title: Tamara Authorise, Capture and Refund Order
  type: Arazzo
  url: arazzo/tamara-authorise-capture-refund-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-capture-and-legacy-refund-workflow.yml
  title: Tamara Capture and Legacy Refund
  type: Arazzo
  url: arazzo/tamara-capture-and-legacy-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-capture-and-refund-order-workflow.yml
  title: Tamara Capture and Refund Order
  type: Arazzo
  url: arazzo/tamara-capture-and-refund-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-create-and-authorise-order-workflow.yml
  title: Tamara Create and Authorise Order
  type: Arazzo
  url: arazzo/tamara-create-and-authorise-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-eligibility-gated-checkout-workflow.yml
  title: Tamara Eligibility-Gated Checkout
  type: Arazzo
  url: arazzo/tamara-eligibility-gated-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-full-bnpl-lifecycle-workflow.yml
  title: Tamara Full BNPL Lifecycle
  type: Arazzo
  url: arazzo/tamara-full-bnpl-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-order-status-cancel-workflow.yml
  title: Tamara Order Status Cancel
  type: Arazzo
  url: arazzo/tamara-order-status-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/tamara/arazzo/tamara-order-status-refund-workflow.yml
  title: Tamara Order Status Refund
  type: Arazzo
  url: arazzo/tamara-order-status-refund-workflow.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tamara.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tamara.co/reference/tamara-api-reference-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tamara.co/docs/direct-quick-start-guide
- group: operate
  title: ''
  type: Status
  url: https://status.tamara.co/
- group: operate
  title: ''
  type: Support
  url: https://docs.tamara.co/
- group: start
  title: ''
  type: Signup
  url: https://partners.tamara.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tamara.co/en-SA/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tamara.co/en-SA/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tamara.co/en-SA/business
- group: company
  title: ''
  type: Blog
  url: https://tamara.co/en-SA/blog
- group: operate
  title: ''
  type: ContactForm
  url: https://tamara.co/en-SA/contact-us
- group: build
  title: ''
  type: Github
  url: https://github.com/Tamara-Technology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tamara-co
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TamaraTech
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tamara/
- group: commercial
  href: https://artifacts.apis.io/tamara/plans/tamara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tamara-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tamara/rate-limits/tamara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tamara-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tamara/finops/tamara-finops.yml
  title: ''
  type: FinOps
  url: finops/tamara-finops.yml
- group: design
  href: https://artifacts.apis.io/tamara/json-ld/tamara-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tamara-context.jsonld
- group: design
  href: https://artifacts.apis.io/tamara/vocabulary/tamara-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tamara-vocabulary.yml
- group: build
  title: Tamara PHP SDK
  type: SDKs
  url: https://github.com/Tamara-Technology/php-sdk
- group: build
  title: Tamara .NET SDK
  type: SDKs
  url: https://github.com/Tamara-Technology/dotnet-sdk
- group: build
  title: Tamara iOS SDK
  type: SDKs
  url: https://github.com/Tamara-Technology/ios-sdk
- group: build
  title: Tamara Android SDK
  type: SDKs
  url: https://github.com/Tamara-Technology/android-sdk
- group: build
  title: Tamara Flutter SDK Example
  type: SDKs
  url: https://github.com/Tamara-Technology/flutter-sdk-example
- group: build
  title: Tamara React Native SDK Example
  type: SDKs
  url: https://github.com/Tamara-Technology/react-sdk-example
- group: build
  title: Tamara Magento Extension
  type: Plugin
  url: https://github.com/Tamara-Technology/magento
- group: build
  title: Tamara WooCommerce Plugin
  type: Plugin
  url: https://github.com/Tamara-Technology/wp-plugin-tamara-checkout
- group: build
  title: Tamara OpenCart Extension
  type: Plugin
  url: https://github.com/Tamara-Technology/opencart
- group: build
  title: Tamara PrestaShop Module
  type: Plugin
  url: https://github.com/Tamara-Technology/prestashop
- group: build
  title: Tamara Salesforce Commerce Cloud Cartridge
  type: Plugin
  url: https://github.com/Tamara-Technology/salesforce
- group: build
  title: Tamara Shopify Extension
  type: Plugin
  url: https://tamara.co/en-sa/plugins/shopify
- group: build
  title: Salla
  type: Integrations
  url: https://docs.tamara.co/docs/salla
- group: build
  title: Amazon Payment Services
  type: Integrations
  url: https://docs.tamara.co/docs/amazon-payment-services
- group: build
  title: Checkout.com
  type: Integrations
  url: https://docs.tamara.co/docs/checkoutcom
- group: build
  title: PayTabs
  type: Integrations
  url: https://docs.tamara.co/docs/paytabs
- group: build
  title: CCAvenue
  type: Integrations
  url: https://docs.tamara.co/docs/cc-avenue
- group: build
  title: Qoyod
  type: Integrations
  url: https://docs.tamara.co/docs/qoyod
- group: build
  title: Osarah Pro
  type: Integrations
  url: https://docs.tamara.co/docs/osarah-pro
- group: build
  title: Shahbandr
  type: Integrations
  url: https://docs.tamara.co/docs/shahbandr
- group: build
  title: Techrar
  type: Integrations
  url: https://docs.tamara.co/docs/techrar
created: '2026-05-24'
description: Tamara is the Saudi Arabia–headquartered MENA shopping and Buy-Now-Pay-Later platform offering Shariah-compliant split-payment and Pay-Now solutions across Saudi Arabia, the United Arab Emirates, Kuwait, Bahrain, and Oman. Founded in 2020 and licensed by SAMA (Saudi Central Bank), Tamara provides merchants with a hosted-checkout Direct API, in-store SMS and QR payment links, mobile SDKs for iOS, Android, Flutter, and React Native, plug-and-play e-commerce extensions for Shopify, Magento, OpenCart, PrestaShop, Salesforce Commerce Cloud and WooCommerce, webhooks for order and dispute lifecycle events, and a Channel Partners onboarding API for payment service providers and platforms that white-label Tamara. The company became the first homegrown Saudi fintech unicorn in December 2023 after raising a US$340M Series C led by SNB Capital and Sanabil Investments and is backed by debt facilities from Goldman Sachs, Citi, and Apollo for its Shariah-compliant funding base.
examples:
- key_count: 2
  name: Tamara Authorise Order Example
  slug: tamara-authorise-order-example
- key_count: 2
  name: Tamara Capture Order Example
  slug: tamara-capture-order-example
- key_count: 2
  name: Tamara Create Checkout Session Example
  slug: tamara-create-checkout-session-example
- key_count: 2
  name: Tamara Pre Checkout Eligibility Example
  slug: tamara-pre-checkout-eligibility-example
- key_count: 2
  name: Tamara Register Webhook Example
  slug: tamara-register-webhook-example
- key_count: 2
  name: Tamara Simplified Refund Example
  slug: tamara-simplified-refund-example
finops:
- has_sources: true
  method: generated
  name: Tamara Finops
  primary_unit: ''
  service_category: Payments
  slug: tamara-finops
  template: false
image: https://tamara.co/favicon.ico
json_schemas:
- name: TamaraCapture
  property_count: 6
  slug: tamara-capture
- name: TamaraCheckoutSession
  property_count: 4
  slug: tamara-checkout-session
- name: TamaraDispute
  property_count: 9
  slug: tamara-dispute
- name: TamaraOrder
  property_count: 14
  slug: tamara-order
- name: TamaraRefund
  property_count: 8
  slug: tamara-refund
json_structures:
- name: Tamara Order Structure
  property_count: 8
  slug: tamara-order-structure
jsonld:
- class_count: 0
  name: Tamara Context
  property_count: 7
  slug: tamara-context
layout: provider
modified: '2026-05-24'
name: Tamara
nav: Providers
network: true
overview: 'Tamara publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Captures API, Channel Partner Webhooks API, Checkout Sessions API, and 3 more. Tagged areas include Buy Now Pay Later, Fintech, Payments, Checkout, and Shariah Compliant.


  The Tamara catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tamara''s developer surface includes authentication, documentation, API reference, getting-started guide, status page, support, signup flow, and 49 more developer resources.'
plans:
- name: Tamara Plans Pricing
  plan_count: 2
  slug: tamara-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Tamara Rate Limits
  slug: tamara-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tamara — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tamara-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Tamara API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: tamara-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 61.6
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tamara/tamara-2026-06-20T194914.png
security:
- kind: authentication
  name: Tamara Authentication
  slug: tamara-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tamara Domain Security
  slug: tamara-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tamara
tags:
- Buy Now Pay Later
- Fintech
- Payments
- Checkout
- Shariah Compliant
- MENA
- Saudi Arabia
- United Arab Emirates
- Installments
- Pay Later
- Merchant Services
- Order
- Refunds
- Capture
- Webhook
- Disputes
- Channel Partners
- E-Commerce
- Point-of-Sale
website: https://www.tamara.co/
---
