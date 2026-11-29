---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    auth_clarity: negotiable
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: TD SYNNEX Agentic Access
  operation_count: 34
  slug: td-synnex-agentic-access
  summary_line: 34 operations · 14 acting
api_count: 1
apis:
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: TD SYNNEX Authentication API
  slug: td-synnex-authentication-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Shopping cart item management
  name: TD SYNNEX Cart Items API
  slug: td-synnex-cart-items-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Shopping cart management
  name: TD SYNNEX Carts API
  slug: td-synnex-carts-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Customer cloud provider account linking
  name: TD SYNNEX Cloud Providers API
  slug: td-synnex-cloud-providers-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: End customer account management
  name: TD SYNNEX Customers API
  slug: td-synnex-customers-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Order creation and management
  name: TD SYNNEX Orders API
  slug: td-synnex-orders-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Technology product catalog browsing
  name: TD SYNNEX Products API
  slug: td-synnex-products-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Vendor provisioning template management
  name: TD SYNNEX Provisioning API
  slug: td-synnex-provisioning-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Business intelligence and reporting
  name: TD SYNNEX Reports API
  slug: td-synnex-reports-api
- baseURL: https://ion.tdsynnex.com
  baseurl_source: declared
  description: Cloud subscription management
  name: TD SYNNEX Subscriptions API
  slug: td-synnex-subscriptions-api
artifact_total: 36
collections:
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication API
  slug: open-td-synnex-authentication-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Cart Items API
  slug: open-td-synnex-cart-items-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Carts API
  slug: open-td-synnex-carts-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Cloud Providers API
  slug: open-td-synnex-cloud-providers-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Customers API
  slug: open-td-synnex-customers-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Orders API
  slug: open-td-synnex-orders-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Products API
  slug: open-td-synnex-products-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Provisioning API
  slug: open-td-synnex-provisioning-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Reports API
  slug: open-td-synnex-reports-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner API
  slug: open-td-synnex-streamone-ion
- collection_type: open
  name: TD SYNNEX StreamOne Ion Partner Authentication Subscriptions API
  slug: open-td-synnex-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/td-synnex/plans/td-synnex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/td-synnex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/td-synnex/rate-limits/td-synnex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/td-synnex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/td-synnex/finops/td-synnex-finops.yml
  title: ''
  type: FinOps
  url: finops/td-synnex-finops.yml
- group: other
  href: https://artifacts.apis.io/td-synnex/capabilities/td-synnex-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/td-synnex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/td-synnex/agentic-access/td-synnex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/td-synnex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/td-synnex/security/td-synnex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/td-synnex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/td-synnex/authentication/td-synnex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/td-synnex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/td-synnex/scopes/td-synnex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/td-synnex-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tdsynnex
- group: company
  title: ''
  type: Website
  url: https://www.tdsynnex.com/na/us/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streamone.cloud/
- group: start
  title: ''
  type: Portal
  url: https://www.tdsynnex.com/ion/api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/openapi/td-synnex-streamone-ion-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/vocabulary/td-synnex-vocabulary.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/json-schema/td-synnex-customer-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/json-schema/td-synnex-order-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/json-ld/td-synnex-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/td-synnex/refs/heads/main/rules/td-synnex-rules.yml
created: '2026-03-24'
description: TD SYNNEX is one of the world's largest IT distributors and solutions aggregators, serving over 150,000 resellers, retailers, and other customers in more than 100 countries. The company provides technology distribution, integration, and solutions services. TD SYNNEX offers the StreamOne Ion platform with REST APIs that enable partners to manage cloud subscriptions, customers, orders, and billing through a unified interface supporting multiple cloud vendors. Named NVIDIA EMEA Distributor of the Year 2026.
examples:
- key_count: 2
  name: TD SYNNEX Create Customer Example
  slug: td-synnex-create-customer-example
- key_count: 2
  name: TD SYNNEX Create Order Example
  slug: td-synnex-create-order-example
finops:
- has_sources: true
  method: generated
  name: TD SYNNEX Finops
  primary_unit: ''
  service_category: Technology Distribution
  slug: td-synnex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/td-synnex.png
json_schemas:
- name: TD SYNNEX StreamOne Customer
  property_count: 9
  slug: td-synnex-customer
- name: TD SYNNEX StreamOne Order
  property_count: 9
  slug: td-synnex-order
json_structures:
- name: TD SYNNEX Customer Structure
  property_count: 0
  slug: td-synnex-customer-structure
jsonld:
- class_count: 34
  name: Td Synnex Context
  property_count: 1
  slug: td-synnex-context
layout: provider
modified: '2026-05-19'
name: TD SYNNEX
nav: Providers
network: true
overview: 'TD SYNNEX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Cart Items API, Carts API, and 7 more. Tagged areas include Technology Distribution, IT Distribution, Cloud, Reseller, and Stream One.


  The TD SYNNEX catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TD SYNNEX''s developer surface includes authentication, documentation, developer portal, and 15 more developer resources.'
plans:
- name: TD SYNNEX Plans Pricing
  plan_count: 1
  slug: td-synnex-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: TD SYNNEX Rate Limits
  slug: td-synnex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TD SYNNEX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: td-synnex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: TD SYNNEX API Rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 9
  slug: td-synnex-rules
scopes:
- name: TD SYNNEX Scopes
  scope_count: 2
  slug: td-synnex-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/td-synnex/td-synnex-2026-06-20T194950.png
security:
- kind: authentication
  name: TD SYNNEX Authentication
  slug: td-synnex-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TD SYNNEX Domain Security
  slug: td-synnex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: td-synnex
tags:
- Technology Distribution
- IT Distribution
- Cloud
- Reseller
- Stream One
- Fortune 100
- B2B
website: https://www.tdsynnex.com/na/us/
---
