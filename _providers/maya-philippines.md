---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: PayMaya Philippines Inc. Agentic Access
  operation_count: 60
  slug: maya-philippines-agentic-access
  summary_line: 60 operations · 40 acting
api_count: 11
apis:
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: 'Cancel a pending transaction. ## Cancel Payment Status ```mermaid graph TD PENDING_TOKEN --> PAYMENT_CANCELLED PENDING_TOKEN --> PENDING_PAYMENT PENDING_PAYMENT --> PAYMENT_CANCELLED ``` ## Cancel Pay'
  name: PayMaya Philippines Inc. Cancel Payment API
  slug: maya-philippines-cancel-payment-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: '## Payment Flow ```mermaid sequenceDiagram Customer ->> Merchant: Initiate Payment Merchant -->> Customer: Get Payment Token Customer ->> Payment Gateway: Tokenize Card Payment Gateway --> Customer: R'
  name: PayMaya Philippines Inc. Capture Payments API
  slug: maya-philippines-capture-payments-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: 'Checkout is a full page redirect payment acceptance. The checkout page can host more than one payment method in just one API call. ## Payment Flow ```mermaid sequenceDiagram Customer ->> Merchant: Ini'
  name: PayMaya Philippines Inc. Checkout API
  slug: maya-philippines-checkout-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: Customer Payments store card information to a customer record. This allows the merchant to use the stored information to charge additional (e.g. recurring) payments without re-collecting card informat
  name: PayMaya Philippines Inc. Customer Payments API
  slug: maya-philippines-customer-payments-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: Merchant customizations on select UI components
  name: PayMaya Philippines Inc. Customizations API
  slug: maya-philippines-customizations-api
- baseURL: https://api.maya.ph
  baseurl_source: declared
  description: The Fund Transfer API from PayMaya Philippines Inc., for fund transfer.
  name: PayMaya Philippines Inc. Fund Transfer API
  slug: maya-philippines-fund-transfer-api
- baseURL: https://api.maya.ph
  baseurl_source: declared
  description: The Inquire Status API from PayMaya Philippines Inc., for inquire status.
  name: PayMaya Philippines Inc. Inquire Status API
  slug: maya-philippines-inquire-status-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: One-time Payment is a single payment execution using a Payment Token. > Card tokenization or card information collection MUST be client-side. Card information MUST NOT pass thru the merchant server un
  name: PayMaya Philippines Inc. One-time Payments API
  slug: maya-philippines-one-time-payments-api
- baseURL: https://pg.maya.ph/payments/v2
  baseurl_source: declared
  description: Create and execute payments, captures, refunds, and voids.
  name: PayMaya Philippines Inc. Payment API
  slug: maya-philippines-payment-api
- baseURL: https://pg.paymaya.com/p3
  baseurl_source: declared
  description: '## Transaction Models P3 supports 2 models for payment transactions: * **Purchase / Sale** * **Authorization + Capture** The following shows the differences in the lifecycle of a payment for both mode'
  name: PayMaya Philippines Inc. Payments and Authorizations API
  slug: maya-philippines-payments-and-authorizations-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: Set of APIs used to retrieve payment information.
  name: PayMaya Philippines Inc. Payments Info API
  slug: maya-philippines-payments-info-api
- baseURL: https://pg.maya.ph/accounts
  baseurl_source: declared
  description: The Public API from PayMaya Philippines Inc., for public.
  name: PayMaya Philippines Inc. Public API
  slug: maya-philippines-public-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: PayMaya QR payments initiated by third party integrators.
  name: PayMaya Philippines Inc. Scan QR Payments API
  slug: maya-philippines-scan-qr-payments-api
- baseURL: https://api.maya.ph
  baseurl_source: declared
  description: API endpoints to send remittance directly to your receiver's account.
  name: PayMaya Philippines Inc. Send Remittance Endpoints API
  slug: maya-philippines-send-remittance-endpoints-api
- baseURL: https://connect-sb-issuing.paymaya.com
  baseurl_source: declared
  description: The Token API from PayMaya Philippines Inc., for token.
  name: PayMaya Philippines Inc. Token API
  slug: maya-philippines-token-api
- baseURL: https://pg.paymaya.com/p3
  baseurl_source: declared
  description: 'Use these calls to check results of transactions that the client submitted to P3 for processing. ## Reference Numbers in Parameters Reference Numbers in parameters (`{refNo}`) can be any of the follow'
  name: PayMaya Philippines Inc. Transaction Retrieval API
  slug: maya-philippines-transaction-retrieval-api
- baseURL: https://pg.maya.ph/accounts
  baseurl_source: declared
  description: Transfer Controller
  name: PayMaya Philippines Inc. Transfer Controller API
  slug: maya-philippines-transfer-controller-api
- baseURL: https://pg.paymaya.com/p3
  baseurl_source: declared
  description: Use these calls to perform miscellaneous utility functions within P3's scope.
  name: PayMaya Philippines Inc. Utilities API
  slug: maya-philippines-utilities-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: PayMaya e-wallet payments.
  name: PayMaya Philippines Inc. Wallet Payments API
  slug: maya-philippines-wallet-payments-api
