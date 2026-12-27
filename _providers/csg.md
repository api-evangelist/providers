---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: CSG Systems Agentic Access
  operation_count: 12
  slug: csg-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: Forte.js is a JavaScript library for secure browser-based payment tokenization. It enables web applications to collect and tokenize payment card data client-side before submitting to Forte's payment A
  name: CSG Forte.js
  slug: csg-forte-js
- description: The Forte React Native SDK enables mobile application developers to integrate payment processing capabilities into iOS and Android apps built with React Native.
  name: CSG Forte React Native SDK
  slug: csg-forte-react-native-sdk
- description: CSG Singleview is a comprehensive convergent billing and revenue management platform designed for communication service providers. APIs enable subscriber billing, usage rating, invoice generation, and
  name: CSG Singleview Billing API
  slug: csg-singleview-api
- baseURL: https://api.forte.net/v3
  baseurl_source: declared
  description: Customer record management
  name: CSG Systems Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers at a location
    question: Which customers are registered at my location?
  - id: createCustomer
    intent: Create a customer record
    question: How do I add a new customer to store their card?
  - id: getCustomer
    intent: Get a customer's details
    question: What payment methods are stored for a customer?
  - id: updateCustomer
    intent: Update a customer record
    question: Can I change a customer's email or phone number?
  - id: deleteCustomer
    intent: Delete a customer and their payment methods
    question: How do I permanently remove a customer and all their stored cards?
  phrasing_ops: 5
  slug: csg-customers-api
- baseURL: https://api.forte.net/v3
  baseurl_source: declared
  description: Payment method tokenization and management
  name: CSG Systems Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List stored payment methods
    question: Which credit cards and eChecks are saved at my location?
  - id: createPaymentMethod
    intent: Tokenize a card or eCheck for reuse
    question: How do I save a customer's card so I can charge it later?
  phrasing_ops: 2
  slug: csg-payment-methods-api
- baseURL: https://api.forte.net/v3
  baseurl_source: declared
  description: Settlement query and reconciliation
  name: CSG Systems Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: List settlements for a location
    question: How much did my location settle last month?
  phrasing_ops: 1
  slug: csg-settlements-api
- baseURL: https://api.forte.net/v3
  baseurl_source: declared
  description: Payment transaction processing (credit card, echeck, scheduled)
  name: CSG Systems Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions at a location
    question: Which transactions were processed at one of my locations last month?
  - id: createTransaction
    intent: Process a payment transaction
    question: How do I charge a customer's card or echeck through the API?
  - id: getTransaction
    intent: Get a transaction's details
    question: What are the full details of a specific transaction?
  - id: updateTransaction
    intent: Void, capture or credit a transaction
    question: How do I capture an authorization I already took?
  phrasing_ops: 4
  slug: csg-transactions-api
artifact_total: 23
collections:
- collection_type: open
  name: CSG Forte REST Customers API
  slug: open-csg-customers-api
- collection_type: open
  name: CSG Forte REST API
  slug: open-csg-forte-rest
- collection_type: open
  name: CSG Forte REST Customers Payment Methods API
  slug: open-csg-payment-methods-api
- collection_type: open
  name: CSG Forte REST Customers Settlements API
  slug: open-csg-settlements-api
- collection_type: open
  name: CSG Forte REST Customers Transactions API
  slug: open-csg-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/csg/plans/csg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/csg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/csg/rate-limits/csg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/csg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/csg/finops/csg-finops.yml
  title: ''
  type: FinOps
  url: finops/csg-finops.yml
- group: other
  href: https://artifacts.apis.io/csg/capabilities/csg-capability-edges.yml
  title: CSG Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/csg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/csg/agentic-access/csg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/csg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/csg/security/csg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/csg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/csg/security/csg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/csg/authentication/csg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/csg-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/csg-i
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/csg-
- group: company
  title: ''
  type: Website
  url: https://www.csgi.com/
- group: docs
  href: https://artifacts.apis.io/csg/openapi/_original/csg-forte-rest-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/csg-forte-rest-openapi.yml
- group: docs
  href: https://artifacts.apis.io/csg/json-schema/csg-forte-transaction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/csg-forte-transaction-schema.json
- group: design
  href: https://artifacts.apis.io/csg/json-ld/csg-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/csg-context.jsonld
- group: design
  href: https://artifacts.apis.io/csg/rules/csg-forte-rules.yml
  title: ''
  type: SpectralRules
  url: rules/csg-forte-rules.yml
- group: design
  href: https://artifacts.apis.io/csg/vocabulary/csg-forte-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/csg-forte-vocabulary.yml
- group: start
  title: ''
  type: Portal
  url: https://www.forte.net/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.forte.net/
- group: docs
  title: ''
  type: Reference
  url: https://restdocs.forte.net/
- group: operate
  title: ''
  type: Support
  url: https://support.forte.net/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forte.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.forte.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.forte.net/test-account-setup/
- group: company
  title: ''
  type: Blog
  url: https://developers.forte.net/feed/
created: '2026-03-18'
description: CSG is a global provider of customer engagement, revenue management, and payments solutions enabling communications, media, and entertainment companies to monetize and digitally enable customer experiences. CSG's developer surface includes the CSG Forte payments REST API, Forte.js client-side tokenization library, the Forte React Native SDK, and the Singleview convergent billing platform.
finops:
- has_sources: true
  method: generated
  name: CSG Systems Finops
  primary_unit: ''
  service_category: Billing & Revenue Management
  slug: csg-finops
  template: false
json_schemas:
- name: CSG Forte Payment Transaction
  property_count: 17
  slug: csg-forte-transaction
jsonld:
- class_count: 11
  name: Csg Context
  property_count: 19
  slug: csg-context
layout: provider
modified: '2026-05-19'
name: CSG Systems
nav: Providers
network: true
overview: 'CSG Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Customers API, Payment Methods API, Settlements API, and 4 more. Tagged areas include Billing, Customer Engagement, Payments, Revenue Management, and Telecommunications.


  The CSG Systems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CSG Systems'' developer surface includes authentication, developer portal, documentation, support, changelog, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: CSG Systems Plans Pricing
  plan_count: 1
  slug: csg-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: CSG Systems Rate Limits
  slug: csg-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: CSG Systems — forte rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: csg-forte-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CSG Systems — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: csg-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.4
    catalog_earned_first_party: 0.0
    catalog_gap: 50.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 69.6
    developer_ergonomics: 69.8
    discoverability: 62.5
    operational_transparency: 47.6
  previous_composite: 47.1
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
    regime: Telecommunications
    regime_id: telecommunications
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/csg/csg-2026-06-20T175316.png
security:
- kind: authentication
  name: CSG Systems Authentication
  slug: csg-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CSG Systems Domain Security
  slug: csg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CSG Systems Vulnerability Disclosure
  slug: csg-vulnerability-disclosure
  summary_line: no policy recorded
slug: csg
tags:
- Billing
- Customer Engagement
- Payments
- Revenue Management
- Telecommunications
website: https://www.csgi.com/
---
