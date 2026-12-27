---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Coinbase Commerce Agentic Access
  operation_count: 114
  slug: commerce-coinbase-agentic-access
  summary_line: 114 operations · 7 acting
api_count: 3
apis:
- baseURL: https://api.commerce.coinbase.com
  baseurl_source: declared
  description: Create and retrieve crypto payment charges
  name: Coinbase Commerce Charges API
  slug: commerce-coinbase-charges-api
- baseURL: https://business.coinbase.com/api/v1
  baseurl_source: contract
  description: Create and manage single-use hosted payment checkouts
  name: Coinbase Commerce Checkouts API
  slug: commerce-coinbase-checkouts-api
- baseURL: https://api.commerce.coinbase.com
  baseurl_source: declared
  description: Retrieve charge-related webhook events
  name: Coinbase Commerce Events API
  slug: commerce-coinbase-events-api
- baseURL: https://business.coinbase.com/api/v1
  baseurl_source: contract
  description: Checkout lifecycle event notifications
  name: Coinbase Commerce Webhooks API
  slug: commerce-coinbase-webhooks-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  conformant_ops: 0
  description: The Account Management API from Coinbase Commerce — 17 operation(s) for account management.
  name: Coinbase Commerce Account Management API
  slug: commerce-coinbase-account-management-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: The Authentication API from Coinbase Commerce — 2 operation(s) for authentication.
  name: Coinbase Commerce Authentication API
  slug: commerce-coinbase-authentication-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: The Combo Books API from Coinbase Commerce — 5 operation(s) for combo books.
  name: Coinbase Commerce Combo Books API
  slug: commerce-coinbase-combo-books-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  conformant_ops: 0
  description: The Market Data API from Coinbase Commerce — 30 operation(s) for market data.
  name: Coinbase Commerce Market Data API
  slug: commerce-coinbase-market-data-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: The Session Management API from Coinbase Commerce — 5 operation(s) for session management.
  name: Coinbase Commerce Session Management API
  slug: commerce-coinbase-session-management-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: Subscription works as [notifications](#notifications), so users will automatically (after subscribing) receive messages from the server. Overview for each channel response format is described in [subs
  name: Coinbase Commerce Subscription Management API
  slug: commerce-coinbase-subscription-management-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  conformant_ops: 0
  description: The Supporting API from Coinbase Commerce — 4 operation(s) for supporting.
  name: Coinbase Commerce Supporting API
  slug: commerce-coinbase-supporting-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: The Trading API from Coinbase Commerce — 32 operation(s) for trading.
  name: Coinbase Commerce Trading API
  slug: commerce-coinbase-trading-api
- baseURL: https://drb.coinbase.com/api/v2
  baseurl_source: contract
  description: The Wallet API from Coinbase Commerce — 1 operation(s) for wallet.
  name: Coinbase Commerce Wallet API
  slug: commerce-coinbase-wallet-api
artifact_total: 32
collections:
- collection_type: open
  name: Coinbase Commerce Charges API
  slug: open-commerce-coinbase-charges-api
- collection_type: open
  name: Coinbase Commerce Charges Checkouts API
  slug: open-commerce-coinbase-checkouts-api
- collection_type: open
  name: Coinbase Commerce Charges Events API
  slug: open-commerce-coinbase-events-api
common:
- group: other
  href: https://artifacts.apis.io/commerce-coinbase/capabilities/commerce-coinbase-capability-edges.yml
  title: Coinbase Commerce Business Capability Map
  type: CapabilityMap
  url: capabilities/commerce-coinbase-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coinbase-commerce/overview
- group: agent
  href: https://artifacts.apis.io/commerce-coinbase/agentic-access/commerce-coinbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commerce-coinbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commerce-coinbase/security/commerce-coinbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commerce-coinbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commerce-coinbase/security/commerce-coinbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commerce-coinbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commerce-coinbase/authentication/commerce-coinbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commerce-coinbase-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://commerce.coinbase.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cdp.coinbase.com/coinbase-business/checkout-apis/overview
- group: docs
  title: ''
  type: Documentation
  url: https://commerce.coinbase.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://www.coinbase.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://help.coinbase.com/en/commerce/getting-started/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commerce.coinbase.com/legal/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinbase.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinbase.com
- group: operate
  title: ''
  type: Support
  url: https://help.coinbase.com/en/commerce
- group: docs
  title: ''
  type: MigrationGuide
  url: https://docs.cdp.coinbase.com/coinbase-business/checkout-apis/migrate-from-commerce/api-schema-mapping
- group: docs
  title: ''
  type: WebhooksDocumentation
  url: https://docs.cdp.coinbase.com/commerce/docs/using-webhooks
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/commerce-coinbase/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/commerce-coinbase/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/commerce-coinbase/refs/heads/main/finops/finops.yml
- group: other
  href: https://artifacts.apis.io/commerce-coinbase/privacy/commerce-coinbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commerce-coinbase-privacy-policy.yml
created: '2026-06-13'
description: Coinbase Commerce is a merchant crypto payment solution enabling businesses to accept cryptocurrency payments natively. The platform provides a REST API for creating payment charges, managing hosted checkouts, accessing payment metadata, configuring webhooks, and tracking crypto payment status across charge lifecycle events. Supports Bitcoin, Ethereum, USDC, and other major cryptocurrencies with 1% per-transaction fees and no monthly or setup costs.
examples:
- key_count: 1
  name: Charge Response
  slug: charge-response
- key_count: 14
  name: Checkout Response
  slug: checkout-response
- key_count: 7
  name: Create Charge Request
  slug: create-charge-request
- key_count: 7
  name: Create Checkout Request
  slug: create-checkout-request
- key_count: 15
  name: Webhook Checkout Payment Success
  slug: webhook-checkout-payment-success
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commerce-coinbase.png
json_schemas:
- name: Charge
  property_count: 18
  slug: charge
- name: Checkout
  property_count: 21
  slug: checkout
jsonld:
- class_count: 11
  name: context Context
  property_count: 38
  slug: context
layout: provider
modified: '2026-06-13'
name: Coinbase Commerce
nav: Providers
network: true
overview: 'Coinbase Commerce publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Charges API, Checkouts API, Events API, and 10 more. Tagged areas include Crypto Payments, Cryptocurrency, Payment Gateway, Commerce, and Bitcoin.


  The Coinbase Commerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coinbase Commerce''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 4
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Coinbase Commerce — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: commerce-coinbase-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 70.4
    developer_ergonomics: 45.3
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commerce-coinbase/commerce-coinbase-2026-06-20T174814.png
security:
- kind: authentication
  name: Coinbase Commerce Authentication
  slug: commerce-coinbase-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Coinbase Commerce Domain Security
  slug: commerce-coinbase-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Coinbase Commerce Vulnerability Disclosure
  slug: commerce-coinbase-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: commerce-coinbase
tags:
- Crypto Payments
- Cryptocurrency
- Payment Gateway
- Commerce
- Bitcoin
- Ethereum
- USDC
- Webhook
- Charges
- Checkout
website: https://commerce.coinbase.com
---
