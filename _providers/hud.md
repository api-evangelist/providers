---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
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
    error_semantics: verified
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HUD - US Department of Housing and Urban Development Agentic Access
  operation_count: 8
  slug: hud-agentic-access
  summary_line: 8 operations
api_count: 5
apis:
- description: Provides Fair Market Rent (FMR) data by state, county, and metropolitan area. Returns efficiency through four-bedroom rental rates used as the basis for Section 8 Housing Choice Voucher payment standa
  name: HUD User Fair Market Rents API
  slug: hud-user-fair-market-rents-api
- description: Returns HUD Income Limits at 30%, 50%, and 80% of Area Median Income (AMI) thresholds by geographic area. Used to determine eligibility for HUD housing assistance programs.
  name: HUD User Income Limits API
  slug: hud-user-income-limits-api
- description: Maps USPS ZIP codes to and from census tracts, counties, CBSAs, congressional districts, and county subdivisions. Supports geographic lookups and crosswalk queries for housing analysis.
  name: HUD User USPS ZIP Code Crosswalk API
  slug: hud-user-usps-zip-code-crosswalk-api
- description: Comprehensive Housing Affordability Strategy (CHAS) data provides custom tabulations of American Community Survey data on housing needs at national, state, county, and municipal levels. Used for Conso
  name: HUD User CHAS API
  slug: hud-user-chas-api
- description: Search for HUD-approved housing counseling agencies by name, city, state, or geographic coordinates. Returns agency contact information and services offered. No API key required.
  name: HUD Housing Counselor Search API
  slug: hud-housing-counselor-search-api
- baseURL: https://www.huduser.gov/hudapi/public/fmr
  baseurl_source: declared
  description: Comprehensive Housing Affordability Strategy data
  name: HUD - US Department of Housing and Urban Development CHAS API
  phrasing_intents:
  - id: getCHASData
    intent: Get housing needs data for a geography
    question: How many households in a city lack affordable housing?
  phrasing_ops: 1
  slug: hud-chas-api
- baseURL: https://www.huduser.gov/hudapi/public/fmr
  baseurl_source: declared
  description: Fair Market Rent data by geography
  name: HUD - US Department of Housing and Urban Development Fair Market Rents API
  phrasing_intents:
  - id: getFMRByState
    intent: Get fair market rents for a state
    question: What are the Section 8 fair market rents for all counties in a state?
  - id: getFMRByEntity
    intent: Get fair market rents for a county or metro area
    question: What is the fair market rent for a specific county or metropolitan area?
  phrasing_ops: 2
  slug: hud-fair-market-rents-api
- baseURL: https://www.huduser.gov/hudapi/public/fmr
  baseurl_source: declared
  description: HUD-approved housing counseling agency search
  name: HUD - US Department of Housing and Urban Development Housing Counseling API
  phrasing_intents:
  - id: searchHousingCounselors
    intent: Find HUD-approved housing counseling agencies
    question: Which HUD-approved housing counseling agencies are in a city?
  - id: searchHousingCounselorsByLocation
    intent: Find housing counseling agencies near a location
    question: Which housing counseling agencies are closest to a given latitude and longitude?
  phrasing_ops: 2
  slug: hud-housing-counseling-api
- baseURL: https://www.huduser.gov/hudapi/public/fmr
  baseurl_source: declared
  description: Area Median Income limits by geography
  name: HUD - US Department of Housing and Urban Development Income Limits API
  phrasing_intents:
  - id: getIncomeLimitsByEntity
    intent: Get 30%, 50%, 80% AMI limits for a place
    question: What is the 30%, 50% and 80% area median income limit for a county or metro area?
  - id: getIncomeLimitsByState
    intent: Get income limits for every area in a state
    question: What are the income limits across all counties and metros in a state?
  phrasing_ops: 2
  slug: hud-income-limits-api
- baseURL: https://www.huduser.gov/hudapi/public/fmr
  baseurl_source: declared
  description: ZIP code to geographic area crosswalk queries
  name: HUD - US Department of Housing and Urban Development ZIP Code Crosswalk API
  phrasing_intents:
  - id: getZIPCrosswalk
    intent: Crosswalk ZIP codes to other geographies
    question: How do I map a ZIP code to its county?
  phrasing_ops: 1
  slug: hud-zip-code-crosswalk-api
- description: An anonymously callable ArcGIS REST feature service publishing the locations, jurisdictions, regions and award amounts of Fair Housing Assistance Program grantees — the state and local agencies that F
  name: Fair Housing Assistance Program (FHAP) Grantees
  slug: fhap-grantees
