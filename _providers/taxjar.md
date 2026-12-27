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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: TaxJar Agentic Access
  operation_count: 22
  slug: taxjar-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Product tax categories
  name: TaxJar Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product tax categories
    question: Which product tax categories and codes can I use for special tax rates?
  phrasing_ops: 1
  slug: taxjar-categories-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Customer exemption management
  name: TaxJar Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List exempt customers
    question: Which customers have a sales tax exemption on file?
  - id: createCustomer
    intent: Add an exempt customer
    question: How do I add a customer who is exempt from sales tax?
  - id: showCustomer
    intent: Get an exempt customer
    question: What exemption type and address does a specific customer have?
  - id: updateCustomer
    intent: Update an exempt customer
    question: How do I change the address on an existing exempt customer?
  - id: deleteCustomer
    intent: Delete an exempt customer
    question: How do I remove a customer from exemption management?
  phrasing_ops: 5
  slug: taxjar-customers-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Nexus region tracking
  name: TaxJar Nexus API
  phrasing_intents:
  - id: listNexusRegions
    intent: List nexus regions
    question: In which states or countries does my account have nexus?
  phrasing_ops: 1
  slug: taxjar-nexus-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Sales tax rate lookups
  name: TaxJar Rates API
  phrasing_intents:
  - id: getRatesForLocation
    intent: Get sales tax rates for a location
    question: What is the sales tax rate for a given zip code?
  phrasing_ops: 1
  slug: taxjar-rates-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Summarized sales tax rates by region
  name: TaxJar Summary Rates API
  phrasing_intents:
  - id: listSummaryRates
    intent: Summarize sales tax rates for a region
    question: What sales tax rate should I show a customer before they check out?
  phrasing_ops: 1
  slug: taxjar-summary-rates-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Sales tax calculation
  name: TaxJar Taxes API
  phrasing_intents:
  - id: calculateTaxForOrder
    intent: Calculate sales tax for an order
    question: How much sales tax do I collect on an order shipped to a customer?
  phrasing_ops: 1
  slug: taxjar-taxes-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Order transaction management
  name: TaxJar Transactions - Orders API
  phrasing_intents:
  - id: listOrders
    intent: List order transactions
    question: Which order transactions have I recorded in TaxJar?
  - id: createOrder
    intent: Record a completed sale
    question: How do I record a completed sale for tax reporting?
  - id: showOrder
    intent: Get an order transaction
    question: What are the details of one order transaction?
  - id: updateOrder
    intent: Update an order transaction
    question: How do I correct the amount or tax on an order I already recorded?
  - id: deleteOrder
    intent: Delete an order transaction
    question: Can I delete an order transaction I recorded by mistake?
  phrasing_ops: 5
  slug: taxjar-transactions-orders-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Refund transaction management
  name: TaxJar Transactions - Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refund transactions
    question: Which refunds have I issued in a given date range?
  - id: createRefund
    intent: Record a refund for an order
    question: How do I record a refund for a customer order?
  - id: showRefund
    intent: Get one refund transaction
    question: What are the details of a specific refund?
  - id: updateRefund
    intent: Update a refund transaction
    question: Can I correct the amount or tax on a refund I already recorded?
  - id: deleteRefund
    intent: Delete a refund transaction
    question: Can I remove a refund transaction I recorded by mistake?
  phrasing_ops: 5
  slug: taxjar-transactions-refunds-api
- baseURL: https://api.taxjar.com/v2/
  baseurl_source: declared
  description: Address and VAT validation
  name: TaxJar Validations API
  phrasing_intents:
  - id: validateAddress
    intent: Validate a US address
    question: Is this US address valid and standardized?
  - id: validateVAT
    intent: Validate a VAT number
    question: Is this VAT number valid according to VIES?
  phrasing_ops: 2
  slug: taxjar-validations-api
artifact_total: 42
collections:
- collection_type: postman
  name: TaxJar Sales Tax Categories API
  slug: postman-taxjar-categories-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Customers API
  slug: postman-taxjar-customers-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Nexus API
  slug: postman-taxjar-nexus-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Rates API
  slug: postman-taxjar-rates-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Summary Rates API
  slug: postman-taxjar-summary-rates-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Taxes API
  slug: postman-taxjar-taxes-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Transactions - Orders API
  slug: postman-taxjar-transactions-orders-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Transactions - Refunds API
  slug: postman-taxjar-transactions-refunds-api
- collection_type: postman
  name: TaxJar Sales Tax Categories Validations API
  slug: postman-taxjar-validations-api
- collection_type: open
  name: TaxJar Sales Tax Categories API
  slug: open-taxjar-categories-api
- collection_type: open
  name: TaxJar Sales Tax Categories Customers API
  slug: open-taxjar-customers-api
- collection_type: open
  name: TaxJar Sales Tax Categories Nexus API
  slug: open-taxjar-nexus-api
- collection_type: open
  name: TaxJar Sales Tax Categories Rates API
  slug: open-taxjar-rates-api
