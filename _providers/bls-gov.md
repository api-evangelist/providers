---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    pagination_ratio: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bureau of Labor Statistics Agentic Access
  operation_count: 5
  slug: bls-gov-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.bls.gov/publicAPI/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve the most popular BLS series identifiers
  name: Bureau of Labor Statistics Popular Series API
  slug: bls-gov-popular-series-api
- baseURL: https://api.bls.gov/publicAPI/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Discover and list available BLS surveys
  name: Bureau of Labor Statistics Surveys API
  slug: bls-gov-surveys-api
- baseURL: https://api.bls.gov/publicAPI/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve time series data for BLS statistical series
  name: Bureau of Labor Statistics Time Series API
  slug: bls-gov-time-series-api
artifact_total: 22
collections:
- collection_type: open
  name: BLS Public Data Popular Series API
  slug: open-bls-gov-popular-series-api
- collection_type: open
  name: BLS Public Data Popular Series Surveys API
  slug: open-bls-gov-surveys-api
- collection_type: open
  name: BLS Public Data Popular Series Time Series API
  slug: open-bls-gov-time-series-api
- collection_type: open
  name: BLS Public Data API
  slug: open-bls-public-data-api
common:
- group: design
  href: https://artifacts.apis.io/bls-gov/rules/bls-public-data-api-rules.yml
  title: ''
  type: Spectral
  url: rules/bls-public-data-api-rules.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/rules/bls-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/bls-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/rules/bls-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bls-gov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/json-ld/bls-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bls-gov-context.jsonld
- group: agent
  href: https://artifacts.apis.io/bls-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/data-model/bls-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bls-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/errors/bls-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bls-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bls-gov/conformance/bls-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bls-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/bls-gov/hosts/bls-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bls-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/bls-gov/vendors/bls-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bls-gov-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bls-gov/plans/bls-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bls-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bls-gov/rate-limits/bls-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bls-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bls-gov/finops/bls-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/bls-gov-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bls.gov/feed/bls_latest.rss
- group: agent
  href: https://artifacts.apis.io/bls-gov/agentic-access/bls-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bls-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bls-gov/security/bls-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bls-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bls-gov/authentication/bls-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bls-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bls.gov/
- group: other
  title: ''
  type: Developer
  url: https://www.bls.gov/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bls.gov/developers/home.htm
- group: other
  title: ''
  type: Registration
  url: https://data.bls.gov/registrationEngine/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bls.gov/developers/termsOfService.htm
- group: operate
  title: ''
  type: ContactUs
  url: https://www.bls.gov/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-labor-statistics
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/BLS_gov
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/BLSgov
created: '2026-05-25'
description: The U.S. Bureau of Labor Statistics (BLS) is the principal federal statistical agency responsible for measuring labor market activity, working conditions, price changes, and productivity in the U.S. economy. BLS operates the Public Data API at api.bls.gov, providing programmatic JSON access to published historical time series across more than 75 surveys — including the Consumer Price Index (CPI), Producer Price Index (PPI), Employment Situation (CES), Local Area Unemployment Statistics (LAUS), Quarterly Census of Employment and Wages (QCEW), Occupational Employment and Wage Statistics (OEWS), Employment Cost Index (ECI), Productivity, Import/Export Price Indexes, and Census of Fatal Occupational Injuries (CFOI). Version 1 is open without registration; Version 2 requires a free registration key and provides higher daily limits, more series per request, longer year ranges, catalog metadata, statistical calculations, and annual averages.
examples:
- key_count: 2
  name: Bls Get Unemployment Rate Example
  slug: bls-get-unemployment-rate-example
- key_count: 2
  name: Bls List Surveys Example
  slug: bls-list-surveys-example
finops:
- has_sources: false
  method: generated
  name: Bureau of Labor Statistics Finops
  primary_unit: request
  service_category: API
  slug: bls-gov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bls-gov.png
json_schemas:
- name: BLS Time Series
  property_count: 4
  slug: bls-time-series
json_structures:
- name: Bls Time Series Structure
  property_count: 0
  slug: bls-time-series-structure
jsonld:
- class_count: 3
  name: Bls Gov Context
  property_count: 30
  slug: bls-gov-context
layout: provider
modified: '2026-10-06'
name: Bureau of Labor Statistics
nav: Providers
network: true
overview: 'Bureau of Labor Statistics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Popular Series API, Surveys API, and Time Series API. Tagged areas include Federal Government, Labor Statistics, Economic Data, Consumer Price Index, and Producer Price Index.


  The Bureau of Labor Statistics catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Bureau of Labor Statistics'' developer surface includes authentication, documentation, and 24 more developer resources.'
plans:
- name: Bureau of Labor Statistics Plans Pricing
  plan_count: 3
  slug: bls-gov-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Bureau of Labor Statistics Rate Limits
  slug: bls-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Bureau of Labor Statistics — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: bls-gov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bureau of Labor Statistics API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: bls-gov-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Bureau of Labor Statistics — bls public data api rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 5
  slug: bls-public-data-api-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 13.3
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.69
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 70.0
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bls-gov/bls-gov-2026-06-20T173524.png
security:
- kind: authentication
  name: Bureau of Labor Statistics Authentication
  slug: bls-gov-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bureau of Labor Statistics Domain Security
  slug: bls-gov-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: bls-gov-get-multiple-and-single-time-series
  slug: bls-gov-get-multiple-and-single-time-series
  url: https://artifacts.apis.io/bls-gov/skills/bls-gov-get-multiple-and-single-time-series.md
slug: bls-gov
tags:
- Federal Government
- Labor Statistics
- Economic Data
- Consumer Price Index
- Producer Price Index
- Employment
- Unemployment
- Wages
- Productivity
- Open Data
- Time Series
- Government Data
website: https://www.bls.gov/
---
