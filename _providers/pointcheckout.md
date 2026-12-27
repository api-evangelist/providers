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
    agentic_access: false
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
    pagination_ratio: paginated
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
  score: 35.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.paymennt.com/mer/v2.0/
  baseurl_source: declared
  description: API endpoints for branch management.
  name: PointCheckout Branches API
  phrasing_intents:
  - id: get-branch-by-id
    intent: Get a branch
    question: What currency and details does a specific branch use?
  - id: get-branches
    intent: List branches
    question: Which branches does my merchant have?
  - id: create-branch
    intent: Create a branch
    question: How do I open a new branch for a currency?
  - id: disable-branch
    intent: Disable a branch
    question: How do I close a branch?
  - id: enable-branch
    intent: Enable a branch
    question: How do I reopen a disabled branch?
  phrasing_ops: 5
  slug: pointcheckout-branches-api
- baseURL: https://api.paymennt.com/mer/v2.0/
  baseurl_source: declared
  description: API endpoints for checkout management.
  name: PointCheckout Checkout API
  phrasing_intents:
  - id: create-web-checkout
    intent: Create a web checkout
    question: How do I create a web checkout for a customer's order?
  - id: create-link-checkout
    intent: Create a payment link checkout
    question: Can I send a payment link to a customer by email or SMS?
  - id: create-qr-checkout
    intent: Create a QR checkout
    question: Can I generate a QR code for a customer to pay at a point-of-sale terminal?
  - id: create-mobile-checkout
    intent: Create a mobile checkout
    question: How do I create a mobile checkout for a customer's order?
  - id: search-checkouts
    intent: Search checkouts
    question: Which checkouts were created for a particular customer email?
  - id: get-checkout
    intent: Get a checkout
    question: What are the details of a specific checkout?
  - id: cancel-checkout
    intent: Cancel a pending checkout
    question: Can I cancel a checkout that hasn't been paid yet?
  - id: refund-checkout
    intent: Refund a checkout
    question: How do I refund a customer's payment on a checkout?
  phrasing_ops: 8
  slug: pointcheckout-checkout-api
- baseURL: https://api.paymennt.com/mer/v2.0/
  baseurl_source: declared
  description: API endpoints for Customer subscription management.
  name: PointCheckout Customer subscription API
  phrasing_intents:
  - id: search-subscriptions
    intent: Search subscriptions
    question: Which recurring subscriptions are active or paused for a customer?
  - id: create-subscription
    intent: Create a recurring subscription
    question: How do I set up a recurring subscription for a customer?
  - id: get-subscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: pause-subscription
    intent: Pause a subscription
    question: How do I pause a customer's recurring subscription?
  - id: resume-subscription
    intent: Resume a subscription
    question: How do I restart a paused subscription?
  - id: get-subscription-payments
    intent: List a subscription's payments
    question: What payments has a subscription made?
  phrasing_ops: 6
  slug: pointcheckout-customer-subscription-api
- baseURL: https://api.paymennt.com/mer/v2.0/
  baseurl_source: declared
  description: API endpoints for webhook management.
  name: PointCheckout Webhooks API
  phrasing_intents:
  - id: get-webhook-by-id
    intent: Get a webhook
    question: How do I look up one webhook by its ID?
  - id: list-webhooks
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: create-webhook
    intent: Create a webhook
    question: How do I register a new webhook endpoint?
  - id: test-webhook
    intent: Send a test call to a webhook
    question: Can I check that my webhook endpoint is reachable?
  - id: disable-webhook
    intent: Disable a webhook
    question: How do I pause a webhook without deleting it?
  - id: enable-webhook
    intent: Enable a webhook
    question: How do I turn a disabled webhook back on?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 7
  slug: pointcheckout-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: Pointcheckout Webhooks
  slug: pointcheckout-webhooks
collections:
- collection_type: open
  name: Merchant Branches API
  slug: open-pointcheckout-branches-api
- collection_type: open
  name: Merchant Branches Checkout API
  slug: open-pointcheckout-checkout-api
- collection_type: open
  name: Merchant Branches Customer subscription API
  slug: open-pointcheckout-customer-subscription-api
