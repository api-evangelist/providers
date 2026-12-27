---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: USDA Agentic Access
  operation_count: 9
  slug: usda-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Programmatic access to official US agricultural statistics from the National Agricultural Statistics Service, including crop production estimates, livestock data, and Census of Agriculture results fro
  name: USDA NASS Quick Stats API
  slug: usda-nass-quick-stats-api
- description: Economic Research Service API providing access to data from the Agriculture Resource Management Survey (ARMS), covering farm finances, production practices, and resource use. Returns data in JSON form
  name: USDA ERS ARMS Data API
  slug: usda-ers-arms-data-api
- description: Market Analysis Reporting System (MARS) API providing programmatic access to USDA Agricultural Marketing Service commodity price and market news data including livestock, dairy, fruits, vegetables, an
  name: USDA AMS MyMarketNews MARS API
  slug: usda-ams-mymarketnews-mars-api
- description: Geospatial API serving Cropland Data Layer (CDL) and related geospatial data at 30-meter resolution covering the continental US from 2008 onward, with historical data for select states back to 1997.
  name: USDA NASS CroplandCROS API
  slug: usda-nass-croplandcros-api
- description: ArcGIS Server REST API providing access to USDA Forest Service nationwide geospatial datasets including forest boundaries, land status, fire occurrence, and ecological data layers.
  name: USDA Forest Service Geospatial REST API
  slug: usda-forest-service-geospatial-rest-api
- description: Food Safety and Inspection Service API providing real-time access to the Meat, Poultry and Egg Product Inspection Directory, including establishment location, size, species processed, and inspection s
  name: USDA FSIS MPI Directory API
  slug: usda-fsis-mpi-directory-api
- baseURL: https://api.nal.usda.gov/fdc/v1
  baseurl_source: declared
  description: endpoints to retrieve nutrient data
  name: USDA FDC API
  phrasing_intents:
  - id: getFood
    intent: Get one food item by FDC ID
    question: How do I look up a single food item's details from its FDC ID?
  - id: getFoods
    intent: Get several foods by FDC IDs in a query
    question: Can I fetch multiple food items by FDC ID in one GET request?
  - id: postFoods
    intent: Get several foods by FDC IDs in a POST body
    question: Is there a POST endpoint that takes a list of FDC IDs in the request body?
  - id: getFoodsList
    intent: List foods page by page
    question: How do I page through all the foods in FoodData Central?
  - id: postFoodsList
    intent: List foods with a POST body
    question: Can I send the page size and sort order in a POST body to list foods?
  - id: getFoodsSearch
    intent: Search foods by keyword
    question: How do I search for foods by name or brand?
  - id: postFoodsSearch
    intent: Search foods with a POST body
    question: Is there a POST endpoint that takes a search query in the body?
  - id: getJsonSpec
    intent: Get the API spec as JSON
    question: Where can I download the FoodData Central API specification as JSON?
  phrasing_ops: 9
  slug: usda-fdc-api
artifact_total: 27
collections:
- collection_type: open
  name: Food Data Central FDC API
  slug: open-usda-fdc-api
common:
- group: design
  href: https://artifacts.apis.io/usda/rules/usda-rules.yml
  title: ''
  type: Spectral
  url: rules/usda-rules.yml
- group: design
  href: https://artifacts.apis.io/usda/rules/usda-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/usda-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/usda/json-ld/usda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usda-context.jsonld
- group: design
  href: https://artifacts.apis.io/usda/vocabulary/usda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usda-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usda/data-model/usda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usda-data-model.yml
- group: design
  href: https://artifacts.apis.io/usda/errors/usda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usda/conformance/usda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usda-conformance.yml
- group: other
  href: https://artifacts.apis.io/usda/overlays/usda-fdc-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usda-fdc-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usda/llms/usda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usda-llms.txt
- group: other
  href: https://artifacts.apis.io/usda/hosts/usda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usda-hosts.yml