- description: An anonymously callable ArcGIS REST feature service publishing the locations, components and award amounts of Fair Housing Initiatives Program grantees — the private non-profit organizations funded un
  name: Fair Housing Initiatives Program (FHIP) Grantees
  slug: fhip-grantees
- description: An anonymously callable ArcGIS REST feature service publishing census tract polygons flagged as Racially or Ethnically Concentrated Areas of Poverty, the geography that anchors FHEO's Affirmatively Fu
  name: Racially or Ethnically Concentrated Areas of Poverty (R/ECAP)
  slug: recap
- description: The ArcGIS Server folder behind HUD's Affirmatively Furthering Fair Housing Data and Mapping Tool, FHEO's own analysis surface for program participants. Publishes AffhtMapService and AFFHTReportServic
  name: AFFH Data and Mapping Tool (AFFH-T) Services
  slug: affh-t
artifact_total: 41
collections:
- collection_type: open
  name: HUD User CHAS API
  slug: open-hud-chas-api
- collection_type: open
  name: HUD User CHAS Fair Market Rents API
  slug: open-hud-fair-market-rents-api
- collection_type: open
  name: HUD User CHAS Housing Counseling API
  slug: open-hud-housing-counseling-api
- collection_type: open
  name: HUD User CHAS Income Limits API
  slug: open-hud-income-limits-api
- collection_type: open
  name: HUD User CHAS ZIP Code Crosswalk API
  slug: open-hud-zip-code-crosswalk-api
common:
- group: build
  href: https://artifacts.apis.io/hud/packages/hud-packages.yml
  title: ''
  type: SDKs
  url: packages/hud-packages.yml
- group: build
  href: https://artifacts.apis.io/hud/packages/hud-packages.yml
  title: ''
  type: Packages
  url: packages/hud-packages.yml
- group: design
  href: https://artifacts.apis.io/hud/rules/hud-rules.yml
  title: ''
  type: Spectral
  url: rules/hud-rules.yml
- group: design
  href: https://artifacts.apis.io/hud/rules/hud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hud/json-ld/hud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hud-context.jsonld
- group: design
  href: https://artifacts.apis.io/hud/vocabulary/hud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hud-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/hud/lifecycle/hud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hud-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/hud/hosts/hud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hud-hosts.yml
- group: other
  href: https://artifacts.apis.io/hud/vendors/hud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hud-vendors.yml
- group: other
  href: https://artifacts.apis.io/hud/capabilities/hud-capability-edges.yml
  title: HUD - US Department of Housing and Urban Development Business Capability Map
  type: CapabilityMap
  url: capabilities/hud-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hud.gov/rss.xml
- group: other
  title: ''
  type: Open Data
  url: https://data.hud.gov/
- group: other
  title: ''
  type: HUD USER
  url: https://www.huduser.gov/portal/home.html
- group: other
  title: ''
  type: HUD GIS
  url: https://hudgis-hud.opendata.arcgis.com/
- group: other
  title: ''
  type: FHA
  url: https://www.hud.gov/fha
- group: company
  title: ''
  type: News
  url: https://www.hud.gov/press
- group: operate
  title: ''
  type: Support
  url: https://www.hud.gov/contactus
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hud.gov/aboutus/privacy-policy
- group: other
  title: ''
  type: Data.gov HUD Catalog
  url: https://catalog.data.gov/dataset?organization=hud-gov
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hudgov
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.huduser.gov/hudapi/public
- group: docs
  title: ''
  type: APIReference
  url: https://www.huduser.gov/portal/dataset/uspszip-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.huduser.gov/portal/dataset/fmr-api.html
- group: start
  title: ''
  type: SignUp
  url: https://www.huduser.gov/hudapi/public/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huduser.gov/portal/dataset/api-terms-of-service.html
- group: auth
  title: ''
  type: Security
  url: https://www.hud.gov/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/hud/conventions/hud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hud-conventions.yml
- group: design
  href: https://artifacts.apis.io/hud/errors/hud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hud/lifecycle/hud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hud/conformance/hud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hud-conformance.yml
- group: design
  href: https://artifacts.apis.io/hud/data-model/hud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hud/security/hud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hud-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hud/mcp/hud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hud/agentic-access/hud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hud/security/hud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hud/authentication/hud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hud-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hud.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.huduser.gov/portal/dataset/api.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/HUD-Data-Lab
- group: commercial
  title: ''
  type: Pricing
  url: https://www.huduser.gov/portal/dataset/api-terms-of-service.html
- group: operate
  title: ''
  type: StatusPage
  url: https://data.hud.gov/
