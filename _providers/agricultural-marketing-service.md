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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agricultural Marketing Service Agentic Access
  operation_count: 3
  slug: agricultural-marketing-service-agentic-access
  summary_line: 3 operations
api_count: 4
apis:
- description: The USDA Local Food Directories API provides data sharing access to directory information for farmers markets, food hubs, on-farm markets, community supported agriculture (CSA) operations, and food co
  name: USDA Local Food Directories API
  slug: usda-local-food-directories-api
- baseURL: https://marsapi.ams.usda.gov/services/v1.2
  baseurl_source: declared
  description: USDA AMS market news offices
  name: Agricultural Marketing Service Offices API
  slug: agricultural-marketing-service-offices-api
- baseURL: https://marsapi.ams.usda.gov/services/v1.2
  baseurl_source: declared
  description: Agricultural market news reports across all commodity types
  name: Agricultural Marketing Service Reports API
  slug: agricultural-marketing-service-reports-api
- description: The Livestock Mandatory Price Reporting System (LMPRS) API provides programmatic access to federally mandated livestock price report data. The API requires no authentication for public access and retu
  name: USDA AMS LMPRS API (Livestock Mandatory Price Reporting)
  slug: usda-ams-lmprs-api-livestock-mandatory-price-reporting
artifact_total: 56
collections:
- collection_type: postman
  name: USDA AMS MARS API (MyMarketNews) Offices API
  slug: postman-agricultural-marketing-service-offices-api
- collection_type: postman
  name: USDA AMS MARS API (MyMarketNews) Offices Reports API
  slug: postman-agricultural-marketing-service-reports-api
- collection_type: open
  name: USDA AMS MARS API (MyMarketNews) Offices API
  slug: open-agricultural-marketing-service-offices-api
- collection_type: open
  name: USDA AMS MARS API (MyMarketNews) Offices Reports API
  slug: open-agricultural-marketing-service-reports-api
common:
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/rules/agricultural-marketing-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agricultural-marketing-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/rules/agricultural-marketing-service-rules.yml
  title: ''
  type: Spectral
  url: rules/agricultural-marketing-service-rules.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/rules/agricultural-marketing-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agricultural-marketing-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/json-ld/agricultural-marketing-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agricultural-marketing-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/vocabulary/agricultural-marketing-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agricultural-marketing-service-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/data-model/agricultural-marketing-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agricultural-marketing-service-data-model.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/errors/agricultural-marketing-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agricultural-marketing-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/conformance/agricultural-marketing-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agricultural-marketing-service-conformance.yml
- group: other
  href: https://artifacts.apis.io/agricultural-marketing-service/overlays/agricultural-marketing-service-mars-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agricultural-marketing-service-mars-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agricultural-marketing-service/hosts/agricultural-marketing-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agricultural-marketing-service-hosts.yml
- group: build
  href: https://artifacts.apis.io/agricultural-marketing-service/integrations/agricultural-marketing-service-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agricultural-marketing-service-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agricultural-marketing-service/vendors/agricultural-marketing-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agricultural-marketing-service-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ams.usda.gov/news
- group: commercial
  href: https://artifacts.apis.io/agricultural-marketing-service/plans/agricultural-marketing-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agricultural-marketing-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agricultural-marketing-service/rate-limits/agricultural-marketing-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agricultural-marketing-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agricultural-marketing-service/finops/agricultural-marketing-service-finops.yml
  title: ''
  type: FinOps
  url: finops/agricultural-marketing-service-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agricultural-marketing-service/overview
- group: agent
  href: https://artifacts.apis.io/agricultural-marketing-service/agentic-access/agricultural-marketing-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agricultural-marketing-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agricultural-marketing-service/security/agricultural-marketing-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agricultural-marketing-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agricultural-marketing-service/authentication/agricultural-marketing-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agricultural-marketing-service-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ams.usda.gov/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amsusda
- group: company
  title: ''
  type: Website
  url: https://www.ams.usda.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.ams.usda.gov/resources/apis-open-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usda.gov/policies-and-links
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usda.gov/privacy-policy
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/rules/agricultural-marketing-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agricultural-marketing-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agricultural-marketing-service/vocabulary/agricultural-marketing-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/agricultural-marketing-service-vocabulary.yaml
created: '2024-11-21'
description: 'The Agricultural Marketing Service (AMS), an agency of the United States Department of Agriculture (USDA), oversees programs in five commodity areas: cotton and tobacco, dairy, fruits and vegetables, livestock and seeds, and poultry. AMS provides testing, standardization, grading, and market news services. AMS operates several public APIs for agricultural market data including the Market Analysis Reporting System (MARS) API for real-time commodity market news and the Livestock Mandatory Price Reporting System (LMPRS) API for livestock price data.'
examples:
- key_count: 3
  name: Mars Api Error Response Example
  slug: mars-api-error-response-example
- key_count: 5
  name: Mars Api Office Example
  slug: mars-api-office-example
- key_count: 1
  name: Mars Api Offices List Response Example
  slug: mars-api-offices-list-response-example
- key_count: 2
  name: Mars Api Pagination Stats Example
  slug: mars-api-pagination-stats-example
- key_count: 11
  name: Mars Api Report Data Example
  slug: mars-api-report-data-example
- key_count: 2
  name: Mars Api Report Data Response Example
  slug: mars-api-report-data-response-example