- baseURL: https://pg.maya.ph/accounts
  baseurl_source: declared
  description: Terminal activity data ready webhook notifications sent by Maya to the merchant endpoint.
  name: PayMaya Philippines Inc. Webhook API
  slug: maya-philippines-webhook-api
- baseURL: https://pg.paymaya.com
  baseurl_source: declared
  description: Usage of webhooks for payments.
  name: PayMaya Philippines Inc. Webhooks API
  slug: maya-philippines-webhooks-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/maya-philippines/agentic-access/maya-philippines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maya-philippines-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/maya-philippines/plans/maya-philippines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maya-philippines-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/rules/maya-philippines-rules.yml
  title: ''
  type: Spectral
  url: rules/maya-philippines-rules.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/json-ld/maya-philippines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maya-philippines-context.jsonld
- group: design
  href: https://artifacts.apis.io/maya-philippines/vocabulary/maya-philippines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maya-philippines-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maya-philippines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/data-model/maya-philippines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maya-philippines-data-model.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/conventions/maya-philippines-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maya-philippines-conventions.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/conventions/maya-philippines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maya-philippines-conventions.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/errors/maya-philippines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maya-philippines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maya-philippines/conformance/maya-philippines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maya-philippines-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maya-philippines/well-known/maya-philippines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maya-philippines-well-known.yml
- group: other
  href: https://artifacts.apis.io/maya-philippines/hosts/maya-philippines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maya-philippines-hosts.yml
- group: other
  href: https://artifacts.apis.io/maya-philippines/vendors/maya-philippines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maya-philippines-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maya.ph/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.maya.ph/s/
- group: start
  title: ''
  type: SignUp
  url: https://www.maya.ph/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maya.ph/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maya.ph/business/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.maya.ph/stories/tag/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.maya.ph/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.maya.ph/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.maya.ph/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.maya.ph/
- group: auth
  href: https://artifacts.apis.io/maya-philippines/scopes/maya-philippines-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maya-philippines-scopes.yml
- group: auth
  href: https://artifacts.apis.io/maya-philippines/authentication/maya-philippines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maya-philippines-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maya-philippines/security/maya-philippines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maya-philippines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maya.ph/
created: '2026-12-15'
description: PayMaya Philippines Inc. operates as a leading digital bank in the Philippines, offering an e‑wallet, high‑interest savings accounts, instant loans, and a cashback credit card. The platform enables QR‑code payments, peer‑to‑peer transfers, and bill payments through its mobile app, aiming to provide secure, convenient financial services to consumers and businesses across the country.
image: https://www.maya.ph/hubfs/Maya/social-media/MAYA.jpg
json_schemas:
- name: AccountLinkResponse
  property_count: 9
  slug: maya-philippines-account-link-response
- name: CreateAccountLinkRequest
  property_count: 5
  slug: maya-philippines-create-account-link-request
- name: ResponseResult
  property_count: 0
  slug: maya-philippines-response-result
jsonld:
- class_count: 120
  name: Maya Philippines Context
  property_count: 201
  slug: maya-philippines-context
layout: provider
modified: '2026-12-15'
name: PayMaya Philippines Inc.
nav: Providers
network: true
overview: 'PayMaya Philippines Inc. publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Cancel Payment API, Capture Payments API, Checkout API, and 18 more. Tagged areas include Digital Banking, Digital Wallet, Payments, Philippines, and Fintech.


  The PayMaya Philippines Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayMaya Philippines Inc.''s developer surface includes support, signup flow, pricing, changelog, engineering blog, API reference, documentation, and 21 more developer resources.'
plans:
- name: PayMaya Philippines Inc. Plans Pricing
  plan_count: 6
  slug: maya-philippines-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: PayMaya Philippines Inc. API Rules
  rule_count: 67
  severity_counts:
    error: 39
    hint: 0
    info: 12
    warn: 16
  slug: maya-philippines-rules
scopes:
- name: PayMaya Philippines Inc. Scopes
  scope_count: 5
  slug: maya-philippines-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 19.5
      score: 31.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PayMaya Philippines Inc. Authentication
  slug: maya-philippines-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: PayMaya Philippines Inc. Domain Security
  slug: maya-philippines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: maya-philippines-create-customer-payment
  slug: maya-philippines-create-customer-payment
  url: https://artifacts.apis.io/maya-philippines/skills/maya-philippines-create-customer-payment.md
- name: maya-philippines-payments-and-authorizations-authorize-captu
  slug: maya-philippines-payments-and-authorizations-authorize-captu
  url: https://artifacts.apis.io/maya-philippines/skills/maya-philippines-payments-and-authorizations-authorize-captu.md
- name: maya-philippines-send-remittance
  slug: maya-philippines-send-remittance
  url: https://artifacts.apis.io/maya-philippines/skills/maya-philippines-send-remittance.md
- name: maya-philippines-wallet-payments
  slug: maya-philippines-wallet-payments
  url: https://artifacts.apis.io/maya-philippines/skills/maya-philippines-wallet-payments.md
slug: maya-philippines
tags:
- Digital Banking
- Digital Wallet
- Payments
- Philippines
- Fintech
website: https://www.maya.ph/
---
