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
    consent_identity: signal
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
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US African Development Foundation Agentic Access
  operation_count: 7
  slug: us-african-development-foundation-agentic-access
  summary_line: 7 operations
api_count: 5
apis:
- baseURL: https://api.usaspending.gov
  baseurl_source: declared
  conformant_ops: 1
  description: USADF agency spending and budget data
  name: US African Development Foundation Agency API
  slug: us-african-development-foundation-agency-api
- baseURL: https://api.usaspending.gov
  baseurl_source: declared
  description: USADF grant award data
  name: US African Development Foundation Awards API
  slug: us-african-development-foundation-awards-api
- baseURL: https://apply07.grants.gov/grantsws/rest
  baseurl_source: contract
  description: USADF grant opportunity listings on Grants.gov
  name: US African Development Foundation Opportunities API
  slug: us-african-development-foundation-opportunities-api
- baseURL: https://api.usaspending.gov
  baseurl_source: declared
  description: Organizations receiving USADF grants
  name: US African Development Foundation Recipients API
  slug: us-african-development-foundation-recipients-api
- baseURL: https://api.usaspending.gov
  baseurl_source: declared
  description: USADF spending breakdowns and analytics
  name: US African Development Foundation Spending API
  slug: us-african-development-foundation-spending-api
artifact_total: 78
collections:
- collection_type: open
  name: USADF Grant Opportunities Agency API
  slug: open-us-african-development-foundation-agency-api
- collection_type: open
  name: USADF Grant Opportunities Agency Awards API
  slug: open-us-african-development-foundation-awards-api
- collection_type: open
  name: USADF Grant Agency Opportunities API
  slug: open-us-african-development-foundation-opportunities-api
- collection_type: open
  name: USADF Grant Opportunities Agency Recipients API
  slug: open-us-african-development-foundation-recipients-api
- collection_type: open
  name: USADF Grant Opportunities Agency Spending API
  slug: open-us-african-development-foundation-spending-api
- collection_type: open
  name: USADF Grant Opportunities API
  slug: open-usadf-grant-opportunities-api
- collection_type: open
  name: USADF Grants Data API
  slug: open-usadf-grants-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-african-development-foundation/plans/us-african-development-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-african-development-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-african-development-foundation/rate-limits/us-african-development-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-african-development-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-african-development-foundation/finops/us-african-development-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/us-african-development-foundation-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.usadf.gov/news
- group: agent
  href: https://artifacts.apis.io/us-african-development-foundation/agentic-access/us-african-development-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-african-development-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-african-development-foundation/security/us-african-development-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-african-development-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usadf
- group: company
  title: ''
  type: Website
  url: https://www.usadf.gov
- group: start
  title: USASpending Spending Profile
  type: Portal
  url: https://www.usaspending.gov/agency/african-development-foundation
- group: other
  title: USASpending API
  type: DataAPI
  url: https://api.usaspending.gov
- group: other
  title: Grants.gov USADF Listings
  type: DataAPI
  url: https://www.grants.gov/search-grants?agencyCode=ADF
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usadf
- group: design
  href: https://artifacts.apis.io/us-african-development-foundation/json-ld/us-african-development-foundation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/us-african-development-foundation-context.jsonld
- group: design
  href: https://artifacts.apis.io/us-african-development-foundation/rules/us-african-development-foundation-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/us-african-development-foundation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/us-african-development-foundation/vocabulary/us-african-development-foundation-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/us-african-development-foundation-vocabulary.yaml
created: '2024-11-20'
description: The US African Development Foundation (USADF) is an independent federal agency established by Congress in 1980 to invest directly in African grassroots enterprises and social entrepreneurs. USADF provides grant capital of up to $250,000, capacity-building assistance, and convening opportunities to develop, grow, and scale African enterprises and entrepreneurs. USADF grant data is publicly accessible via the USASpending.gov API, and grant opportunities are posted to Grants.gov. Between 2019 and 2023, USADF awarded more than $141 million in grants to over 1,050 community enterprises in Africa, directly affecting 6.2 million people.
examples:
- key_count: 2
  name: Grant Opportunities Api Apierror Example
  slug: grant-opportunities-api-apierror-example
