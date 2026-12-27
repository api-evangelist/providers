---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Fake Store API Agentic Access
  operation_count: 16
  slug: fake-store-api-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://fakestoreapi.com
  baseurl_source: spec
  description: Authentication operations.
  name: Fake Store API Auth API
  slug: fake-store-api-auth-api
- baseURL: https://fakestoreapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: Shopping cart operations.
  name: Fake Store API Carts API
  slug: fake-store-api-carts-api
- baseURL: https://fakestoreapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: Product catalog operations.
  name: Fake Store API Products API
  slug: fake-store-api-products-api
- baseURL: https://fakestoreapi.com
  baseurl_source: spec
  conformant_ops: 2
  description: User account operations.
  name: Fake Store API Users API
  slug: fake-store-api-users-api
artifact_total: 15
collections:
- collection_type: open
  name: Fake Store Auth API
  slug: open-fake-store-api-auth-api
- collection_type: open
  name: Fake Store Auth Carts API
  slug: open-fake-store-api-carts-api
- collection_type: open
  name: Fake Store Auth Products API
  slug: open-fake-store-api-products-api
- collection_type: open
  name: Fake Store Auth Users API
  slug: open-fake-store-api-users-api
- collection_type: open
  name: Fake Store API
  slug: open-fake-store-api
common:
- group: commercial
  href: https://artifacts.apis.io/fake-store-api/plans/fake-store-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fake-store-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fake-store-api/rate-limits/fake-store-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fake-store-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fake-store-api/finops/fake-store-api-finops.yml
  title: ''
  type: FinOps
  url: finops/fake-store-api-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/keikaavousi/fake-store-api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/keikaavousi/fake-store-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/fake-store-api/agentic-access/fake-store-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fake-store-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fake-store-api/security/fake-store-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fake-store-api-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fake-store-api
- group: company
  title: ''
  type: Website
  url: https://fakestoreapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fakestoreapi.com/docs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/keikaavousi/fake-store-api
- group: commercial
  href: https://artifacts.apis.io/fake-store-api/data-license/fake-store-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fake-store-api-data-license.yml
created: '2025-02-24'
description: Fake Store API is a tool that allows users to access a database of fake products, customers, and orders. Users can use the API to generate test data for their e-commerce applications or to practice integrating with external APIs. The Fake Store API provides a simple and easy-to-use interface for retrieving information such as product details, customer information, and order history.
finops:
- has_sources: false
  method: generated
  name: Fake Store API Finops
  primary_unit: request
  service_category: API
  slug: fake-store-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fake-store-api.png
layout: provider
modified: '2026-05-19'
name: Fake Store API
nav: Providers
network: true
overview: 'Fake Store API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Carts API, Products API, and 1 more. Tagged areas include Customers, Fake Data, Order, Product, and Synthetic Data.


  The Fake Store API catalog on APIs.io includes 1 Spectral governance ruleset.


  Fake Store API''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Fake Store API Plans Pricing
  plan_count: 3
  slug: fake-store-api-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Fake Store API Rate Limits
  slug: fake-store-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Fake Store API API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: fake-store-api-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: -2.82
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 63.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fake-store-api/fake-store-api-2026-06-20T181017.png
security:
- kind: domain-security
  name: Fake Store API Domain Security
  slug: fake-store-api-domain-security
  summary_line: TLSv1.3
slug: fake-store-api
tags:
- Customers
- Fake Data
- Order
- Product
- Synthetic Data
website: https://fakestoreapi.com/
---
