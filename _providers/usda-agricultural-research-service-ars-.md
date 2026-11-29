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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: USDA Agricultural Research Service (ARS) Agentic Access
  operation_count: 12
  slug: usda-agricultural-research-service-ars--agentic-access
  summary_line: 12 operations
api_count: 2
apis:
- baseURL: https://data.nal.usda.gov
  baseurl_source: spec
  description: Dataset metadata search and retrieval
  name: USDA Agricultural Research Service (ARS) Datasets API
  slug: usda-agricultural-research-service-ars--datasets-api
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: spec
  description: Search foods by keywords or other criteria
  name: USDA Agricultural Research Service (ARS) Food Search API
  slug: usda-agricultural-research-service-ars--food-search-api
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: spec
  description: Retrieve food records by FDC ID
  name: USDA Agricultural Research Service (ARS) Foods API
  slug: usda-agricultural-research-service-ars--foods-api
artifact_total: 21
collections:
- collection_type: open
  name: USDA Ag Data Commons CKAN Datasets API
  slug: open-usda-agricultural-research-service-ars--datasets-api
- collection_type: open
  name: USDA Ag Data Commons CKAN Datasets Food Search API
  slug: open-usda-agricultural-research-service-ars--food-search-api
- collection_type: open
  name: USDA Ag Data Commons CKAN Datasets Foods API
  slug: open-usda-agricultural-research-service-ars--foods-api
- collection_type: open
  name: USDA Ag Data Commons CKAN API
  slug: open-usda-ars-ag-data-commons
- collection_type: open
  name: USDA FoodData Central API
  slug: open-usda-ars-fooddata-central
common:
- group: commercial
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/plans/usda-agricultural-research-service-ars--plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usda-agricultural-research-service-ars--plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/rate-limits/usda-agricultural-research-service-ars--rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usda-agricultural-research-service-ars--rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/finops/usda-agricultural-research-service-ars--finops.yml
  title: ''
  type: FinOps
  url: finops/usda-agricultural-research-service-ars--finops.yml
- group: company
  title: ''
  type: Website
  url: https://usda.gov
- group: agent
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/agentic-access/usda-agricultural-research-service-ars--agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usda-agricultural-research-service-ars--agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/security/usda-agricultural-research-service-ars--domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usda-agricultural-research-service-ars--domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usda-agricultural-research-service-ars-/authentication/usda-agricultural-research-service-ars--authentication.yml
  title: ''
  type: Authentication
  url: authentication/usda-agricultural-research-service-ars--authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda-ars
- group: company
  title: ''
  type: Blog
  url: http://www.ars.usda.gov/rss
created: '2024-11-21'
description: The USDA Agricultural Research Service (ARS) is the principal in-house research agency of the US Department of Agriculture. ARS conducts research to develop and implement solutions to agricultural problems that affect Americans every day. Research areas include crop protection, animal health, food safety, natural resource management, sustainable agriculture, and nutrition. ARS provides public data access through FoodData Central (nutrition data) and the Ag Data Commons (agricultural research datasets repository with CKAN/DKAN API).
examples:
- key_count: 2
  name: Usda Ars Search Datasets Example
  slug: usda-ars-search-datasets-example
- key_count: 2
  name: Usda Ars Search Foods Example
  slug: usda-ars-search-foods-example
finops:
- has_sources: false
  method: generated
  name: USDA Agricultural Research Service (ARS) Finops
  primary_unit: request
  service_category: API
  slug: usda-agricultural-research-service-ars--finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usda-agricultural-research-service-ars-.png
json_schemas:
- name: USDA FoodData Central Food Item
  property_count: 11
  slug: usda-ars-food-item
json_structures:
- name: Usda Ars Food Item Structure
  property_count: 0
  slug: usda-ars-food-item-structure
jsonld:
- class_count: 3
  name: Usda Agricultural Research Service Ars Context
  property_count: 17
  slug: usda-agricultural-research-service-ars--context
layout: provider
modified: '2026-09-16'
name: USDA Agricultural Research Service (ARS)
nav: Providers
network: true
overview: 'USDA Agricultural Research Service (ARS) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Datasets API, Food Search API, and Foods API. Tagged areas include Federal Government, Agriculture, Food Safety, Nutrition, and Open Data.


  The USDA Agricultural Research Service (ARS) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  USDA Agricultural Research Service (ARS)''s developer surface includes authentication, engineering blog, and 7 more developer resources.'
plans:
- name: USDA Agricultural Research Service (ARS) Plans Pricing
  plan_count: 3
  slug: usda-agricultural-research-service-ars--plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: USDA Agricultural Research Service (ARS) Rate Limits
  slug: usda-agricultural-research-service-ars--rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: USDA Agricultural Research Service (ARS) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: usda-agricultural-research-service-ars--jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: USDA Agricultural Research Service (ARS) API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 3
  slug: usda-agricultural-research-service-ars--rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 13.3
      score: 10.8
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.4
    developer_ergonomics: 33.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/usda-agricultural-research-service-ars-/usda-agricultural-research-service-ars--2026-06-20T200650.png
security:
- kind: authentication
  name: USDA Agricultural Research Service (ARS) Authentication
  slug: usda-agricultural-research-service-ars--authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: USDA Agricultural Research Service (ARS) Domain Security
  slug: usda-agricultural-research-service-ars--domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: usda-agricultural-research-service-ars-
tags:
- Federal Government
- Agriculture
- Food Safety
- Nutrition
- Open Data
- Research
website: https://usda.gov
---
