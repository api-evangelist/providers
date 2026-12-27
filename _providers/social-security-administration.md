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
    operation_distinctiveness: na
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Social Security Administration Agentic Access
  operation_count: 2
  slug: social-security-administration-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- description: Provides statistics on Old Age, Survivors, and Disability Insurance (OASDI) beneficiaries including counts by state, total population data, and benefit payment statistics. Available through SSA's open
  name: SSA OASDI Open Data API
  slug: oasdi-data-api
- description: The Electronic Consent Based SSN Verification (eCBSV) Service allows financial institutions to verify that a provided Social Security Number, name, and date of birth match SSA records, with consent fr
  name: SSA eCBSV Verification API
  slug: ecbsv-api
- baseURL: https://services6.arcgis.com/zFiipv75rloRP5N4/ArcGIS/rest/services/Office_Points/FeatureServer
  baseurl_source: spec
  description: Query SSA Field Office locations and hours
  name: Social Security Administration Field Offices API
  slug: social-security-administration-field-offices-api
- baseURL: https://services6.arcgis.com/zFiipv75rloRP5N4/arcgis/rest/services/SSA_Resident_Station_Information/FeatureServer
  baseurl_source: spec
  description: Query SSA Resident Station locations and hours
  name: Social Security Administration Resident Stations API
  slug: social-security-administration-resident-stations-api
artifact_total: 20
collections:
- collection_type: open
  name: SSA Field Office Address Field Offices API
  slug: open-social-security-administration-field-offices-api
- collection_type: open
  name: SSA Field Office Address Field Offices Resident Stations API
  slug: open-social-security-administration-resident-stations-api
- collection_type: open
  name: SSA Field Office Address API
  slug: open-ssa-field-office
- collection_type: open
  name: SSA Resident Station Address API
  slug: open-ssa-resident-station
common:
- group: commercial
  href: https://artifacts.apis.io/social-security-administration/plans/social-security-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/social-security-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/social-security-administration/rate-limits/social-security-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/social-security-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/social-security-administration/finops/social-security-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/social-security-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/social-security-administration/agentic-access/social-security-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/social-security-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/social-security-administration/security/social-security-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/social-security-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ssa
- group: company
  title: ''
  type: Website
  url: https://www.ssa.gov/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ssa.gov/developer/
- group: start
  title: ''
  type: Open Data Portal
  url: https://www.ssa.gov/data/
- group: other
  title: ''
  type: Open Data Inventory
  url: https://www.ssa.gov/data/Open-Data-Inventory-Information.html
- group: other
  title: ''
  type: Data.gov Organization
  url: https://catalog.data.gov/organization/ssa-gov
- group: docs
  href: https://artifacts.apis.io/social-security-administration/json-schema/ssa-field-office-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ssa-field-office-schema.json
- group: docs
  href: https://artifacts.apis.io/social-security-administration/json-schema/ssa-resident-station-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ssa-resident-station-schema.json
- group: design
  href: https://artifacts.apis.io/social-security-administration/json-structure/ssa-office-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/ssa-office-structure.json
- group: design
  href: https://artifacts.apis.io/social-security-administration/json-ld/ssa-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/ssa-context.jsonld
- group: design
  href: https://artifacts.apis.io/social-security-administration/vocabulary/ssa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ssa-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/social-security-administration/examples/ssa-field-office-query-example.json
  title: ''
  type: Examples
  url: examples/ssa-field-office-query-example.json
created: '2024-12-03'
description: The Social Security Administration (SSA) is a U.S. federal agency that administers Social Security programs including retirement, disability (SSDI), and survivor benefits. SSA's Developer Support portal provides APIs for locating field offices and resident stations, accessing open data on OASDI beneficiary statistics, and verifying Social Security Numbers through the eCBSV program.
examples:
- key_count: 4
  name: Ssa Field Office Query Example
  slug: ssa-field-office-query-example
finops:
- has_sources: false
  method: generated
  name: Social Security Administration Finops
  primary_unit: request
  service_category: API
  slug: social-security-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/social-security-administration.png
json_schemas:
- name: SSA Field Office
  property_count: 23
  slug: ssa-field-office
- name: SSA Resident Station
  property_count: 23
  slug: ssa-resident-station
json_structures:
- name: Ssa Office Structure
  property_count: 0
  slug: ssa-office-structure
jsonld:
- class_count: 20
  name: Ssa Context
  property_count: 6
  slug: ssa-context
layout: provider
modified: '2026-05-19'
name: Social Security Administration
nav: Providers
network: true
overview: 'Social Security Administration publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Field Offices API, Resident Stations API, and 2 more. Tagged areas include Federal Government, Social Security, Government API, Open Data, and OASDI.


  The Social Security Administration catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Social Security Administration''s developer surface includes code examples and 16 more developer resources.'
plans:
- name: Social Security Administration Plans Pricing
  plan_count: 3
  slug: social-security-administration-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Social Security Administration Rate Limits
  slug: social-security-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Social Security Administration — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: social-security-administration-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Social Security Administration — ssa rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 3
  slug: ssa-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.67
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 58.9
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/social-security-administration/social-security-administration-2026-06-20T194118.png
security:
- kind: domain-security
  name: Social Security Administration Domain Security
  slug: social-security-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: social-security-administration
tags:
- Federal Government
- Social Security
- Government API
- Open Data
- OASDI
- Disability Benefits
- Retirement Benefits
website: https://www.ssa.gov/
---
