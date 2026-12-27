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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: documented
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
    pagination_ratio: partial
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
- acting_count: 80
  human_in_the_loop: 1
  name: Plaxswap Agentic Access
  operation_count: 139
  slug: plaxswap-com-agentic-access
  summary_line: 139 operations · 80 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: 'Optional accounts with no sign-up: order history, address book, referrals. The account key lives in an HttpOnly cookie; writes need x-px-account: 1.'
  name: Plaxswap Accounts API
  slug: plaxswap-com-accounts-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: What the hosted checkout page calls. No key; the payer's browser.
  name: Plaxswap Checkout API
  slug: plaxswap-com-checkout-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Sign up, your account's settings, keys and webhook deliveries.
  name: Plaxswap Merchant account API
  slug: plaxswap-com-merchant-account-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Reading and changing an order. Changes need the order token.
  name: Plaxswap Orders API
  slug: plaxswap-com-orders-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Your volume, commission, webhook deliveries and withdrawals. Needs your API key.
  name: Plaxswap Partner portal API
  slug: plaxswap-com-partner-portal-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: 'Accept crypto on your website: create a payment, send the payer to the hosted checkout, get a signed webhook. Needs your merchant key (pxs_live_... or pxs_test_...). Guide: /developers/payments.'
  name: Plaxswap Payment gateway API
  slug: plaxswap-com-payment-gateway-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: '"Pay me exactly X of coin Y": links that anyone can pay with any supported coin.'
  name: Plaxswap Payment links API
  slug: plaxswap-com-payment-links-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: One Telegram message when a rate crosses a number.
  name: Plaxswap Price alerts API
  slug: plaxswap-com-price-alerts-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Only where developer tools are on.
  name: Plaxswap Sandbox API
  slug: plaxswap-com-sandbox-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Mode, coins, status and policies. No authentication.
  name: Plaxswap Service API
  slug: plaxswap-com-service-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Support requests without an account, read on a private page.
  name: Plaxswap Support API
  slug: plaxswap-com-support-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Prices, quotes and new orders, and the website swap form's decentralized routes (/api/v1/dex). An API key is optional and adds your commission; on swap-form routes the commission also needs commission
  name: Plaxswap Swaps API
  slug: plaxswap-com-swaps-api
- baseURL: https://plaxswap.com
  baseurl_source: declared
  description: Signed POST requests to your webhook URL.
  name: Plaxswap Webhooks API
  slug: plaxswap-com-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Plaxswap Com Webhooks
  slug: plaxswap-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/plaxswap-com/capabilities/plaxswap-com-capability-edges.yml
  title: Plaxswap Business Capability Map
  type: CapabilityMap
  url: capabilities/plaxswap-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plaxswap-com/agentic-access/plaxswap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plaxswap-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/rules/plaxswap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plaxswap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/json-ld/plaxswap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plaxswap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/plaxswap-com/vocabulary/plaxswap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plaxswap-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plaxswap-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/asyncapi/plaxswap-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plaxswap-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/data-model/plaxswap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plaxswap-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/conventions/plaxswap-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plaxswap-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/conventions/plaxswap-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plaxswap-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/errors/plaxswap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plaxswap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plaxswap-com/conformance/plaxswap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plaxswap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plaxswap-com/llms/plaxswap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plaxswap-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/plaxswap-com/well-known/plaxswap-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plaxswap-com-security.txt
- group: agent
  href: https://artifacts.apis.io/plaxswap-com/well-known/plaxswap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plaxswap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plaxswap-com/hosts/plaxswap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plaxswap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plaxswap-com/vendors/plaxswap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plaxswap-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plaxswap.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://plaxswap.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://plaxswap.com/status
- group: auth
  title: ''
  type: Security
  url: https://plaxswap.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plaxswap.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://plaxswap.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://plaxswap.com/developers
- group: auth
  href: https://artifacts.apis.io/plaxswap-com/authentication/plaxswap-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plaxswap-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plaxswap-com/security/plaxswap-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plaxswap-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plaxswap-com/security/plaxswap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plaxswap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plaxswap.com
- group: docs
  title: ''
  type: Documentation
  url: https://plaxswap.com/developers/payments
created: '2026-11-18'
description: Plaxswap, operated by SAMZAL LLC, offers a decentralized crypto swap service, self‑custody wallet, payment gateway and payment links. Users can swap any coin directly to their wallet without an account, integrate payment APIs, and access a sandbox for testing. The platform emphasizes non‑custodial transactions, live pricing, and developer tools for embedding crypto payments.
image: https://plaxswap.com/opengraph-image
json_schemas:
- name: CheckoutView
  property_count: 26
  slug: plaxswap-com-checkout-view
- name: CreateOrderRequest
  property_count: 16
  slug: plaxswap-com-create-order-request
- name: CreatePaymentRequest
  property_count: 14
  slug: plaxswap-com-create-payment-request
- name: MetaResponse
  property_count: 17
  slug: plaxswap-com-meta-response
- name: OrderView
  property_count: 28
  slug: plaxswap-com-order-view
- name: PaymentView
  property_count: 35
  slug: plaxswap-com-payment-view
jsonld:
- class_count: 120
  name: Plaxswap Com Context
  property_count: 364
  slug: plaxswap-com-context
layout: provider
modified: '2026-11-18'
name: Plaxswap
nav: Providers
network: true
overview: 'Plaxswap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Checkout API, Merchant account API, and 10 more. Tagged areas include Company, Cryptocurrency, Payments, Wallets, and Swap.


  The Plaxswap catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Plaxswap''s developer surface includes support, API reference, authentication, documentation, and 25 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Plaxswap API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: plaxswap-com-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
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
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Plaxswap Authentication
  slug: plaxswap-com-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Plaxswap Domain Security
  slug: plaxswap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Plaxswap Vulnerability Disclosure
  slug: plaxswap-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: plaxswap-com-create-and-pay-payment-link
  slug: plaxswap-com-create-and-pay-payment-link
  url: https://artifacts.apis.io/plaxswap-com/skills/plaxswap-com-create-and-pay-payment-link.md
- name: plaxswap-com-create-and-withdraw
  slug: plaxswap-com-create-and-withdraw
  url: https://artifacts.apis.io/plaxswap-com/skills/plaxswap-com-create-and-withdraw.md
- name: plaxswap-com-create-payment
  slug: plaxswap-com-create-payment
  url: https://artifacts.apis.io/plaxswap-com/skills/plaxswap-com-create-payment.md
- name: plaxswap-com-merchant-withdrawal
  slug: plaxswap-com-merchant-withdrawal
  url: https://artifacts.apis.io/plaxswap-com/skills/plaxswap-com-merchant-withdrawal.md
slug: plaxswap-com
tags:
- Company
- Cryptocurrency
- Payments
- Wallets
- Swap
website: https://plaxswap.com
---