- key_count: 19
  name: Grant Opportunities Api Opportunity Example
  slug: grant-opportunities-api-opportunity-example
- key_count: 7
  name: Grant Opportunities Api Opportunitysearchrequest Example
  slug: grant-opportunities-api-opportunitysearchrequest-example
- key_count: 5
  name: Grant Opportunities Api Opportunitysearchresponse Example
  slug: grant-opportunities-api-opportunitysearchresponse-example
- key_count: 6
  name: Grants Api Agencyawardsummary Example
  slug: grants-api-agencyawardsummary-example
- key_count: 2
  name: Grants Api Apierror Example
  slug: grants-api-apierror-example
- key_count: 13
  name: Grants Api Award Example
  slug: grants-api-award-example
- key_count: 6
  name: Grants Api Awardsearchrequest Example
  slug: grants-api-awardsearchrequest-example
- key_count: 3
  name: Grants Api Awardsearchresponse Example
  slug: grants-api-awardsearchresponse-example
- key_count: 3
  name: Grants Api Placeofperformance Example
  slug: grants-api-placeofperformance-example
- key_count: 7
  name: Grants Api Recipient Example
  slug: grants-api-recipient-example
- key_count: 2
  name: Grants Api Recipientsummary Example
  slug: grants-api-recipientsummary-example
- key_count: 3
  name: Grants Api Spendingbygeographyrequest Example
  slug: grants-api-spendingbygeographyrequest-example
- key_count: 3
  name: Grants Api Spendingbygeographyresponse Example
  slug: grants-api-spendingbygeographyresponse-example
features:
- description: USADF grant award data publicly accessible via USASpending.gov API, including recipient, country, amount, and award period for all USADF grants.
  name: Grant Award Transparency
- description: USADF posts open grant solicitations on Grants.gov for African grassroots enterprises seeking funding up to $250,000.
  name: Grant Opportunity Listings
- description: Comprehensive USADF spending data accessible through USASpending.gov including account data, award breakdowns, and budget authority.
  name: Agency Spending Profile
- description: Data on organizations receiving USADF grants across 24 African countries, including grant amounts, periods of performance, and program areas.
  name: Recipient Data
finops:
- has_sources: false
  method: generated
  name: US African Development Foundation Finops
  primary_unit: request
  service_category: API
  slug: us-african-development-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-african-development-foundation.png
integrations:
- description: Federal awards transparency platform providing API access to all USADF grant awards, recipient data, and spending profiles.
  name: USASpending.gov
- description: Federal grant opportunity portal where USADF posts open solicitations for African grassroots enterprise grants.
  name: Grants.gov
- description: System for Award Management where USADF grant recipients register to receive federal award funding.
  name: SAM.gov
- description: Federal Procurement Data System tracking USADF contract and interagency agreement spending.
  name: FPDS-NG
- description: USAID Office of Inspector General providing independent oversight of USADF grants administration and partnerships.
  name: USAID OIG
json_schemas:
- name: APIError
  property_count: 2
  slug: grant-opportunities-api-apierror
- name: Opportunity
  property_count: 19
  slug: grant-opportunities-api-opportunity
- name: OpportunitySearchRequest
  property_count: 7
  slug: grant-opportunities-api-opportunitysearchrequest
- name: OpportunitySearchResponse
  property_count: 5
  slug: grant-opportunities-api-opportunitysearchresponse
- name: AgencyAwardSummary
  property_count: 6
  slug: grants-api-agencyawardsummary
- name: APIError
  property_count: 2
  slug: grants-api-apierror
- name: Award
  property_count: 13
  slug: grants-api-award
- name: AwardSearchRequest
  property_count: 6
  slug: grants-api-awardsearchrequest
- name: AwardSearchResponse
  property_count: 3
  slug: grants-api-awardsearchresponse
- name: PlaceOfPerformance
  property_count: 3
  slug: grants-api-placeofperformance
- name: Recipient
  property_count: 7
  slug: grants-api-recipient
- name: RecipientSummary
  property_count: 2
  slug: grants-api-recipientsummary
- name: SpendingByGeographyRequest
  property_count: 3
  slug: grants-api-spendingbygeographyrequest
