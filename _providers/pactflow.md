---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Ai API from PactFlow — 1 operation(s) for ai.
  name: PactFlow AI API
  phrasing_intents:
  - id: get_ai_get_sh
    intent: Fetch the AI script
    question: Where is the AI script located?
  phrasing_ops: 1
  slug: pactflow-ai-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Drift API from PactFlow — 1 operation(s) for drift.
  name: PactFlow Drift API
  phrasing_intents:
  - id: get_drift_latest_latestid
    intent: Download the latest drift binary
    question: Where do I download the latest PactFlow drift binary?
  phrasing_ops: 1
  slug: pactflow-drift-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Orders API from PactFlow — 1 operation(s) for orders.
  name: PactFlow Orders API
  phrasing_intents:
  - id: get_orders
    intent: List orders
    question: What orders have been placed?
  phrasing_ops: 1
  slug: pactflow-orders-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Pact Foundation API from PactFlow — 1 operation(s) for pact foundation.
  name: PactFlow Pact Foundation API
  phrasing_intents:
  - id: get_pact_foundation_pact_ruby_standalone_releases_download_v1_89_00_v18900id
    intent: Download a Pact standalone release
    question: Where do I download the Pact standalone Ruby package?
  phrasing_ops: 1
  slug: pactflow-pact-foundation-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Pacts API from PactFlow — 1 operation(s) for pacts.
  name: PactFlow Pacts API
  phrasing_intents:
  - id: get_pacts_provider_ProviderApp_consumer_ConsumerApp_latest_stub_products
    intent: Get the latest pact for an app pairing
    question: What does the latest pact between my provider and consumer app look like?
  phrasing_ops: 1
  slug: pactflow-pacts-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Product API from PactFlow — 1 operation(s) for product.
  name: PactFlow Product API
  phrasing_intents:
  - id: get_product_id
    intent: Get a product's incompatibility error details
    question: What incompatibility errors does a product have?
  phrasing_ops: 1
  slug: pactflow-product-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Products API from PactFlow — 2 operation(s) for products.
  name: PactFlow Products API
  phrasing_intents:
  - id: get_products
    intent: List all products
    question: Which products are available to list?
  - id: post_products
    intent: Create a product
    question: How do I add a new product with an ID, name, type and price?
  - id: get_products_id
    intent: Get a product
    question: What are the details of one product?
  phrasing_ops: 3
  slug: pactflow-products-api
- baseURL: https://download.pactflow.io
  baseurl_source: declared
  description: The Test API from PactFlow — 2 operation(s) for test.
  name: PactFlow Test API
  phrasing_intents:
  - id: post_test_reset
    intent: Reset test state
    question: How do I wipe PactFlow test state back to the start?
  - id: post_test_setup_operationid
    intent: Set up test state for an operation
    question: How do I prepare test state for a specific operation?
  phrasing_ops: 2
  slug: pactflow-test-api
artifact_total: 22
asyncapis:
- description: ''
  name: Pactflow Webhooks
  slug: pactflow-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pactflow/plans/pactflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pactflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pactflow/rules/pactflow-rules.yml
  title: ''
  type: Spectral
  url: rules/pactflow-rules.yml
- group: design
  href: https://artifacts.apis.io/pactflow/json-ld/pactflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pactflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/pactflow/vocabulary/pactflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pactflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pactflow/asyncapi/pactflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pactflow-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pactflow/data-model/pactflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pactflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pactflow/changelog/pactflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pactflow-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pactflow.io/security/
- group: design
  href: https://artifacts.apis.io/pactflow/conformance/pactflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pactflow-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pactflow/well-known/pactflow-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pactflow-status-security.txt
- group: agent
  href: https://artifacts.apis.io/pactflow/well-known/pactflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pactflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/pactflow/hosts/pactflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pactflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/pactflow/vendors/pactflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pactflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/pactflow/packages/pactflow-packages.yml
  title: ''
  type: SDKs
  url: packages/pactflow-packages.yml
- group: build
  href: https://artifacts.apis.io/pactflow/packages/pactflow-packages.yml
  title: ''
  type: Packages
  url: packages/pactflow-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://pactflow.io/blog/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pactflow.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: http://status.pactflow.io/
- group: auth
  title: ''
  type: Security
  url: https://pactflow.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/pactflow/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pactflow.io/privacy
- group: auth
  href: https://artifacts.apis.io/pactflow/security/pactflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pactflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pactflow/security/pactflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pactflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pactflow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://support.smartbear.com/swagger/contract-testing/docs/en/user-guide/getting-started-with.html
- group: company
  title: ''
  type: Blog
  url: https://pactflow.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pactflow.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pactflow.io/demo
- group: other
  href: https://artifacts.apis.io/pactflow/compliance/pactflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pactflow-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pactflow/pactflow-agent-skills
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on pactflow.io or its subdomains.
  evidence:
  - status: 404
    url: https://pactflow.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: PactFlow provides a comprehensive contract testing platform that enables developers and QA teams to create, verify, and maintain consumer-driven contracts for APIs and microservices. Built on the Pact framework and backed by SmartBear, PactFlow offers hosted Pact Broker services, CI/CD integrations, detailed reporting, and enterprise features such as role‑based access, audit logs, and compliance support. It helps organizations ensure reliable API interactions, reduce integration bugs, and accelerate delivery pipelines.
finops:
- has_sources: true
  method: derived
  name: PactFlow Finops
  primary_unit: seat
  service_category: ''
  slug: pactflow-finops
  template: false
image: https://pactflow.io/assets/img/pactflow/pactflow-og.png
json_schemas:
- name: GetProductIdResponse
  property_count: 4
  slug: pactflow-get-product-id-response
- name: GetProductsIdResponse
  property_count: 5
  slug: pactflow-get-products-id-response
- name: GetProductsResponse
  property_count: 5
  slug: pactflow-get-products-response
- name: PostProductsRequest
  property_count: 5
  slug: pactflow-post-products-request
- name: PostProductsResponse
  property_count: 5
  slug: pactflow-post-products-response
- name: PostTestSetupOperationidResponse
  property_count: 1
  slug: pactflow-post-test-setup-operationid-response
jsonld:
- class_count: 7
  name: Pactflow Context
  property_count: 10
  slug: pactflow-context
layout: provider
modified: '2026-10-03'
name: PactFlow
nav: Providers
network: true
overview: 'PactFlow is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including AI API, Drift API, Orders API, and 5 more. Tagged areas include Company, API Testing, Contract Testing, Microservices, and CI/CD.


  The PactFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PactFlow''s developer surface includes changelog, documentation, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: PactFlow Plans Pricing
  plan_count: 4
  slug: pactflow-plans-pricing
- name: PactFlow Price Estimates
  plan_count: 0
  slug: pactflow-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: PactFlow API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: pactflow-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.39
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 33.4
    developer_ergonomics: 24.9
    discoverability: 82.1
    operational_transparency: 50.0
  previous_composite: 48.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pactflow/pactflow-2026-11-03T140851.png
security:
- kind: domain-security
  name: PactFlow Domain Security
  slug: pactflow-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: PactFlow Trust Center
  slug: pactflow-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
slug: pactflow
tags:
- Company
- API Testing
- Contract Testing
- Microservices
- CI/CD
website: https://pactflow.io/
---
