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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://authservices.satispay.com/g_business/v1
  baseurl_source: declared
  description: The Authentication Keys API from Satispay — 1 operation(s) for authentication keys.
  name: Satispay Authentication Keys API
  phrasing_intents:
  - id: keyid
    intent: Get the KeyId for the device
    question: How do I get the KeyId for my device to authenticate the Satispay APIs?
  phrasing_ops: 1
  slug: satispay-authentication-keys-api
- baseURL: https://authservices.satispay.com
  baseurl_source: contract
  description: The G Business API from Satispay — 13 operation(s) for g business.
  name: Satispay G Business API
  phrasing_intents:
  - id: retrive-consumer
    intent: Look up a customer by phone number
    question: How do I get a customer's UID from their phone number?
  - id: retrieve-daily-closure
    intent: Get a shop's daily closure
    question: How do I pull the daily closure for a shop on a given date?
  - id: retrieve-shop-profile
    intent: Get my shop's profile
    question: Which Satispay shop details are tied to my G Business credentials?
  - id: create-authorization
    intent: Request a pre-authorized payment token
    question: How do I request a pre-authorized token for a customer?
  - id: get-authorization
    intent: Get a pre-authorized payment token
    question: How do I check the status of a pre-authorized token?
  - id: update-authorization
    intent: Cancel or bind a pre-authorized token
    question: How do I cancel a pre-authorized token?
  - id: create-mqtt-certificates
    intent: Create MQTT certificates for a shop device
    question: How do I get a PEM certificate and private key for a shop's MQTT device?
  - id: open-session
    intent: Open a session from a fund lock
    question: How do I open a session using a fund lock?
  phrasing_ops: 14
  slug: satispay-g-business-api
- baseURL: https://authservices.satispay.com/g_business/v1
  baseurl_source: declared
  description: The Payments API from Satispay — 6 operation(s) for payments.
  name: Satispay Payments API
  phrasing_intents:
  - id: create-a-payment
    intent: Create a payment
    question: How do I charge a customer's Satispay wallet?
  - id: get-list-of-payments
    intent: List shop payments
    question: Which payments has my shop received?
  - id: get-the-details-of-a-payment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: update-a-payment
    intent: Accept or cancel a payment
    question: How do I accept a pending payment?
  - id: mv-create-payment
    intent: Create a meal voucher payment
    question: How do I create a payment for meal vouchers?
  - id: mv-get-payment-details
    intent: Get a meal voucher payment
    question: What is the status of a meal voucher payment?
  - id: mv-update-payment
    intent: Accept or cancel a meal voucher payment
    question: How do I accept a pending meal voucher payment?
  - id: fringe-create-payment
    intent: Create a fringe benefit payment
    question: How do I create a payment for fringe benefits?
  phrasing_ops: 10
  slug: satispay-payments-api
- baseURL: https://authservices.satispay.com/g_business/v1
  baseurl_source: declared
  description: The Reports API from Satispay — 1 operation(s) for reports.
  name: Satispay Reports API
  phrasing_intents:
  - id: create-new-report
    intent: Request a payment fee report
    question: How do I get a CSV or XLS report of the fees collected on my payments?
  phrasing_ops: 1
  slug: satispay-reports-api
- baseURL: https://authservices.satispay.com/g_business/v1
  baseurl_source: declared
  description: The Wally Services API from Satispay — 1 operation(s) for wally services.
  name: Satispay Wally Services API
  phrasing_intents:
  - id: testinput
    intent: Test Wally authentication
    question: How do I test that my Wally signature is correct?
  phrasing_ops: 1
  slug: satispay-wally-services-api
artifact_total: 19
asyncapis:
- description: ''
  name: Satispay Webhooks
  slug: satispay-webhooks
common:
- group: other
  href: https://artifacts.apis.io/satispay/capabilities/satispay-capability-edges.yml
  title: Satispay Business Capability Map
  type: CapabilityMap
  url: capabilities/satispay-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/satispay/security/satispay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/satispay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satispay/security/satispay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satispay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/satispay/authentication/satispay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satispay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.satispay.com/it-it/business
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.satispay.com/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://developers.satispay.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.satispay.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.satispay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.satispay.com/en/business
- group: company
  title: ''
  type: Blog
  url: https://www.satispay.com/it-it/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satispay
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.satispay.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.satispay.com/it-it/business/costi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.satispay.com/it-it/legal-hub/condizioni-generali/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.satispay.com/it-it/legal-hub/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.satispay.com/changelog
- group: build
  href: https://artifacts.apis.io/satispay/packages/satispay-packages.yml
  title: ''
  type: Packages
  url: packages/satispay-packages.yml
- group: build
  href: https://artifacts.apis.io/satispay/packages/satispay-packages.yml
  title: ''
  type: SDKs
  url: packages/satispay-packages.yml
- group: agent
  href: https://artifacts.apis.io/satispay/well-known/satispay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satispay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/satispay/well-known/satispay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satispay-security.txt