- group: other
  title: ''
  type: X
  url: https://x.com/HUDgov
- group: commercial
  href: https://artifacts.apis.io/hud/plans/hud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hud/rate-limits/hud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hud/finops/hud-finops.yml
  title: ''
  type: FinOps
  url: finops/hud-finops.yml
- group: commercial
  href: https://artifacts.apis.io/hud/terms/hud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hud/privacy/hud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hud-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/hud/data-license/hud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hud-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.hud.gov/program_offices/fair_housing_equal_opp
coverage:
  checked: '2026-12-09'
  detail: Documentation pages exist but no machine‑readable OpenAPI/AsyncAPI/GraphQL contracts were found.
  evidence:
  - status: 202
    url: https://www.huduser.gov/portal/dataset/fmr-api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: The U.S. Department of Housing and Urban Development (HUD) provides public REST APIs for fair housing data, Fair Market Rents, Income Limits, USPS ZIP code crosswalk files, Comprehensive Housing Affordability Strategy (CHAS) data, and housing counseling agency search. All HUD User dataset APIs require a free bearer token obtained from the HUD User portal; the Housing Counselor search API is publicly accessible without authentication.
examples:
- key_count: 1
  name: HUD - US Department of Housing and Urban Development Fair Market Rent Example
  slug: hud-fair-market-rent-example
- key_count: 1
  name: HUD - US Department of Housing and Urban Development Income Limits Example
  slug: hud-income-limits-example
- key_count: 1
  name: HUD - US Department of Housing and Urban Development Usps Zip Crosswalk Example
  slug: hud-usps-zip-crosswalk-example
finops:
- has_sources: false
  method: generated
  name: HUD - US Department of Housing and Urban Development Finops
  primary_unit: ''
  service_category: ''
  slug: hud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hud.png
json_schemas:
- name: CHASResponse
  property_count: 1
  slug: hud-chasresponse
- name: CrosswalkResponse
  property_count: 1
  slug: hud-crosswalk-response
- name: HUD Fair Market Rent
  property_count: 8
  slug: hud-fair-market-rent
- name: FMREntityResponse
  property_count: 1
  slug: hud-fmrentity-response
- name: FMRStateResponse
  property_count: 1
  slug: hud-fmrstate-response
- name: HUD Housing Counseling Agency
  property_count: 31
  slug: hud-housing-counseling-agency
- name: IncomeLimitResponse
  property_count: 1
  slug: hud-income-limit-response
- name: IncomeLimitStateResponse
  property_count: 1
  slug: hud-income-limit-state-response
- name: HUD Income Limits
  property_count: 9
  slug: hud-income-limits
jsonld:
- class_count: 0
  name: Hud Context
  property_count: 67
  slug: hud-context
layout: provider
modified: '2026-10-06'
name: HUD - US Department of Housing and Urban Development
nav: Providers
network: true
overview: 'HUD - US Department of Housing and Urban Development publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including CHAS API, Fair Market Rents API, Housing Counseling API, and 11 more. Tagged areas include Housing, Government, Fair Market Rent, Mortgage, and Community Development.


  The HUD - US Department of Housing and Urban Development catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  HUD - US Department of Housing and Urban Development''s developer surface includes product news, support, API reference, getting-started guide, signup flow, authentication, documentation, and 42 more developer resources.'
plans:
- name: HUD - US Department of Housing and Urban Development Plans Pricing
  plan_count: 2
  slug: hud-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: HUD - US Department of Housing and Urban Development Rate Limits
  slug: hud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HUD - US Department of Housing and Urban Development — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hud-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: HUD - US Department of Housing and Urban Development API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: hud-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 13.3
      score: 30.6
      weight: 0.15
    base: 45.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.67
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 45.5
    contract_quality: 69.8
    developer_ergonomics: 20.9
    discoverability: 80.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hud/hud-2026-06-20T182921.png
security:
- kind: authentication
  name: HUD - US Department of Housing and Urban Development Authentication
  slug: hud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HUD - US Department of Housing and Urban Development Domain Security
  slug: hud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HUD - US Department of Housing and Urban Development Vulnerability Disclosure
  slug: hud-vulnerability-disclosure
  summary_line: Hackerone
slug: hud
tags:
- Housing
- Government
- Fair Market Rent
- Mortgage
- Community Development
- Public Housing
- Section 8
- Income Limits
- AFFH
- ArcGIS
- Equal Opportunity
- Fair Housing
- Federal Government
- Geospatial
- HUD
- Open Data
website: https://www.hud.gov/
---