- key_count: 8
  name: Mars Api Report Example
  slug: mars-api-report-example
- key_count: 2
  name: Mars Api Reports List Response Example
  slug: mars-api-reports-list-response-example
features:
- description: The MARS and LMPRS APIs are publicly accessible without authentication; registered users can obtain API keys for higher rate limits.
  name: No Authentication Required
- description: All API responses are returned in JSON format including errors and paginated results.
  name: JSON Data Format
- description: MARS API provides up-to-date commodity price and volume data as reports are released by AMS market reporters.
  name: Real-Time Market News
- description: Access up to 180 days of historical market data per request with up to 100,000 records returned per call.
  name: Historical Data Access
- description: Market data covers livestock, dairy, fruits, vegetables, grains, cotton, tobacco, poultry, and other agricultural commodities.
  name: Commodity Coverage
- description: LMPRS API provides federally mandated livestock price data under the Livestock Mandatory Reporting Act.
  name: Mandatory Price Reporting
finops:
- has_sources: false
  method: generated
  name: Agricultural Marketing Service Finops
  primary_unit: request
  service_category: API
  slug: agricultural-marketing-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agricultural-marketing-service.png
integrations:
- description: USDA AMS provides guides for integrating MARS API data directly into Microsoft Excel for market analysis.
  name: Microsoft Excel
- description: AMS APIs are accessible through the federal api.data.gov gateway for consistent API key management.
  name: api.data.gov
json_schemas:
- name: Error Response
  property_count: 3
  slug: mars-api-error-response
- name: Office
  property_count: 5
  slug: mars-api-office
- name: Offices List Response
  property_count: 1
  slug: mars-api-offices-list-response
- name: Pagination Stats
  property_count: 2
  slug: mars-api-pagination-stats
- name: Report Data Response
  property_count: 2
  slug: mars-api-report-data-response
- name: Report Data
  property_count: 11
  slug: mars-api-report-data
- name: Report
  property_count: 8
  slug: mars-api-report
- name: Reports List Response
  property_count: 2
  slug: mars-api-reports-list-response
json_structures:
- name: Mars Api Error Response Structure
  property_count: 3
  slug: mars-api-error-response-structure
- name: Mars Api Office Structure
  property_count: 5
  slug: mars-api-office-structure
- name: Mars Api Offices List Response Structure
  property_count: 1
  slug: mars-api-offices-list-response-structure
- name: Mars Api Pagination Stats Structure
  property_count: 2
  slug: mars-api-pagination-stats-structure
- name: Mars Api Report Data Response Structure
  property_count: 2
  slug: mars-api-report-data-response-structure
- name: Mars Api Report Data Structure
  property_count: 11
  slug: mars-api-report-data-structure
- name: Mars Api Report Structure
  property_count: 8
  slug: mars-api-report-structure
- name: Mars Api Reports List Response Structure
  property_count: 2
  slug: mars-api-reports-list-response-structure
jsonld:
- class_count: 8
  name: Agricultural Marketing Service Context
  property_count: 26
  slug: agricultural-marketing-service-context
- class_count: 9
  name: Agricultural Marketing Service Mars Api Context
  property_count: 25
  slug: agricultural-marketing-service-mars-api-context
layout: provider
modified: '2026-07-25'
name: Agricultural Marketing Service
nav: Providers
network: true
overview: 'Agricultural Marketing Service is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Offices API, Reports API, and 2 more. Tagged areas include Agriculture, Federal Government, Market News, Livestock, and Dairy.


  The Agricultural Marketing Service catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Agricultural Marketing Service''s developer surface includes authentication, engineering blog, developer portal, and 26 more developer resources.'
plans:
- name: Agricultural Marketing Service Plans Pricing
  plan_count: 3
  slug: agricultural-marketing-service-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Agricultural Marketing Service Rate Limits
  slug: agricultural-marketing-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agricultural Marketing Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agricultural-marketing-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Agricultural Marketing Service API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: agricultural-marketing-service-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Agricultural Marketing Service API Rules
  rule_count: 29
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 19
  slug: agricultural-marketing-service-spectral-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.38
  coverage:
    artifact_dirs: 30
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 31.9
    developer_ergonomics: 33.7
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agricultural-marketing-service/agricultural-marketing-service-2026-06-20T170415.png
security:
- kind: authentication
  name: Agricultural Marketing Service Authentication
  slug: agricultural-marketing-service-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Agricultural Marketing Service Domain Security
  slug: agricultural-marketing-service-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agricultural-marketing-service
tags:
- Agriculture
- Federal Government
- Market News
- Livestock
- Dairy
- Fruits And Vegetables
- Cotton
- Tobacco
use_cases:
- description: Track commodity prices across livestock, dairy, fruits, and vegetables to support trading, purchasing, and production decisions.
  name: Agricultural Price Monitoring
- description: Pull historical and current market news data for academic research, economic analysis, and policy work.
  name: Market Analysis and Research
- description: Integrate USDA market news data into supply chain management and procurement systems for real-time pricing.
  name: Supply Chain Integration
- description: Use the Local Food Directories API to locate and integrate data about farmers markets, CSAs, and food hubs.
  name: Local Food System Mapping
- description: Build automated price monitoring systems using the MARS API to trigger alerts when prices cross defined thresholds.
  name: Commodity Price Alerts
website: https://www.ams.usda.gov/
---