- collection_type: open
  name: Merchant Branches Webhooks API
  slug: open-pointcheckout-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/pointcheckout/capabilities/pointcheckout-capability-edges.yml
  title: PointCheckout Business Capability Map
  type: CapabilityMap
  url: capabilities/pointcheckout-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pointcheckout/overlays/pointcheckout-merchant-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pointcheckout-merchant-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/pointcheckout/security/pointcheckout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointcheckout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pointcheckout/security/pointcheckout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pointcheckout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pointcheckout/security/pointcheckout-trust-center.yml
  title: ''
  type: Compliance
  url: security/pointcheckout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pointcheckout/authentication/pointcheckout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pointcheckout-authentication.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/conventions/pointcheckout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pointcheckout-conventions.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/errors/pointcheckout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pointcheckout-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/lifecycle/pointcheckout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pointcheckout-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/conformance/pointcheckout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pointcheckout-conformance.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/data-model/pointcheckout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pointcheckout-data-model.yml
- group: start
  href: https://artifacts.apis.io/pointcheckout/sandbox/pointcheckout-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pointcheckout-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pointcheckout/asyncapi/pointcheckout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pointcheckout-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pointcheckout/mcp/pointcheckout-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pointcheckout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pointcheckout/llms/pointcheckout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointcheckout-llms.txt
- group: build
  href: https://artifacts.apis.io/pointcheckout/packages/pointcheckout-packages.yml
  title: ''
  type: Packages
  url: packages/pointcheckout-packages.yml
- group: build
  href: https://artifacts.apis.io/pointcheckout/packages/pointcheckout-packages.yml
  title: ''
  type: SDKs
  url: packages/pointcheckout-packages.yml
- group: agent
  href: https://artifacts.apis.io/pointcheckout/well-known/pointcheckout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pointcheckout-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pointcheckout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pointcheckout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pointcheckout.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pointcheckout.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pointcheckout.com/docs/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.pointcheckout.com/developer
- group: operate
  title: ''
  type: Support
  url: https://www.pointcheckout.com/en/home/contact
- group: company
  title: ''
  type: Blog
  url: https://www.pointcheckout.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pointcheckout
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pointcheckout.com/legal/merchant/merchant-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pointcheckout.com/legal/privacy/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://pointcheckout.com
- group: commercial
  href: https://artifacts.apis.io/pointcheckout/terms/pointcheckout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pointcheckout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pointcheckout/privacy/pointcheckout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pointcheckout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pointcheckout/compliance/pointcheckout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pointcheckout-compliance.yml
- group: other
  href: https://artifacts.apis.io/pointcheckout/eligibility/pointcheckout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pointcheckout-eligibility.yml
created: '2026-07-17'
description: PointCheckout is a MENA-region payments and rewards platform, backed by 500 Global, that lets shoppers pay online with reward points and miles and lets merchants accept card and rewards payments. Its developer-facing Merchant API (powered by paymennt.com) exposes hosted web, payment-link, QR, and mobile checkouts, recurring subscriptions, merchant branches, and HMAC-signed webhooks. The API is RESTful JSON, versioned in the URI path (v2.0), secured with an API key and secret header pair, and ships with a separate test environment plus iOS/Android SDKs and e-commerce plugins for Magento 2, WooCommerce, OpenCart, and Shopify.
image: https://docs.pointcheckout.com/img/logo.svg
layout: provider
modified: '2026-07-20'
name: PointCheckout
nav: Providers
network: true
overview: 'PointCheckout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Branches API, Checkout API, Customer subscription API, and 1 more. Tagged areas include Company, Payments, Checkout, Subscription, and Rewards.


  The PointCheckout catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PointCheckout''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, quickstart, support, and 27 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: PointCheckout API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: pointcheckout-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 19.5
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.46
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 55.8
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 50.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pointcheckout/pointcheckout-2026-08-17T081313.png
security:
- kind: authentication
  name: PointCheckout Authentication
  slug: pointcheckout-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: PointCheckout Domain Security
  slug: pointcheckout-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: PointCheckout Trust Center
  slug: pointcheckout-trust-center
  summary_line: PCI DSS
skill_count: 2
skills:
- name: Accept a payment with PointCheckout
  slug: pointcheckout-accept-payment
  url: https://artifacts.apis.io/pointcheckout/skills/pointcheckout-accept-payment.md
- name: Manage recurring subscriptions with PointCheckout
  slug: pointcheckout-manage-subscriptions
  url: https://artifacts.apis.io/pointcheckout/skills/pointcheckout-manage-subscriptions.md
slug: pointcheckout
tags:
- Company
- Payments
- Checkout
- Subscription
- Rewards
- Loyalty
- Webhook
- MENA
- E-Commerce
website: https://pointcheckout.com
---
