---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Runa Agentic Access
  operation_count: 10
  slug: runa-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Retrieve account balance by currency.
  name: Runa Balance API
  slug: runa-balance-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Create, retrieve, list, and estimate digital reward orders.
  name: Runa Orders API
  slug: runa-orders-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Browse the Runa product catalog by name, category, or country.
  name: Runa Products API
  slug: runa-products-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Utility endpoints for connectivity testing.
  name: Runa Utilities API
  slug: runa-utilities-api
artifact_total: 38
asyncapis:
- description: ''
  name: Runa Webhooks
  slug: runa-webhooks
collections:
- collection_type: postman
  name: Runa Payouts Balance API
  slug: postman-runa-balance-api
- collection_type: postman
  name: Runa Payouts Balance Orders API
  slug: postman-runa-orders-api
- collection_type: postman
  name: Runa Payouts Balance Products API
  slug: postman-runa-products-api
- collection_type: postman
  name: Runa Payouts Balance Utilities API
  slug: postman-runa-utilities-api
- collection_type: open
  name: Runa Payouts Balance API
  slug: open-runa-balance-api
- collection_type: open
  name: Runa Payouts Balance Orders API
  slug: open-runa-orders-api
- collection_type: open
  name: Runa Payouts API
  slug: open-runa-payouts-api
- collection_type: open
  name: Runa Payouts Balance Products API
  slug: open-runa-products-api
- collection_type: open
  name: Runa Payouts Balance Utilities API
  slug: open-runa-utilities-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runa.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runa.io/privacy
- group: design
  href: https://artifacts.apis.io/runa/rules/runa-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/runa-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/runa/rules/runa-rules.yml
  title: ''
  type: Spectral
  url: rules/runa-rules.yml
- group: design
  href: https://artifacts.apis.io/runa/rules/runa-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/runa-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/runa/json-ld/runa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runa-context.jsonld
- group: design
  href: https://artifacts.apis.io/runa/vocabulary/runa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runa/asyncapi/runa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runa-webhooks.yml
- group: design
  href: https://artifacts.apis.io/runa/data-model/runa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runa-data-model.yml
- group: operate
  href: https://artifacts.apis.io/runa/changelog/runa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runa-changelog.yml
- group: design
  href: https://artifacts.apis.io/runa/conventions/runa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runa-conventions.yml
- group: design
  href: https://artifacts.apis.io/runa/conventions/runa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runa-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runa.io/
- group: design
  href: https://artifacts.apis.io/runa/errors/runa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runa/conformance/runa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runa/llms/runa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runa-llms.txt
- group: other
  href: https://artifacts.apis.io/runa/a2a/runa-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/runa-a2a.yml
- group: agent
  href: https://artifacts.apis.io/runa/well-known/runa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runa-well-known.yml
- group: other
  href: https://artifacts.apis.io/runa/hosts/runa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runa-hosts.yml
- group: other
  href: https://artifacts.apis.io/runa/vendors/runa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runa-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runa.io/
- group: company
  title: ''
  type: Newsroom
  url: https://runa.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.runa.io/changelog/api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.runa.io/welcome
- group: commercial
  href: https://artifacts.apis.io/runa/plans/runa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runa/rate-limits/runa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runa/finops/runa-finops.yml
  title: ''
  type: FinOps
  url: finops/runa-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.runa.io/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/runa/overview
- group: agent
  href: https://artifacts.apis.io/runa/agentic-access/runa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runa/security/runa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runa/security/runa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runa/authentication/runa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runa-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runapayouts
- group: start
  title: ''
  type: Portal
  url: https://developer.runa.io/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.runa.io/docs/getting-an-api-key
- group: start
  title: ''
  type: Signup
  url: https://app.runa.io/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.runa.io/docs/playground
- group: docs
  title: ''
  type: Documentation
  url: https://developer.runa.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.runa.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://runa.io/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.runa.io/llms.txt
coverage:
  checked: '2026-12-12'
  detail: Documentation is rendered via Mintlify JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.runa.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-08'
description: Runa is a global digital payouts platform that enables businesses to automate digital reward and gift card distribution through a single API. The platform provides access to over 5,000 gift cards and payout options across 190+ countries, supporting B2C payments, employee rewards, customer incentives, and loyalty programs. The Runa API supports synchronous and asynchronous order modes, balance management, product catalog browsing, and webhook-based event notifications for order completions.
examples:
- key_count: 2
  name: Runa Create Order Example
  slug: runa-create-order-example
- key_count: 2
  name: Runa Get Balance Example
  slug: runa-get-balance-example
finops:
- has_sources: false
  method: generated
  name: Runa Finops
  primary_unit: request
  service_category: API
  slug: runa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runa.png
json_schemas:
- name: Balance
  property_count: 2
  slug: runa-balance
- name: Category
  property_count: 2
  slug: runa-category
- name: Country
  property_count: 2
  slug: runa-country
- name: CreateOrderRequest
  property_count: 2
  slug: runa-create-order-request
- name: EstimateOrderRequest
  property_count: 2
  slug: runa-estimate-order-request
- name: OrderEstimate
  property_count: 4
  slug: runa-order-estimate
- name: Runa Order
  property_count: 6
  slug: runa-order
- name: Pagination
  property_count: 4
  slug: runa-pagination
- name: Product
  property_count: 8
  slug: runa-product
json_structures:
- name: Runa Structure
  property_count: 0
  slug: runa-structure
jsonld:
- class_count: 5
  name: Runa Context
  property_count: 14
  slug: runa-context
layout: provider
modified: '2026-05-19'
name: Runa
nav: Providers
network: true
overview: 'Runa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Balance API, Orders API, Products API, and 1 more. Tagged areas include Gift Cards, Rewards, Payments, Incentives, and Payouts.


  The Runa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Runa''s developer surface includes changelog, API reference, authentication, developer portal, signup flow, sandbox, documentation, and 36 more developer resources.'
plans:
- name: Runa Plans Pricing
  plan_count: 3
  slug: runa-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Runa Rate Limits
  slug: runa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Runa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: runa-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Runa API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: runa-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Runa API Rules
  rule_count: 18
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 15
  slug: runa-spectral-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 19.5
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.14
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 76.3
    developer_ergonomics: 61.0
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runa/runa-2026-06-20T193249.png
security:
- kind: authentication
  name: Runa Authentication
  slug: runa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Runa Domain Security
  slug: runa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Runa Trust Center
  slug: runa-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: runa-create-order
  slug: runa-create-order
  url: https://artifacts.apis.io/runa/skills/runa-create-order.md
slug: runa
tags:
- Gift Cards
- Rewards
- Payments
- Incentives
- Payouts
- Loyalty & Incentives
website: https://www.runa.io/
---
