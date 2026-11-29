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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Payflex Agentic Access
  operation_count: 5
  slug: payflex-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.payflex.co.za
  baseurl_source: declared
  description: OAuth2 client credentials token endpoint
  name: Payflex Authentication API
  slug: payflex-authentication-api
- baseURL: https://api.payflex.co.za
  baseurl_source: declared
  description: Retrieve merchant payment limits and settings
  name: Payflex Configuration API
  slug: payflex-configuration-api
- baseURL: https://api.payflex.co.za
  baseurl_source: declared
  description: Create and manage BNPL payment orders
  name: Payflex Orders API
  slug: payflex-orders-api
- baseURL: https://api.payflex.co.za
  baseurl_source: declared
  description: Initiate full or partial refunds on completed orders
  name: Payflex Refunds API
  slug: payflex-refunds-api
artifact_total: 28
collections:
- collection_type: open
  name: Payflex Merchant Authentication API
  slug: open-payflex-authentication-api
- collection_type: open
  name: Payflex Merchant Authentication Configuration API
  slug: open-payflex-configuration-api
- collection_type: open
  name: Payflex Merchant Authentication Orders API
  slug: open-payflex-orders-api
- collection_type: open
  name: Payflex Merchant Authentication Refunds API
  slug: open-payflex-refunds-api
common:
- group: commercial
  href: https://artifacts.apis.io/payflex/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/payflex/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payflex/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/payflex/agentic-access/payflex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payflex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payflex/security/payflex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payflex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payflex/authentication/payflex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payflex-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://payflex.co.za/
- group: start
  title: ''
  type: MerchantPortal
  url: https://merchant.payflex.co.za/login
- group: other
  title: ''
  type: MerchantHub
  url: https://payflex.co.za/merchant/
- group: operate
  title: ''
  type: Support
  url: https://payflex.co.za/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payflex.co.za/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payflex.co.za/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://payflex.co.za/merchant-hub/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PayFlexSA
- group: build
  title: ''
  type: WooCommercePlugin
  url: https://wordpress.org/plugins/payflex-payment-gateway/
- group: build
  title: ''
  type: WooCommercePluginSource
  url: https://github.com/PayFlexSA/payflex-woocommerce-plugin
- group: other
  title: ''
  type: MagentoModule
  url: https://github.com/PayFlexSA/payflex-magento-2-4-module
- group: build
  title: ''
  type: OpenCartExtension
  url: https://github.com/PayFlexSA/payflex-opencart-4-extension
- group: other
  title: ''
  type: PrestaShopModule
  url: https://github.com/PayFlexSA/payflex-prestashop-8-module
- group: commercial
  href: https://artifacts.apis.io/payflex/terms/payflex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payflex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payflex/privacy/payflex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payflex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payflex/eligibility/payflex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payflex-eligibility.yml
created: '2026-06-13'
description: Payflex is a South African Buy Now Pay Later (BNPL) platform that enables merchants to offer interest-free installment payment options to consumers. Shoppers can split purchases into up to four interest-free payments over six weeks, with the first payment made upfront. Payflex pays merchants the full purchase amount upfront (less a commission) and assumes all credit and fraud risk. The REST API supports hosted and embedded checkout flows, order lifecycle management, refunds, and merchant configuration retrieval.
examples:
- key_count: 2
  name: Configuration Response
  slug: configuration-response
- key_count: 11
  name: Create Order Request
  slug: create-order-request
- key_count: 4
  name: Create Order Response
  slug: create-order-response
- key_count: 5
  name: Order Status Response
  slug: order-status-response
- key_count: 4
  name: Refund Request
  slug: refund-request
- key_count: 4
  name: Token Request
  slug: token-request
- key_count: 3
  name: Token Response
  slug: token-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://payflex.co.za/wp-content/uploads/2021/06/payflex-logo.png
json_schemas:
- name: Configuration Response
  property_count: 2
  slug: configuration-response
- name: Create Order Request
  property_count: 11
  slug: create-order-request
- name: Create Order Response
  property_count: 4
  slug: create-order-response
- name: Order Status Response
  property_count: 5
  slug: order-status-response
- name: Refund Request
  property_count: 4
  slug: refund-request
jsonld:
- class_count: 8
  name: context Context
  property_count: 43
  slug: context
layout: provider
modified: '2026-06-13'
name: Payflex
nav: Providers
network: true
overview: 'Payflex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Configuration API, Orders API, and 1 more. Tagged areas include Buy Now Pay Later, Payments, Installments, South Africa, and Fintech.


  The Payflex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Payflex''s developer surface includes authentication, support, engineering blog, GitHub presence, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 7
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Payflex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: payflex-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 69.3
    developer_ergonomics: 35.7
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payflex/payflex-2026-06-20T191458.png
security:
- kind: authentication
  name: Payflex Authentication
  slug: payflex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Payflex Domain Security
  slug: payflex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payflex
tags:
- Buy Now Pay Later
- Payments
- Installments
- South Africa
- Fintech
- E-Commerce
website: https://payflex.co.za/
---