- collection_type: open
  name: TaxJar Sales Tax Categories Summary Rates API
  slug: open-taxjar-summary-rates-api
- collection_type: open
  name: TaxJar Sales Tax Categories Taxes API
  slug: open-taxjar-taxes-api
- collection_type: open
  name: TaxJar Sales Tax Categories Transactions - Orders API
  slug: open-taxjar-transactions-orders-api
- collection_type: open
  name: TaxJar Sales Tax Categories Transactions - Refunds API
  slug: open-taxjar-transactions-refunds-api
- collection_type: open
  name: TaxJar Sales Tax Categories Validations API
  slug: open-taxjar-validations-api
common:
- group: other
  href: https://artifacts.apis.io/taxjar/capabilities/taxjar-capability-edges.yml
  title: TaxJar Business Capability Map
  type: CapabilityMap
  url: capabilities/taxjar-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/taxjar/overview
- group: agent
  href: https://artifacts.apis.io/taxjar/agentic-access/taxjar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taxjar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taxjar/security/taxjar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taxjar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taxjar/security/taxjar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxjar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taxjar/authentication/taxjar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taxjar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.taxjar.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.taxjar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.taxjar.com/api/reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taxjar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taxjar
- group: company
  title: ''
  type: Blog
  url: https://developers.taxjar.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taxjar.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taxjar.com
- group: other
  title: ''
  type: X
  url: https://x.com/taxjardev
- group: operate
  title: ''
  type: Support
  url: https://support.taxjar.com/category/233-taxjar-api
- group: start
  title: ''
  type: Signup
  url: https://app.taxjar.com/api_sign_up/
- group: commercial
  href: https://artifacts.apis.io/taxjar/plans/taxjar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taxjar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taxjar/rate-limits/taxjar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taxjar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taxjar/finops/taxjar-finops.yml
  title: ''
  type: FinOps
  url: finops/taxjar-finops.yml
- group: design
  href: https://artifacts.apis.io/taxjar/vocabulary/taxjar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taxjar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taxjar/json-ld/taxjar-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/taxjar-context.jsonld
- group: company
  href: https://artifacts.apis.io/taxjar/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: other
  href: https://artifacts.apis.io/taxjar/compliance/taxjar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taxjar-compliance.yml
created: '2026-06-12'
description: TaxJar is a sales tax automation platform, now a Stripe company, providing APIs for real-time sales tax calculations, rooftop-level rate lookups, transaction recording, and automated filing across US states and international jurisdictions. The platform supports e-commerce businesses of all sizes with sub-20ms response times, 99.999% historical uptime, and AI-powered product tax classification. TaxJar handles nexus tracking, exemption certificate management, and AutoFile returns so merchants can stay compliant without manual effort. Official client libraries are available for Ruby, Python, PHP, Node.js, C#/.NET, Java, and Go.
examples:
- key_count: 13
  name: Calculate Tax Request
  slug: calculate-tax-request
- key_count: 1
  name: Calculate Tax Response
  slug: calculate-tax-response
- key_count: 17
  name: Create Order Request
  slug: create-order-request
finops:
- has_sources: true
  method: derived
  name: TaxJar Finops
  primary_unit: 200 orders / mo
  service_category: ''
  slug: taxjar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taxjar.png
json_schemas:
- name: TaxJar Order Transaction
  property_count: 20
  slug: taxjar-order
- name: TaxJar Tax Calculation Response
  property_count: 1
  slug: taxjar-tax-calculation
jsonld:
- class_count: 9
  name: Taxjar Context
  property_count: 53
  slug: taxjar-context
layout: provider
modified: '2026-06-12'
name: TaxJar
nav: Providers
network: true
overview: 'TaxJar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Categories API, Customers API, Nexus API, and 6 more. Tagged areas include Sales Tax, Tax Compliance, E-Commerce, Tax Calculation, and Tax Automation.


  The TaxJar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaxJar''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, signup flow, and 17 more developer resources.'
plans:
- name: TaxJar Plans Pricing
  plan_count: 2
  slug: taxjar-plans-pricing
- name: TaxJar Price Estimates
  plan_count: 0
  slug: taxjar-price-estimates
random_paper: 10
rate_limits:
- limit_count: 1
  name: TaxJar Rate Limits
  slug: taxjar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TaxJar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: taxjar-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 8.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 23.5
    contract_quality: 76.3
    developer_ergonomics: 36.0
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taxjar/taxjar-2026-06-20T194935.png
security:
- kind: authentication
  name: TaxJar Authentication
  slug: taxjar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TaxJar Domain Security
  slug: taxjar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TaxJar Trust Center
  slug: taxjar-trust-center
  summary_line: SOC 2, GDPR
slug: taxjar
tags:
- Sales Tax
- Tax Compliance
- E-Commerce
- Tax Calculation
- Tax Automation
- Stripe
- Fintech
- Tax
website: https://www.taxjar.com
---
