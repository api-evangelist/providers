---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Cryptomus Agentic Access
  operation_count: 24
  slug: cryptomus-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 1
apis:
- description: REST API for creating cryptocurrency payouts, processing mass withdrawals, and transferring funds between personal and business wallets with support for auto-conversion.
  name: Cryptomus Payout API
  slug: cryptomus-payout-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: REST API for creating and managing recurring cryptocurrency payment subscriptions with configurable billing periods (weekly, monthly, quarterly) and discount periods.
  name: Cryptomus Recurring Payments API
  slug: cryptomus-recurring-payments-api
- description: REST and WebSocket API for accessing real-time cryptocurrency exchange rates, order books, tickers, trade history, market cap data, and executing spot exchange orders with conversion calculations.
  name: Cryptomus Exchange and Market Data API
  slug: cryptomus-exchange-and-market-data-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Access exchange rates, trading pairs, and market data
  name: Cryptomus Exchange API
  slug: cryptomus-exchange-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Create and manage payment invoices for merchant integrations
  name: Cryptomus Payments API
  slug: cryptomus-payments-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Create and manage cryptocurrency payouts
  name: Cryptomus Payouts API
  slug: cryptomus-payouts-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Create and manage recurring payment subscriptions
  name: Cryptomus Recurring Payments API
  slug: cryptomus-recurring-payments-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Create and manage static cryptocurrency wallets
  name: Cryptomus Wallets API
  slug: cryptomus-wallets-api
- baseURL: https://api.cryptomus.com/v1
  baseurl_source: declared
  description: Test and manage webhook notifications
  name: Cryptomus Webhooks API
  slug: cryptomus-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Cryptomus Exchange API
  slug: open-cryptomus-exchange-api
- collection_type: open
  name: Cryptomus Exchange Payments API
  slug: open-cryptomus-payments-api
- collection_type: open
  name: Cryptomus Exchange Payouts API
  slug: open-cryptomus-payouts-api
- collection_type: open
  name: Cryptomus Exchange Recurring Payments API
  slug: open-cryptomus-recurring-payments-api
- collection_type: open
  name: Cryptomus Exchange Wallets API
  slug: open-cryptomus-wallets-api
- collection_type: open
  name: Cryptomus Exchange Webhooks API
  slug: open-cryptomus-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/cryptomus/capabilities/cryptomus-capability-edges.yml
  title: Cryptomus Business Capability Map
  type: CapabilityMap
  url: capabilities/cryptomus-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://cryptomus.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://cryptomus.com/api/generate-feed
- group: agent
  href: https://artifacts.apis.io/cryptomus/agentic-access/cryptomus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptomus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cryptomus/security/cryptomus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptomus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cryptomus/authentication/cryptomus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptomus-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://doc.cryptomus.com/merchant-api/getting-api-keys
- group: other
  title: ''
  type: Request Format
  url: https://doc.cryptomus.com/merchant-api/request-format
- group: design
  title: ''
  type: Webhooks
  url: https://doc.cryptomus.com/merchant-api/payments/webhook
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cryptomus/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cryptomus/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cryptomus/refs/heads/main/finops/finops.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/cryptomus/refs/heads/main/json-ld/cryptomus.jsonld
- group: company
  title: ''
  type: Website
  url: https://cryptomus.com/
- group: other
  title: ''
  type: Fees
  url: https://cryptomus.com/fees/payment
- group: build
  title: ''
  type: SDKs
  url: https://doc.cryptomus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptomus.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptomus.com/terms
- group: other
  href: https://artifacts.apis.io/cryptomus/privacy/cryptomus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cryptomus-privacy-policy.yml
created: '2026-06-13'
description: Cryptomus is a cryptocurrency payment gateway providing REST APIs for accepting crypto payments, creating invoices, processing payouts, managing recurring billing, and accessing real-time exchange rate and market data across 100+ cryptocurrencies.
examples:
- key_count: 4
  name: Create Invoice
  slug: create-invoice
- key_count: 4
  name: Create Payout
  slug: create-payout
- key_count: 4
  name: Create Recurring
  slug: create-recurring
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cryptomus.png
json_schemas:
- name: Cryptomus Payment Object
  property_count: 21
  slug: payment
- name: Cryptomus Payout Object
  property_count: 13
  slug: payout
- name: Cryptomus Recurring Payment Object
  property_count: 16
  slug: recurring
jsonld:
- class_count: 0
  name: Cryptomus Context
  property_count: 0
  slug: cryptomus
layout: provider
modified: '2026-10-06'
name: Cryptomus
nav: Providers
network: true
overview: 'Cryptomus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Recurring Payments API, Exchange API, Payments API, and 6 more. Tagged areas include Cryptocurrency, Payments, Invoices, Payouts, and Exchange Rates.


  The Cryptomus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cryptomus'' developer surface includes engineering blog, authentication, and 17 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cryptomus — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cryptomus-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.7
    catalog_earned_first_party: 0.0
    catalog_gap: 61.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 62.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 32.6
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
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cryptomus/cryptomus-2026-06-20T175312.png
security:
- kind: authentication
  name: Cryptomus Authentication
  slug: cryptomus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cryptomus Domain Security
  slug: cryptomus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cryptomus
tags:
- Cryptocurrency
- Payments
- Invoices
- Payouts
- Exchange Rates
- Crypto Gateway
website: https://cryptomus.com/
---
