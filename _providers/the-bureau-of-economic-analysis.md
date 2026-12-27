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
    agent_skills: documented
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
    pagination_ratio: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Bureau of Economic Analysis Agentic Access
  operation_count: 10
  slug: the-bureau-of-economic-analysis-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: https://apps.bea.gov/api/data
  baseurl_source: declared
  description: GDP by industry, input-output accounts, and sector-level data.
  name: The Bureau of Economic Analysis Industry API
  slug: the-bureau-of-economic-analysis-industry-api
- baseURL: https://apps.bea.gov/api/data
  baseurl_source: declared
  description: International transactions, investment position, and multinational enterprise data.
  name: The Bureau of Economic Analysis International API
  slug: the-bureau-of-economic-analysis-international-api
- baseURL: https://apps.bea.gov/api/data
  baseurl_source: declared
  description: Methods for discovering available datasets, parameters, and valid values.
  name: The Bureau of Economic Analysis Metadata API
  slug: the-bureau-of-economic-analysis-metadata-api
- baseURL: https://apps.bea.gov/api/data
  baseurl_source: declared
  description: National Income and Product Accounts, Fixed Assets, and related national economic statistics.
  name: The Bureau of Economic Analysis National Accounts API
  slug: the-bureau-of-economic-analysis-national-accounts-api
- baseURL: https://apps.bea.gov/api/data
  baseurl_source: declared
  description: State, metropolitan area, and county level economic data.
  name: The Bureau of Economic Analysis Regional API
  slug: the-bureau-of-economic-analysis-regional-api
- baseURL: https://apps.bea.gov/api/data/
  baseurl_source: declared
  description: The GetData API from The Bureau of Economic Analysis, for getdata.
  name: The Bureau of Economic Analysis Get Data API
  slug: the-bureau-of-economic-analysis-getdata-api
- baseURL: https://apps.bea.gov/api/data/
  baseurl_source: declared
  description: The GetDatasetList API from The Bureau of Economic Analysis, for getdatasetlist.
  name: The Bureau of Economic Analysis Get Dataset List API
  slug: the-bureau-of-economic-analysis-getdatasetlist-api
- baseURL: https://apps.bea.gov/api/data/
  baseurl_source: declared
  description: The GetParameterList API from The Bureau of Economic Analysis, for getparameterlist.
  name: The Bureau of Economic Analysis Get Parameter List API
  slug: the-bureau-of-economic-analysis-getparameterlist-api
- baseURL: https://apps.bea.gov/api/data/
  baseurl_source: declared
  description: The GetParameterValues API from The Bureau of Economic Analysis, for getparametervalues.
  name: The Bureau of Economic Analysis Get Parameter Values API
  slug: the-bureau-of-economic-analysis-getparametervalues-api
- baseURL: https://apps.bea.gov/api/data/
  baseurl_source: declared
  description: The GetParameterValuesFiltered API from The Bureau of Economic Analysis, for getparametervaluesfiltered.
  name: The Bureau of Economic Analysis Get Parameter Values Filtered API
  slug: the-bureau-of-economic-analysis-getparametervaluesfiltered-api
artifact_total: 36
collections:
- collection_type: open
  name: Bureau of Economic Analysis Industry API
  slug: open-the-bureau-of-economic-analysis-industry-api
- collection_type: open
  name: Bureau of Economic Analysis Industry International API
  slug: open-the-bureau-of-economic-analysis-international-api
- collection_type: open
  name: Bureau of Economic Analysis Industry Metadata API
  slug: open-the-bureau-of-economic-analysis-metadata-api
- collection_type: open
  name: Bureau of Economic Analysis Industry National Accounts API
  slug: open-the-bureau-of-economic-analysis-national-accounts-api
- collection_type: open
  name: Bureau of Economic Analysis Industry Regional API
  slug: open-the-bureau-of-economic-analysis-regional-api
- collection_type: open
  name: Bureau of Economic Analysis API
  slug: open-the-bureau-of-economic-analysis
common:
- group: agent
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/rules/the-bureau-of-economic-analysis-rules.yml
  title: ''
  type: Spectral
  url: rules/the-bureau-of-economic-analysis-rules.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/rules/the-bureau-of-economic-analysis-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/the-bureau-of-economic-analysis-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/json-ld/the-bureau-of-economic-analysis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-bureau-of-economic-analysis-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/vocabulary/the-bureau-of-economic-analysis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-bureau-of-economic-analysis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/data-model/the-bureau-of-economic-analysis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-bureau-of-economic-analysis-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/errors/the-bureau-of-economic-analysis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-bureau-of-economic-analysis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/conformance/the-bureau-of-economic-analysis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-bureau-of-economic-analysis-conformance.yml
- group: other
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/hosts/the-bureau-of-economic-analysis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-bureau-of-economic-analysis-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bea.gov/help/glossary/terms-trade
- group: operate
  title: ''
  type: Support
  url: https://www.bea.gov/help
- group: operate
  title: ''
  type: StatusPage
  url: https://apps.bea.gov/status/
- group: start
  title: ''
  type: SignUp
  url: https://apps.bea.gov/API/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bea.gov/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bea.gov/news
- group: other
  title: ''
  type: Leadership
  url: https://www.bea.gov/about/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apps.bea.gov/developers/r-index.htm
- group: company
  title: ''
  type: Blog
  url: https://www.bea.gov/news/blog
