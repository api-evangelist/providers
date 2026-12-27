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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FoodData Central Agentic Access
  operation_count: 9
  slug: fooddata-central-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: National Nutrient Database for Standard Reference
  name: FoodData Central
  slug: fooddata-central
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: declared
  description: endpoints to retrieve nutrient data
  name: FoodData Central FDC API
  slug: fooddata-fdc-api
artifact_total: 17
collections:
- collection_type: open
  name: Food Data Central FDC API
  slug: open-fooddata-central-fdc-api
common:
- group: auth
  href: https://artifacts.apis.io/fooddata-central/security/fooddata-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fooddata-central-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fdc.nal.usda.gov/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  href: https://artifacts.apis.io/fooddata-central/agentic-access/fooddata-central-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fooddata-central-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fooddata-central/security/fooddata-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fooddata-central-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fooddata-central/authentication/fooddata-central-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fooddata-central-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://fdc.nal.usda.gov/api-guide
- group: start
  title: ''
  type: Portal
  url: https://fdc.nal.usda.gov/
- group: start
  title: ''
  type: Signup
  url: https://fdc.nal.usda.gov/api-key-signup
- group: company
  title: ''
  type: About
  url: https://fdc.nal.usda.gov/about-us
- group: operate
  title: ''
  type: Contact
  url: https://fdc.nal.usda.gov/contact
- group: operate
  title: ''
  type: FAQ
  url: https://fdc.nal.usda.gov/faq
- group: other
  title: ''
  type: DataDownload
  url: https://fdc.nal.usda.gov/download-datasets
- group: operate
  title: ''
  type: ChangeLog
  url: https://fdc.nal.usda.gov/log
- group: other
  title: ''
  type: X
  url: https://twitter.com/usda_ars
- group: commercial
  href: https://artifacts.apis.io/fooddata-central/plans/fooddata-central-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fooddata-central-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fooddata-central/rate-limits/fooddata-central-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fooddata-central-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fooddata-central/finops/fooddata-central-finops.yml
  title: ''
  type: FinOps
  url: finops/fooddata-central-finops.yml
- group: agent
  href: https://artifacts.apis.io/fooddata-central/agentic-access/fooddata-central-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fooddata-central-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fooddata-central/security/fooddata-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fooddata-central-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fooddata-central/authentication/fooddata-central-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fooddata-central-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/fooddata-central/plans/fooddata-central-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fooddata-central-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fooddata-central/rate-limits/fooddata-central-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fooddata-central-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fooddata-central/finops/fooddata-central-finops.yml
  title: ''
  type: FinOps
  url: finops/fooddata-central-finops.yml
created: '2026-05-28'
description: National Nutrient Database for Standard Reference
examples:
- key_count: 4
  name: Get Food By Fdc Id
  slug: get-food-by-fdc-id
- key_count: 4
  name: Get Foods Batch
  slug: get-foods-batch
- key_count: 4
  name: Search Foods
  slug: search-foods
finops:
- has_sources: false
  method: generated
  name: FoodData Central Finops
  primary_unit: ''
  service_category: ''
  slug: fooddata-central-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fooddata-central.png
json_schemas:
- name: FoodItem
  property_count: 0
  slug: food-item
- name: FoodSearchCriteria
  property_count: 7
  slug: search-criteria
- name: SearchResult
  property_count: 5
  slug: search-result
jsonld:
- class_count: 14
  name: Fooddata Central Context
  property_count: 39
  slug: fooddata-central-context
layout: provider
modified: '2026-05-28'
name: FoodData Central
nav: Providers
network: true
overview: 'FoodData Central publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FDC API, and 1 more. Tagged areas include Health and Public APIs.


  The FoodData Central catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FoodData Central''s developer surface includes authentication, documentation, developer portal, signup flow, FAQ, changelog, and 18 more developer resources.'
plans:
- name: FoodData Central Plans Pricing
  plan_count: 3
  slug: fooddata-central-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: FoodData Central Rate Limits
  slug: fooddata-central-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: FoodData Central — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fooddata-central-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 12.1
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 61.6
    developer_ergonomics: 30.2
    discoverability: 39.3
    operational_transparency: 21.4
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fooddata-central/fooddata-central-2026-06-20T181402.png
security:
- kind: authentication
  name: FoodData Central Authentication
  slug: fooddata-central-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FoodData Central Domain Security
  slug: fooddata-central-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: fooddata-central
tags:
- Health
- Public APIs
website: https://fdc.nal.usda.gov/
---
