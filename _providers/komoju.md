---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: KOMOJU Agentic Access
  operation_count: 28
  slug: komoju-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Konbini payment barcodes for compatible convenience-store payments.
  name: KOMOJU Barcodes API
  slug: komoju-barcodes-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Store and manage customers with saved payment details for reuse.
  name: KOMOJU Customers API
  slug: komoju-customers-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Webhook events emitted by KOMOJU, queryable after the fact.
  name: KOMOJU Events API
  slug: komoju-events-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: List the payment methods available to the authenticated merchant.
  name: KOMOJU Payment Methods API
  slug: komoju-payment-methods-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Create, capture, refund, cancel, and query payments across all payment methods.
  name: KOMOJU Payments API
  slug: komoju-payments-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Hosted checkout sessions that collect payment or customer details.
  name: KOMOJU Sessions API
  slug: komoju-sessions-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Recurring payments charged against a saved customer.
  name: KOMOJU Subscriptions API
  slug: komoju-subscriptions-api
- baseURL: https://komoju.com/api/v1
  baseurl_source: declared
  description: Tokenize payment details (short-term tokens and 3DS secure tokens).
  name: KOMOJU Tokens API
  slug: komoju-tokens-api
artifact_total: 24
collections:
- collection_type: open
  name: KOMOJU Barcodes API
  slug: open-komoju-barcodes-api
- collection_type: open
  name: KOMOJU Barcodes Customers API
  slug: open-komoju-customers-api
- collection_type: open
  name: KOMOJU Barcodes Events API
  slug: open-komoju-events-api
- collection_type: open
  name: KOMOJU Barcodes Payment Methods API
  slug: open-komoju-payment-methods-api
- collection_type: open
  name: KOMOJU Barcodes Payments API
  slug: open-komoju-payments-api
- collection_type: open
  name: KOMOJU Barcodes Sessions API
  slug: open-komoju-sessions-api
- collection_type: open
  name: KOMOJU Barcodes Subscriptions API
  slug: open-komoju-subscriptions-api
- collection_type: open
  name: KOMOJU Barcodes Tokens API
  slug: open-komoju-tokens-api
- collection_type: open
  name: KOMOJU API
  slug: open-komoju
common:
- group: other
  href: https://artifacts.apis.io/komoju/capabilities/komoju-capability-edges.yml
  title: KOMOJU Business Capability Map
  type: CapabilityMap
  url: capabilities/komoju-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/komoju/agentic-access/komoju-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/komoju-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/komoju/security/komoju-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komoju-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/komoju/authentication/komoju-authentication.yml
  title: ''
  type: Authentication
  url: authentication/komoju-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/komoju
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/komoju
- group: company
  title: ''
  type: Website
  url: https://en.komoju.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.komoju.com
- group: commercial
  href: https://artifacts.apis.io/komoju/plans/komoju-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/komoju-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/komoju/rate-limits/komoju-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/komoju-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/komoju/finops/komoju-finops.yml
  title: ''
  type: FinOps
  url: finops/komoju-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://en.komoju.com/blog/
created: '2026-07-12'
description: KOMOJU is a Japan-focused global payment gateway operated by Degica. Its REST API lets web and e-commerce merchants accept a wide range of local and international payment methods through one interface - credit cards, convenience store (konbini) cash payments, bank transfer, Pay-easy (ATM), and e-money / mobile wallets such as PayPay, Merpay, au PAY, Rakuten Pay, LINE Pay, Alipay, and WeChat Pay - plus a hosted checkout (Sessions), tokenization, saved customers, subscriptions, and webhook events. Base URL is https://komoju.com/api/v1 with HTTP Basic authentication using a secret or publishable API key.
finops:
- has_sources: true
  method: generated
  name: KOMOJU Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: komoju-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/komoju.png
layout: provider
modified: '2026-07-12'
name: KOMOJU
nav: Providers
network: true
overview: 'KOMOJU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Barcodes API, Customers API, Events API, and 5 more. Tagged areas include Payments, Payment Gateway, Japan, Konbini, and Cards.


  The KOMOJU catalog on APIs.io includes 1 Spectral governance ruleset.


  KOMOJU''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: KOMOJU Plans Pricing
  plan_count: 3
  slug: komoju-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: KOMOJU Rate Limits
  slug: komoju-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: KOMOJU API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 3
  slug: komoju-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.1
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/komoju/komoju-2026-07-25T224141.png
security:
- kind: authentication
  name: KOMOJU Authentication
  slug: komoju-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: KOMOJU Domain Security
  slug: komoju-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: komoju
tags:
- Payments
- Payment Gateway
- Japan
- Konbini
- Cards
- PayPay
- Bank Transfers
- E-Money
- Checkout
- Fintech
website: https://en.komoju.com
---
