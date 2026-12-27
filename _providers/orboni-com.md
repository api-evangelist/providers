---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Orboni Agentic Access
  operation_count: 18
  slug: orboni-com-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: 'A checkout session is one payment you wait for: a price that the buyer pays in any coin your project takes, on a page Orboni hosts (`url`). Fulfil the order on `checkout.session.completed`.'
  name: Orboni Checkout Sessions API
  slug: orboni-com-checkout-sessions-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: The fiat currencies a price may be set in, and the exchange rate a session would be priced at now.
  name: Orboni Currencies API
  slug: orboni-com-currencies-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: Everything sent to the webhooks is kept as an event, so a server that was down longer than the retries can catch up, and any event can be sent again.
  name: Orboni Events API
  slug: orboni-com-events-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: 'A reusable link (`/l/plink_…`) that opens a checkout session of its own for each buyer. Never deleted: `active=false` switches one off.'
  name: Orboni Payment Links API
  slug: orboni-com-payment-links-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: The coins and networks a session of this project would offer now, from its wallets.
  name: Orboni Payment Methods API
  slug: orboni-com-payment-methods-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: 'A refund is a record: Orboni never holds the money, so the merchant sends the coins back from its own wallet, then records it here, and the session, reports and a `refund.created` webhook follow.'
  name: Orboni Refunds API
  slug: orboni-com-refunds-api
- baseURL: https://orboni.com/v1
  baseurl_source: declared
  description: What Orboni POSTs to the endpoints set under Developers → Webhooks, signed in `Webhook-Signature`.
  name: Orboni Webhooks API
  slug: orboni-com-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Orboni Com Webhook Delivery
  slug: orboni-com-webhook-delivery
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://orboni.com/docs#start
- group: agent
  href: https://artifacts.apis.io/orboni-com/agentic-access/orboni-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orboni-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/orboni-com/rate-limits/orboni-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orboni-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orboni-com/plans/orboni-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orboni-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/asyncapi/orboni-com-webhook-delivery.yml
  title: ''
  type: Webhooks
  url: asyncapi/orboni-com-webhook-delivery.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/conventions/orboni-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orboni-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/conventions/orboni-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orboni-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/errors/orboni-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orboni-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/orboni-com/llms/orboni-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orboni-com-llms.txt
- group: build
  href: https://artifacts.apis.io/orboni-com/packages/orboni-com-packages.yml
  title: ''
  type: Packages
  url: packages/orboni-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://orboni.com/help/memo-tag
- group: auth
  href: https://artifacts.apis.io/orboni-com/authentication/orboni-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orboni-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/rules/orboni-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orboni-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/json-ld/orboni-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orboni-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/orboni-com/vocabulary/orboni-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orboni-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/data-model/orboni-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orboni-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/orboni-com/sandbox/orboni-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orboni-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/orboni-com/security/orboni-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orboni-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/orboni-com/conformance/orboni-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orboni-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/orboni-com/well-known/orboni-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orboni-com-security.txt
- group: agent
  href: https://artifacts.apis.io/orboni-com/well-known/orboni-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orboni-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orboni-com/hosts/orboni-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orboni-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orboni-com/vendors/orboni-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orboni-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orboni.com/page/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orboni.com/page/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://orboni.com/login
- group: auth
  href: https://artifacts.apis.io/orboni-com/security/orboni-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orboni-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orboni-com/security/orboni-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orboni-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orboni.com
- group: docs
  title: ''
  type: Documentation
  url: https://orboni.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://orboni.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://orboni.com/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orboni
- group: build
  title: ''
  type: SDKs
  url: https://orboni.com/docs/libraries
- group: agent
  title: ''
  type: LLMsTxt
  url: https://orboni.com/llms.txt
created: '2026-11-09'
description: Orboni enables merchants to accept cryptocurrency payments directly into their own wallets. Buyers pay with their preferred coins, and the platform sends signed webhooks when payments finalize. It offers a non‑custodial, free test mode with no paperwork required, targeting seamless crypto checkout integration.
image: https://orboni.com/og-image.png
json_schemas:
- name: CheckoutSession
  property_count: 37
  slug: orboni-com-checkout-session
- name: CreateCheckoutSessionRequest
  property_count: 15
  slug: orboni-com-create-checkout-session-request
- name: CreatePaymentLinkRequest
  property_count: 10
  slug: orboni-com-create-payment-link-request
- name: CurrencyList
  property_count: 5
  slug: orboni-com-currency-list
- name: GetV1CheckoutSessionsIdResponse
  property_count: 6
  slug: orboni-com-get-v1-checkout-sessions-id-response
- name: GetV1PaymentLinksResponse
  property_count: 2
  slug: orboni-com-get-v1-payment-links-response
- name: PaymentLink
  property_count: 18
  slug: orboni-com-payment-link
- name: PaymentMethodList
  property_count: 5
  slug: orboni-com-payment-method-list
- name: PostV1CheckoutSessionsResponse
  property_count: 8
  slug: orboni-com-post-v1-checkout-sessions-response
- name: PostV1PaymentLinksIdRequest
  property_count: 10
  slug: orboni-com-post-v1-payment-links-id-request
- name: PostV1PaymentLinksRequest
  property_count: 9
  slug: orboni-com-post-v1-payment-links-request
- name: PostV1RefundsRequest
  property_count: 6
  slug: orboni-com-post-v1-refunds-request
- name: PublicPaymentMethodList
  property_count: 5
  slug: orboni-com-public-payment-method-list
- name: Refund
  property_count: 14
  slug: orboni-com-refund
- name: UpdatePaymentLinkRequest
  property_count: 11
  slug: orboni-com-update-payment-link-request
jsonld:
- class_count: 13
  name: Orboni Com Context
  property_count: 25
  slug: orboni-com-context
layout: provider
modified: '2026-12-03'
name: Orboni
nav: Providers
network: true
overview: 'Orboni publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Checkout Sessions API, Currencies API, Events API, and 4 more. Tagged areas include Checkout, Crypto Payments, Non-custodial, Online Payments, and Payment Gateway.


  The Orboni catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Orboni''s developer surface includes getting-started guide, support, authentication, sandbox, documentation, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Orboni Plans Pricing
  plan_count: 1
  slug: orboni-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Orboni Rate Limits
  slug: orboni-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Orboni API Rules
  rule_count: 76
  severity_counts:
    error: 71
    hint: 0
    info: 2
    warn: 3
  slug: orboni-com-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Orboni Authentication
  slug: orboni-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Orboni Domain Security
  slug: orboni-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orboni Vulnerability Disclosure
  slug: orboni-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orboni-com
tags:
- Checkout
- Crypto Payments
- Non-custodial
- Online Payments
- Payment Gateway
- Webhook
website: https://orboni.com
---