- group: build
  href: https://artifacts.apis.io/usda/integrations/usda-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/usda-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usda/vendors/usda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usda-vendors.yml
- group: other
  href: https://artifacts.apis.io/usda/capabilities/usda-capability-edges.yml
  title: USDA Business Capability Map
  type: CapabilityMap
  url: capabilities/usda-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/USDA-REE-ERS/ARMS-Data-API/issues
- group: agent
  href: https://artifacts.apis.io/usda/agentic-access/usda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usda/security/usda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usda/authentication/usda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usda-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.usda.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ers.usda.gov/developer/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USDA
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USDA-REE-ERS
- group: company
  title: ''
  type: Blog
  url: https://www.usda.gov/media/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://api.data.gov/docs/developer-manual/
- group: other
  title: ''
  type: X
  url: https://twitter.com/USDA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda
- group: commercial
  href: https://artifacts.apis.io/usda/plans/usda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usda/rate-limits/usda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usda/finops/usda-finops.yml
  title: ''
  type: FinOps
  url: finops/usda-finops.yml
- group: company
  title: ''
  type: Website
  url: https://usda.gov
- group: company
  title: ''
  type: Blog
  url: http://www.ars.usda.gov/rss
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI or other machine‑readable contract was found on any probed API host.
  evidence:
  - status: 404
    url: https://api.nal.usda.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: The United States Department of Agriculture (USDA) operates a comprehensive set of public RESTful APIs that deliver a wide range of data, including agricultural statistics, food and nutrition information, market news, food safety inspection records, crop and vegetation monitoring, and extensive geospatial services. These APIs are hosted on api.data.gov and various agency-specific portals, and they require a free API key for access, enabling developers, researchers, and policymakers to integrate authoritative government data into applications and analyses.
examples:
- key_count: 3
  name: USDA Fooddata Central Food Item Example
  slug: usda-fooddata-central-food-item-example
- key_count: 3
  name: USDA Fooddata Central Food Search Example
  slug: usda-fooddata-central-food-search-example
finops:
- has_sources: false
  method: generated
  name: USDA Finops
  primary_unit: ''
  service_category: ''
  slug: usda-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usda.png
json_schemas:
- name: BrandedFoodItem
  property_count: 18
  slug: usda-branded-food-item
- name: FoodListCriteria
  property_count: 5
  slug: usda-food-list-criteria
- name: FoodSearchCriteria
  property_count: 7
  slug: usda-food-search-criteria
- name: FoodData Central Food Item
  property_count: 0
  slug: usda-fooddata-central-food-item
- name: FoodsCriteria
  property_count: 3
  slug: usda-foods-criteria
- name: FoundationFoodItem
  property_count: 15
  slug: usda-foundation-food-item
- name: SurveyFoodItem
  property_count: 12
  slug: usda-survey-food-item
jsonld:
- class_count: 7
  name: Usda Context
  property_count: 54
  slug: usda-context
layout: provider
modified: '2026-06-13'
name: USDA
nav: Providers
network: true
overview: 'USDA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including FDC API, and 6 more. Tagged areas include Agriculture, Food Safety, Nutrition, Statistics, and Geospatial.


  The USDA catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  USDA''s developer surface includes authentication, documentation, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: USDA Plans Pricing
  plan_count: 3
  slug: usda-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 9
  name: USDA Rate Limits
  slug: usda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: USDA — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: usda-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: USDA API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: usda-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.06
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usda/usda-2026-06-20T200646.png
security:
- kind: authentication
  name: USDA Authentication
  slug: usda-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: USDA Domain Security
  slug: usda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: usda-fetch-food-by-search
  slug: usda-fetch-food-by-search
  url: https://artifacts.apis.io/usda/skills/usda-fetch-food-by-search.md
slug: usda
tags:
- Agriculture
- Food Safety
- Nutrition
- Statistics
- Geospatial
- Market News
- Federal Government
- Open Data
- Research
website: https://www.usda.gov/
---