- group: docs
  title: ''
  type: APIReference
  url: https://apps.bea.gov/API/swagger/index.htm
- group: commercial
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/plans/the-bureau-of-economic-analysis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-bureau-of-economic-analysis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/rate-limits/the-bureau-of-economic-analysis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-bureau-of-economic-analysis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/finops/the-bureau-of-economic-analysis-finops.yml
  title: ''
  type: FinOps
  url: finops/the-bureau-of-economic-analysis-finops.yml
- group: agent
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/agentic-access/the-bureau-of-economic-analysis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-bureau-of-economic-analysis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/security/the-bureau-of-economic-analysis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-bureau-of-economic-analysis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-bureau-of-economic-analysis/authentication/the-bureau-of-economic-analysis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-bureau-of-economic-analysis-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-economic-analysis
- group: company
  title: ''
  type: Website
  url: https://www.bea.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bea.gov/resources/for-developers
- group: start
  title: ''
  type: Signup
  url: https://apps.bea.gov/api/signup/
- group: start
  title: ''
  type: GettingStarted
  url: https://apps.bea.gov/api/_pdf/bea_web_service_api_user_guide.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/us-bea
- group: other
  title: ''
  type: InteractiveData
  url: https://apps.bea.gov/itable
- group: other
  title: ''
  type: RSS
  url: https://apps.bea.gov/rss/rss.xml
coverage:
  checked: '2026-12-12'
  detail: Swagger spec URL returns HTML shell instead of machine-readable OpenAPI JSON.
  evidence:
  - status: 200
    url: https://apps.bea.gov/API/swagger/v1/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2024-11-14'
description: The Bureau of Economic Analysis (BEA) is an agency within the U.S. Department of Commerce that provides economic data to policymakers, businesses, and the general public. The BEA collects and analyzes a wide range of economic indicators, including gross domestic product (GDP), personal income, and trade data. Through its reports and analysis, the BEA helps inform decision-making at all levels of government and helps businesses and individuals understand the state of the economy. The BEA Data API provides programmatic access to all published economic statistics including NIPA, regional data, international accounts, and industry-level data.
examples:
- key_count: 2
  name: The Bureau of Economic Analysis Getdatasetlist Example
  slug: the-bureau-of-economic-analysis-getDatasetList-example
- key_count: 2
  name: The Bureau of Economic Analysis Getnipadata Example
  slug: the-bureau-of-economic-analysis-getNIPAData-example
- key_count: 2
  name: The Bureau of Economic Analysis Getregionaldata Example
  slug: the-bureau-of-economic-analysis-getRegionalData-example
finops:
- has_sources: false
  method: generated
  name: The Bureau of Economic Analysis Finops
  primary_unit: request
  service_category: API
  slug: the-bureau-of-economic-analysis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-bureau-of-economic-analysis.png
json_schemas:
- name: BEA Data Point
  property_count: 9
  slug: the-bureau-of-economic-analysis-data-point
- name: DataResponse
  property_count: 1
  slug: the-bureau-of-economic-analysis-data-response
- name: DatasetListResponse
  property_count: 1
  slug: the-bureau-of-economic-analysis-dataset-list-response
- name: BEA Dataset
  property_count: 2
  slug: the-bureau-of-economic-analysis-dataset
- name: ParameterListResponse
  property_count: 1
  slug: the-bureau-of-economic-analysis-parameter-list-response
- name: ParameterValuesResponse
  property_count: 1
  slug: the-bureau-of-economic-analysis-parameter-values-response
json_structures:
- name: The Bureau of Economic Analysis Data Response Structure
  property_count: 0
  slug: the-bureau-of-economic-analysis-data-response-structure
jsonld:
- class_count: 8
  name: The Bureau Of Economic Analysis Context
  property_count: 20
  slug: the-bureau-of-economic-analysis-context
layout: provider
modified: '2026-05-19'
name: The Bureau of Economic Analysis
nav: Providers
network: true
overview: 'The Bureau of Economic Analysis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Industry API, International API, Metadata API, and 7 more. Tagged areas include Economics, Federal Government, GDP, National Accounts, and Open Data.


  The The Bureau of Economic Analysis catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Bureau of Economic Analysis'' developer surface includes support, signup flow, engineering blog, API reference, authentication, documentation, getting-started guide, and 26 more developer resources.'
plans:
- name: The Bureau of Economic Analysis Plans Pricing
  plan_count: 3
  slug: the-bureau-of-economic-analysis-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: The Bureau of Economic Analysis Rate Limits
  slug: the-bureau-of-economic-analysis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Bureau of Economic Analysis — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: the-bureau-of-economic-analysis-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: The Bureau of Economic Analysis API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: the-bureau-of-economic-analysis-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    base: 49.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.28
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 66.3
    developer_ergonomics: 62.1
    discoverability: 69.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/the-bureau-of-economic-analysis/the-bureau-of-economic-analysis-2026-06-20T195214.png
security:
- kind: authentication
  name: The Bureau of Economic Analysis Authentication
  slug: the-bureau-of-economic-analysis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Bureau of Economic Analysis Domain Security
  slug: the-bureau-of-economic-analysis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-dataset-list
  slug: get-dataset-list
  url: https://artifacts.apis.io/the-bureau-of-economic-analysis/skills/get-dataset-list.md
slug: the-bureau-of-economic-analysis
tags:
- Economics
- Federal Government
- GDP
- National Accounts
- Open Data
- Statistics
website: https://www.bea.gov/
---