- group: auth
  href: https://artifacts.apis.io/satispay/security/satispay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/satispay-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/satispay/mcp/satispay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/satispay-mcp.yml
- group: build
  href: https://artifacts.apis.io/satispay/mcp/satispay-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/satispay-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/satispay/llms/satispay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satispay-llms.txt
- group: design
  href: https://artifacts.apis.io/satispay/conformance/satispay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/satispay-conformance.yml
- group: design
  href: https://artifacts.apis.io/satispay/errors/satispay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/satispay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/satispay/lifecycle/satispay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/satispay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/satispay/conventions/satispay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/satispay-conventions.yml
- group: design
  href: https://artifacts.apis.io/satispay/conventions/satispay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/satispay-conventions.yml
- group: start
  href: https://artifacts.apis.io/satispay/sandbox/satispay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/satispay-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/satispay/changelog/satispay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/satispay-changelog.yml
- group: design
  href: https://artifacts.apis.io/satispay/components/satispay-components.yml
  title: ''
  type: Components
  url: components/satispay-components.yml
- group: design
  href: https://artifacts.apis.io/satispay/data-model/satispay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/satispay-data-model.yml
- group: design
  href: https://artifacts.apis.io/satispay/asyncapi/satispay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/satispay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/satispay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/satispay/plans/satispay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/satispay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/satispay/rate-limits/satispay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/satispay-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/satispay/overlays/satispay-gbusiness-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/satispay-gbusiness-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/satispay/overlays/satispay-production-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/satispay-production-overlay.yaml
- group: other
  href: https://artifacts.apis.io/satispay/overlays/satispay-sandbox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/satispay-sandbox-overlay.yaml
created: '2026-08-26'
description: Satispay is an Italian mobile payment network and e-money institution, founded in 2013 and headquartered in Milan, that lets consumers pay merchants directly from a bank account without card rails. For developers it publishes the Satispay GBusiness API — an HTTPS/JSON payments API served from authservices.satispay.com with a staging twin at staging.authservices.satispay.com — covering one-off payments (QR match-code, phone match-user, HOTP), automatic/pre-authorized recurring payments, funds lock, refunds, consumer lookup, shop profile, MQTT certificates for in-store devices, checkout sessions, daily closures and transaction reports. Authentication is RSA request signing following the "Signing HTTP Messages" (Cavage) draft rather than OAuth, POSTs accept an Idempotency-Key header, and payment status changes are delivered to a merchant callback_url. Satispay also ships first-party e-commerce plugins (Shopify, Shopware, WooCommerce, PrestaShop, Magento 2), a PHP SDK, and in-store
  Java and Swift SDKs.
finops:
- has_sources: true
  method: derived
  name: Satispay Finops
  primary_unit: transazione
  service_category: ''
  slug: satispay-finops
  template: false
image: https://www.satispay.com/favicon.ico
layout: provider
modified: '2026-08-26'
name: Satispay
nav: Providers
network: true
overview: 'Satispay publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication Keys API, G Business API, Payments API, and 2 more. Tagged areas include Payments, Mobile Payments, Fintech, E-Money, and E-Commerce.


  The Satispay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Satispay''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Satispay Plans Pricing
  plan_count: 8
  slug: satispay-plans-pricing
- name: Satispay Price Estimates
  plan_count: 0
  slug: satispay-price-estimates
random_paper: 38
rate_limits:
- limit_count: 0
  name: Satispay Rate Limits
  slug: satispay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Satispay API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 5
  slug: satispay-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 19.5
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.64
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 54.9
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/satispay/satispay-2026-09-02T154428.png
security:
- kind: authentication
  name: Satispay Authentication
  slug: satispay-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Satispay Domain Security
  slug: satispay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Satispay Vulnerability Disclosure
  slug: satispay-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: satispay-accept-ecommerce-payment
  slug: satispay-accept-ecommerce-payment
  url: https://artifacts.apis.io/satispay/skills/satispay-accept-ecommerce-payment.md
- name: satispay-authenticate-and-sign
  slug: satispay-authenticate-and-sign
  url: https://artifacts.apis.io/satispay/skills/satispay-authenticate-and-sign.md
- name: satispay-recurring-payments
  slug: satispay-recurring-payments
  url: https://artifacts.apis.io/satispay/skills/satispay-recurring-payments.md
- name: satispay-refund-a-payment
  slug: satispay-refund-a-payment
  url: https://artifacts.apis.io/satispay/skills/satispay-refund-a-payment.md
- name: satispay-reporting-and-reconciliation
  slug: satispay-reporting-and-reconciliation
  url: https://artifacts.apis.io/satispay/skills/satispay-reporting-and-reconciliation.md
slug: satispay
tags:
- Payments
- Mobile Payments
- Fintech
- E-Money
- E-Commerce
- Italy
- Europe
- Merchant Services
- Recurring Payments
- Refunds
- Meal Vouchers
- Company
website: https://www.satispay.com/it-it/business
---
