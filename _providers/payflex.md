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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 34.4
  scored_at: '2026-12-26'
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
artifact_total: 39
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
- group: design
  href: https://artifacts.apis.io/payflex/rules/payflex-rules.yml
  title: ''
  type: Spectral
  url: rules/payflex-rules.yml
- group: design
  href: https://artifacts.apis.io/payflex/rules/payflex-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/payflex-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/payflex/json-ld/payflex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payflex-context.jsonld
- group: design
  href: https://artifacts.apis.io/payflex/vocabulary/payflex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payflex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payflex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payflex/data-model/payflex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payflex-data-model.yml
- group: design
  href: https://artifacts.apis.io/payflex/errors/payflex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payflex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payflex/conformance/payflex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payflex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payflex/llms/payflex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payflex-llms.txt
- group: other
  href: https://artifacts.apis.io/payflex/hosts/payflex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payflex-hosts.yml
- group: other
  href: https://artifacts.apis.io/payflex/vendors/payflex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payflex-vendors.yml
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
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payflex.co.za/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.payflex.co.za/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payflex.co.za/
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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.payflex.co.za/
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
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found on the API host despite probing standard locations.
  evidence:
  - status: 429
    url: https://docs.payflex.co.za/
  - status: 301
    url: https://api.payflex.co.za/
  reason: no-machine-readable-spec
  state: unreadable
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
- name: ConfigurationResponse
  property_count: 2
  slug: payflex-configuration-response
- name: CreateOrderRequest
  property_count: 11
  slug: payflex-create-order-request
- name: CreateOrderResponse
  property_count: 4
  slug: payflex-create-order-response
- name: OrderStatusResponse
  property_count: 5
  slug: payflex-order-status-response
- name: RefundRequest
  property_count: 4
  slug: payflex-refund-request
- name: RefundResponse
  property_count: 4
  slug: payflex-refund-response
- name: TokenRequest
  property_count: 4
  slug: payflex-token-request
- name: TokenResponse
  property_count: 3
  slug: payflex-token-response
- name: Refund Request
  property_count: 4
  slug: refund-request
jsonld:
- class_count: 8
  name: context Context
  property_count: 43
  slug: context
- class_count: 16
  name: Payflex Context
  property_count: 50
  slug: payflex-context
layout: provider
modified: '2026-06-13'
name: Payflex
nav: Providers
network: true
overview: 'Payflex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Configuration API, Orders API, and 1 more. Tagged areas include Buy Now Pay Later, Payments, Installments, South Africa, and Fintech.


  The Payflex catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Payflex''s developer surface includes authentication, documentation, API reference, support, engineering blog, GitHub presence, and 31 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 1
rate_limits:
- limit_count: 5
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
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Payflex API Rules
  rule_count: 72
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 1
  slug: payflex-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: payflex-create-and-check-order
  slug: payflex-create-and-check-order
  url: https://artifacts.apis.io/payflex/skills/payflex-create-and-check-order.md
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