- name: SpendingByGeographyResponse
  property_count: 3
  slug: grants-api-spendingbygeographyresponse
- name: AgencyAwardSummary
  property_count: 6
  slug: us-african-development-foundation-agency-award-summary
- name: SpendingByGeographyRequest
  property_count: 3
  slug: us-african-development-foundation-spending-by-geography-request
- name: SpendingByGeographyResponse
  property_count: 3
  slug: us-african-development-foundation-spending-by-geography-response
json_structures:
- name: Grant Opportunities Api Apierror Structure
  property_count: 0
  slug: grant-opportunities-api-apierror-structure
- name: Grant Opportunities Api Opportunity Structure
  property_count: 0
  slug: grant-opportunities-api-opportunity-structure
- name: Grant Opportunities Api Opportunitysearchrequest Structure
  property_count: 0
  slug: grant-opportunities-api-opportunitysearchrequest-structure
- name: Grant Opportunities Api Opportunitysearchresponse Structure
  property_count: 0
  slug: grant-opportunities-api-opportunitysearchresponse-structure
- name: Grants Api Agencyawardsummary Structure
  property_count: 0
  slug: grants-api-agencyawardsummary-structure
- name: Grants Api Apierror Structure
  property_count: 0
  slug: grants-api-apierror-structure
- name: Grants Api Award Structure
  property_count: 0
  slug: grants-api-award-structure
- name: Grants Api Awardsearchrequest Structure
  property_count: 0
  slug: grants-api-awardsearchrequest-structure
- name: Grants Api Awardsearchresponse Structure
  property_count: 0
  slug: grants-api-awardsearchresponse-structure
- name: Grants Api Placeofperformance Structure
  property_count: 0
  slug: grants-api-placeofperformance-structure
- name: Grants Api Recipient Structure
  property_count: 0
  slug: grants-api-recipient-structure
- name: Grants Api Recipientsummary Structure
  property_count: 0
  slug: grants-api-recipientsummary-structure
- name: Grants Api Spendingbygeographyrequest Structure
  property_count: 0
  slug: grants-api-spendingbygeographyrequest-structure
- name: Grants Api Spendingbygeographyresponse Structure
  property_count: 0
  slug: grants-api-spendingbygeographyresponse-structure
jsonld:
- class_count: 51
  name: Us African Development Foundation Context
  property_count: 29
  slug: us-african-development-foundation-context
layout: provider
modified: '2026-10-06'
name: US African Development Foundation
nav: Providers
network: true
overview: 'US African Development Foundation is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Agency API, Awards API, Opportunities API, and 2 more. Tagged areas include Federal Government, International Development, Africa, Grants, and Non-Profit.


  The US African Development Foundation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US African Development Foundation''s developer surface includes engineering blog, developer portal, and 13 more developer resources.'
plans:
- name: US African Development Foundation Plans Pricing
  plan_count: 3
  slug: us-african-development-foundation-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: US African Development Foundation Rate Limits
  slug: us-african-development-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US African Development Foundation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-african-development-foundation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: US African Development Foundation API Rules
  rule_count: 31
  severity_counts:
    error: 7
    hint: 8
    info: 1
    warn: 15
  slug: us-african-development-foundation-spectral-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 13.3
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 31.4
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/us-african-development-foundation/us-african-development-foundation-2026-06-20T200541.png
security:
- kind: domain-security
  name: US African Development Foundation Domain Security
  slug: us-african-development-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-african-development-foundation
tags:
- Federal Government
- International Development
- Africa
- Grants
- Non-Profit
- Economic Development
use_cases:
- description: Researchers and journalists accessing USADF grant award data through USASpending API to analyze funding patterns across African countries.
  name: Grant Transparency Research
- description: African enterprises and NGOs finding and applying for USADF grant opportunities through Grants.gov listings.
  name: Grant Opportunity Discovery
- description: Policy analysts tracking USADF budget authority, obligations, and outlays through USASpending federal account data.
  name: Federal Spending Analysis
- description: Development finance institutions and donors assessing USADF program reach and impact through award data and recipient profiles.
  name: Development Impact Tracking
website: https://www.usadf.gov
---
