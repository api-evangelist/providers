---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Noms Agentic Access
  operation_count: 11
  slug: noms-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: REST API for nutrition data covering 3.7M foods and 298K brands.
  name: Noms API
  slug: noms-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: The brand catalog — the names foods are sold under, and the `/v1/brands/{id}` handle each `brand_id` points at.
  name: Noms Brands API
  phrasing_intents:
  - id: brandsListBrands
    intent: List food brands
    question: Which food brands are in the Noms database?
  - id: brandsGetBrand
    intent: Get a food brand
    question: What does a single food brand record contain?
  phrasing_ops: 2
  slug: noms-brands-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: The canonical food-group catalog.
  name: Noms Food Groups API
  phrasing_intents:
  - id: foodGroupsListFoodGroups
    intent: List food groups
    question: What food groups are in the Noms catalog?
  - id: foodGroupsGetFoodGroup
    intent: Get a food group
    question: What does a particular food group code mean?
  phrasing_ops: 2
  slug: noms-foodgroups-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: The food catalog. Search, filter, sort, and embed related brand / food-group / nutrient detail via `include=`.
  name: Noms Foods API
  phrasing_intents:
  - id: foodsListFoods
    intent: Browse the food catalog
    question: What foods are in the Noms catalog?
  - id: foodsGetFood
    intent: Get a food by id
    question: How do I look up one food by its short-id?
  phrasing_ops: 2
  slug: noms-foods-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: Read and set your account's market. Free-tier accounts serve one chosen market, shared by every key they own; set it before querying foods (paid plans serve all markets).
  name: Noms Market API
  phrasing_intents:
  - id: marketGetMarket
    intent: Get the account's market selection
    question: Which market is my account currently set to?
  - id: marketSetMarket
    intent: Set the account's market
    question: How do I change my account's market?
  phrasing_ops: 2
  slug: noms-market-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: The canonical nutrient catalog (codes, units, hierarchy).
  name: Noms Nutrients API
  phrasing_intents:
  - id: nutrientsListNutrients
    intent: List nutrients
    question: Which nutrients are in the food database?
  - id: nutrientsGetNutrient
    intent: Get a nutrient
    question: How do I look up one nutrient by code?
  phrasing_ops: 2
  slug: noms-nutrients-api
- baseURL: https://api.noms.sh/v1
  baseurl_source: declared
  description: Your **account's** usage against its quota for the current window — the total across every key you hold, which is what enforcement compares against. Poll it to see where you stand before hitting the l
  name: Noms Usage API
  phrasing_intents:
  - id: usageUsage
    intent: Check current API usage and quota
    question: How many API requests have I used this window against my quota?
  phrasing_ops: 1
  slug: noms-usage-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/noms/capabilities/noms-capability-edges.yml
  title: Noms Business Capability Map
  type: CapabilityMap
  url: capabilities/noms-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/noms/agentic-access/noms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noms-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/noms/rate-limits/noms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noms/plans/noms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noms-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noms/rules/noms-rules.yml
  title: ''
  type: Spectral
  url: rules/noms-rules.yml
- group: design
  href: https://artifacts.apis.io/noms/json-ld/noms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noms-context.jsonld
- group: design
  href: https://artifacts.apis.io/noms/vocabulary/noms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noms/data-model/noms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noms-data-model.yml
- group: design
  href: https://artifacts.apis.io/noms/conventions/noms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noms-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noms/security/noms-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/noms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noms/authentication/noms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noms-authentication.yml
- group: design
  href: https://artifacts.apis.io/noms/errors/noms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noms/conformance/noms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noms/llms/noms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noms-llms.txt
- group: auth
  href: https://artifacts.apis.io/noms/well-known/noms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noms-security.txt
- group: agent
  href: https://artifacts.apis.io/noms/well-known/noms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noms-well-known.yml
- group: other
  href: https://artifacts.apis.io/noms/hosts/noms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noms-hosts.yml
- group: other
  href: https://artifacts.apis.io/noms/vendors/noms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noms-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://noms.sh/login
- group: docs
  title: ''
  type: APIReference
  url: https://noms.sh/llms.txt
- group: auth
  href: https://artifacts.apis.io/noms/security/noms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noms/security/noms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noms.sh
- group: docs
  title: ''
  type: Documentation
  url: https://noms.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://noms.sh/docs/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://noms.sh/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://noms.sh/pricing
- group: start
  title: ''
  type: Signup
  url: https://noms.sh/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noms.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noms.sh/privacy
- group: operate
  title: ''
  type: Support
  url: https://noms.sh/docs/support
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/noms-sh/noms-api/collection/r0dxcen/noms-api
created: '2026-09-28'
description: Noms provides a comprehensive nutrition data API covering 3.7 million foods and 298,000 brands across 230 countries. The service offers detailed nutrient information, barcode lookup, and food images, all accessible via a RESTful interface. It includes a free tier with no credit card required, extensive documentation, and support resources to help developers integrate nutritional data into applications.
finops:
- has_sources: true
  method: derived
  name: Noms Finops
  primary_unit: ''
  service_category: ''
  slug: noms-finops
  template: true
image: https://noms.sh/og-image.png
jsonld:
- class_count: 27
  name: Noms Context
  property_count: 51
  slug: noms-context
layout: provider
modified: '2026-09-28'
name: Noms
nav: Providers
network: true
overview: 'Noms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Brands API, Food Groups API, Foods API, and 4 more. Tagged areas include Company, Nutrition, Food, Data, and Health.


  The Noms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noms'' developer surface includes authentication, API reference, documentation, getting-started guide, pricing, signup flow, support, and 25 more developer resources.'
plans:
- name: Noms Plans Pricing
  plan_count: 4
  slug: noms-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Noms Rate Limits
  slug: noms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Noms API Rules
  rule_count: 18
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 0
  slug: noms-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.0
    catalog_earned_first_party: 24.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 19.7
    contract_quality: 77.4
    developer_ergonomics: 26.7
    discoverability: 83.9
    operational_transparency: 38.1
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/noms/noms-2026-10-11T111622.png
security:
- kind: authentication
  name: Noms Authentication
  slug: noms-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Noms Domain Security
  slug: noms-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Noms Vulnerability Disclosure
  slug: noms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: noms
tags:
- Company
- Nutrition
- Food
- Data
- Health
website: https://noms.sh
---
