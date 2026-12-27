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
    openapi_examples: verified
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: OpenNode Agentic Access
  operation_count: 14
  slug: opennode-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: REST API for creating and managing Bitcoin payment charges. Supports both on-chain Bitcoin and Lightning Network BOLT11 invoices. Merchants create a charge with an amount and currency, and OpenNode re
  name: OpenNode Charges API
  slug: opennode-charges-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: 'REST API for initiating Bitcoin withdrawals and payouts to on-chain addresses or Lightning Network invoices. Enables businesses to pay contractors, execute payroll, or send payouts to users. Supports '
  name: OpenNode Withdrawals API
  slug: opennode-withdrawals-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: REST API for creating and managing Bitcoin payment refunds. Allows merchants to issue full or partial refunds for charges back to the original payer's Bitcoin or Lightning address. Supports listing an
  name: OpenNode Refunds API
  slug: opennode-refunds-api
- description: REST API for initiating Bitcoin exchange operations, enabling merchants to convert between Bitcoin and local currencies. Supports automatic conversion at the time of payment with exchange rates locked
  name: OpenNode Exchanges API
  slug: opennode-exchanges-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: REST API for retrieving account balance, transaction activity, and managing scheduled bank withdrawals. Provides a unified view of Bitcoin holdings, fiat settlements, and transaction history for the a
  name: OpenNode Account API
  slug: opennode-account-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: REST API for creating and managing static on-chain Bitcoin addresses and static Lightning Network addresses via LNURL-Pay. Static addresses allow merchants to accept Bitcoin payments at a fixed addres
  name: OpenNode Static Addresses API
  slug: opennode-static-addresses-api
- description: REST API for retrieving real-time Bitcoin exchange rates across supported fiat currencies and listing all currencies supported by the OpenNode platform. Useful for displaying prices in local currency,
  name: OpenNode Rates and Currencies API
  slug: opennode-rates-and-currencies-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: Account balance and transaction activity
  name: OpenNode Account API
  slug: opennode-account-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: Create and manage Bitcoin payment charges
  name: OpenNode Charges API
  slug: opennode-charges-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  conformant_ops: 1
  description: Bitcoin exchange rates and supported currencies
  name: OpenNode Rates API
  slug: opennode-rates-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: Create and manage payment refunds
  name: OpenNode Refunds API
  slug: opennode-refunds-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: Static on-chain and Lightning Network addresses
  name: OpenNode Static Addresses API
  slug: opennode-static-addresses-api
- baseURL: https://api.opennode.com
  baseurl_source: declared
  description: Initiate Bitcoin withdrawals and payouts
  name: OpenNode Withdrawals API
  slug: opennode-withdrawals-api
artifact_total: 33
collections:
- collection_type: open
  name: OpenNode Account API
  slug: open-opennode-account-api
- collection_type: open
  name: OpenNode Account Charges API
  slug: open-opennode-charges-api
- collection_type: open
  name: OpenNode Account Rates API
  slug: open-opennode-rates-api
- collection_type: open
  name: OpenNode Account Refunds API
  slug: open-opennode-refunds-api
- collection_type: open
  name: OpenNode Account Static Addresses API
  slug: open-opennode-static-addresses-api
- collection_type: open
  name: OpenNode Account Withdrawals API
  slug: open-opennode-withdrawals-api
common:
- group: other
  href: https://artifacts.apis.io/opennode/capabilities/opennode-capability-edges.yml
  title: OpenNode Business Capability Map
  type: CapabilityMap
  url: capabilities/opennode-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opennode/agentic-access/opennode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opennode-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opennode/security/opennode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opennode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opennode/authentication/opennode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opennode-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opennode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.opennode.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.opennode.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.opennode.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.opennode.com/docs/authorization
- group: design
  title: ''
  type: Webhooks
  url: https://developers.opennode.com/docs/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opennode.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://opennode.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.opennode.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opennode/
- group: other
  title: ''
  type: X
  url: https://x.com/OpenNode
- group: build
  title: ''
  type: GitHub
  url: https://github.com/opennode
- group: commercial
  href: https://artifacts.apis.io/opennode/plans/opennode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opennode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opennode/rate-limits/opennode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opennode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opennode/finops/opennode-finops.yml
  title: ''
  type: FinOps
  url: finops/opennode-finops.yml
created: '2026-06-13'
description: OpenNode is a Bitcoin and Lightning Network payment processor providing a REST API for businesses and developers to accept Bitcoin payments, create payment charges, manage Lightning Network invoices, process on-chain transactions, handle webhooks for real-time payment notifications, initiate Bitcoin withdrawals and payouts, and access payment analytics. The platform supports automatic currency conversion at the time of payment, allowing merchants to settle in local currency or Bitcoin. OpenNode serves ecommerce merchants, enterprise clients, and developers needing Bitcoin payment infrastructure with pre-built integrations for Shopify, WooCommerce, Magento, and BigCommerce.
examples:
- key_count: 11
  name: Create Charge Request
  slug: create-charge-request
- key_count: 1
  name: Create Charge Response
  slug: create-charge-response
- key_count: 4
  name: Initiate Withdrawal Request
  slug: initiate-withdrawal-request
- key_count: 15
  name: Webhook Payment Notification
  slug: webhook-payment-notification
finops:
- has_sources: false
  method: generated
  name: OpenNode Finops
  primary_unit: ''
  service_category: ''
  slug: opennode-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opennode.png
json_schemas:
- name: OpenNode Charge
  property_count: 15
  slug: opennode-charge
- name: OpenNode Withdrawal
  property_count: 8
  slug: opennode-withdrawal
jsonld:
- class_count: 26
  name: Opennode Context
  property_count: 11
  slug: opennode-context
layout: provider
modified: '2026-06-13'
name: OpenNode
nav: Providers
network: true
overview: 'OpenNode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Charges API, Withdrawals API, Refunds API, and 10 more. Tagged areas include Bitcoin, Lightning Network, Payments, Payment Processing, and Cryptocurrency.


  The OpenNode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenNode''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, GitHub presence, and 12 more developer resources.'
plans:
- name: OpenNode Plans Pricing
  plan_count: 3
  slug: opennode-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: OpenNode Rate Limits
  slug: opennode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenNode — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: opennode-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.1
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
    base: 37.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 62.7
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 29.8
  previous_composite: 35.1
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
screenshot: https://apis.io/screenshots/opennode/opennode-2026-06-20T191018.png
security:
- kind: authentication
  name: OpenNode Authentication
  slug: opennode-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenNode Domain Security
  slug: opennode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opennode
tags:
- Bitcoin
- Lightning Network
- Payments
- Payment Processing
- Cryptocurrency
- Fintech
- Webhook
- Invoicing
- Payouts
- LNURL
website: https://opennode.com/
---
