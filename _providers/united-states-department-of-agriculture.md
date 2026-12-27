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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: United States Department of Agriculture Agentic Access
  operation_count: 15
  slug: united-states-department-of-agriculture-agentic-access
  summary_line: 15 operations
api_count: 4
apis:
- baseURL: https://wcc.sc.egov.usda.gov/awdbRestApi/services/v1
  baseurl_source: contract
  description: Station data retrieval
  name: United States Department of Agriculture Data API
  slug: united-states-department-of-agriculture-data-api
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Food search and retrieval operations
  name: United States Department of Agriculture Foods API
  slug: united-states-department-of-agriculture-foods-api
- baseURL: https://wcc.sc.egov.usda.gov/awdbRestApi/services/v1
  baseurl_source: contract
  description: Water supply forecasts
  name: United States Department of Agriculture Forecasts API
  slug: united-states-department-of-agriculture-forecasts-api
- baseURL: https://api.ers.usda.gov/data/arms
  baseurl_source: contract
  description: Available years, states, reports, and variables
  name: United States Department of Agriculture Metadata API
  slug: united-states-department-of-agriculture-metadata-api
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: declared
  description: Nutrient data and lists
  name: United States Department of Agriculture Nutrients API
  slug: united-states-department-of-agriculture-nutrients-api
- baseURL: https://wcc.sc.egov.usda.gov/awdbRestApi/services/v1
  baseurl_source: contract
  description: Monitoring station metadata and discovery
  name: United States Department of Agriculture Stations API
  slug: united-states-department-of-agriculture-stations-api
- baseURL: https://quickstats.nass.usda.gov/api
  baseurl_source: contract
  description: Agricultural statistics query and retrieval
  name: United States Department of Agriculture Statistics API
  slug: united-states-department-of-agriculture-statistics-api
- baseURL: https://api.ers.usda.gov/data/arms
  baseurl_source: contract
  description: Farm survey data retrieval
  name: United States Department of Agriculture Survey Data API
  slug: united-states-department-of-agriculture-survey-data-api
artifact_total: 35
collections:
- collection_type: open
  name: USDA ERS ARMS Data API
  slug: open-united-states-department-of-agriculture-data-api
- collection_type: open
  name: USDA ERS ARMS Data Foods API
  slug: open-united-states-department-of-agriculture-foods-api
- collection_type: open
  name: USDA ERS ARMS Data Forecasts API
  slug: open-united-states-department-of-agriculture-forecasts-api
- collection_type: open
  name: USDA ERS ARMS Data Metadata API
  slug: open-united-states-department-of-agriculture-metadata-api
- collection_type: open
  name: USDA ERS ARMS Data Nutrients API
  slug: open-united-states-department-of-agriculture-nutrients-api
- collection_type: open
  name: USDA ERS ARMS Data Stations API
  slug: open-united-states-department-of-agriculture-stations-api
- collection_type: open
  name: USDA ERS ARMS Data Statistics API
  slug: open-united-states-department-of-agriculture-statistics-api
- collection_type: open
  name: USDA ERS ARMS Data Survey Data API
  slug: open-united-states-department-of-agriculture-survey-data-api
- collection_type: open
  name: USDA ERS ARMS Data API
  slug: open-usda-ers-arms
- collection_type: open
  name: USDA FoodData Central API
  slug: open-usda-fooddata-central
- collection_type: open
  name: USDA NASS Quick Stats API
  slug: open-usda-nass-quickstats
- collection_type: open
  name: USDA NRCS AWDB Water and Climate REST API
  slug: open-usda-nrcs-awdb
common:
- group: commercial
  href: https://artifacts.apis.io/united-states-department-of-agriculture/plans/united-states-department-of-agriculture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-department-of-agriculture-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-states-department-of-agriculture/rate-limits/united-states-department-of-agriculture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-department-of-agriculture-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-department-of-agriculture/finops/united-states-department-of-agriculture-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-department-of-agriculture-finops.yml
- group: agent
  href: https://artifacts.apis.io/united-states-department-of-agriculture/agentic-access/united-states-department-of-agriculture-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-department-of-agriculture-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-states-department-of-agriculture/security/united-states-department-of-agriculture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-department-of-agriculture-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-states-department-of-agriculture/authentication/united-states-department-of-agriculture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-states-department-of-agriculture-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usda
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda
created: '2024-11-14'
description: The United States Department of Agriculture (USDA) is a federal agency responsible for developing and executing policies related to farming, agriculture, forestry, and food. The USDA works to ensure the sustainability and safety of America's food supply, while also supporting rural development and promoting economic growth in rural communities. USDA provides multiple public APIs including FoodData Central for nutrient data, NASS Quick Stats for agricultural statistics, ERS ARMS for farm economics, and NRCS AWDB for water and climate monitoring data.
examples:
- key_count: 3
  name: Usda Awdb Get Station Data Example
  slug: usda-awdb-get-station-data-example
- key_count: 3
  name: Usda Fdc Search Foods Example
  slug: usda-fdc-search-foods-example
- key_count: 3
  name: Usda Nass Get Statistics Example
  slug: usda-nass-get-statistics-example
finops:
- has_sources: false
  method: generated
  name: United States Department of Agriculture Finops
  primary_unit: request
  service_category: API
  slug: united-states-department-of-agriculture-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-department-of-agriculture.png
json_schemas:
- name: USDA FoodData Central Food Item
  property_count: 10
  slug: usda-fdc-food-item
- name: USDA NASS Agricultural Statistics Record
  property_count: 16
  slug: usda-nass-stat-record
json_structures:
- name: Usda Fdc Food Item Structure
  property_count: 0
  slug: usda-fdc-food-item-structure
jsonld:
- class_count: 4
  name: United States Department Of Agriculture Context
  property_count: 14
  slug: united-states-department-of-agriculture-context
layout: provider
modified: '2026-05-19'
name: United States Department of Agriculture
nav: Providers
network: true
overview: 'United States Department of Agriculture publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data API, Foods API, Forecasts API, and 5 more. Tagged areas include Federal Government, Agriculture, Food Safety, Nutrition, and Rural Development.


  The United States Department of Agriculture catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United States Department of Agriculture''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: United States Department of Agriculture Plans Pricing
  plan_count: 3
  slug: united-states-department-of-agriculture-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: United States Department of Agriculture Rate Limits
  slug: united-states-department-of-agriculture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States Department of Agriculture — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-department-of-agriculture-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: United States Department of Agriculture — usda fooddata central rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: usda-fooddata-central-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 33.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/united-states-department-of-agriculture/united-states-department-of-agriculture-2026-06-20T200058.png
security:
- kind: authentication
  name: United States Department of Agriculture Authentication
  slug: united-states-department-of-agriculture-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: United States Department of Agriculture Domain Security
  slug: united-states-department-of-agriculture-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: united-states-department-of-agriculture
tags:
- Federal Government
- Agriculture
- Food Safety
- Nutrition
- Rural Development
- Climate
---
