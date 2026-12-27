---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The FHFA House Price Index (HPI) is a comprehensive, publicly available dataset measuring changes in single-family home values across all 50 states and over 400 American cities, with data extending ba
  name: FHFA House Price Index (HPI) API
  slug: fhfa-house-price-index-api
- description: The National Mortgage Database (NMDB) is a nationally representative, longitudinal database of residential mortgages providing aggregate statistics on outstanding residential mortgages and mortgage or
  name: FHFA National Mortgage Database (NMDB) API
  slug: fhfa-national-mortgage-database-api
- description: The FHFA Enterprise Public Use Database (PUDB) provides loan-level data on single-family and multifamily mortgages acquired by Fannie Mae and Freddie Mac, as well as data on Federal Home Loan Bank mem
  name: FHFA Enterprise Public Use Database (PUDB) API
  slug: fhfa-public-use-database-api
- description: FHFA publishes annual conforming loan limit (CLL) values establishing the maximum mortgage amounts that Fannie Mae and Freddie Mac may purchase. Data is available at the county level for all U.S. stat
  name: FHFA Conforming Loan Limits API
  slug: fhfa-conforming-loan-limits-api
- description: The FHFA Uniform Appraisal Dataset (UAD) Aggregate Statistics provide data on residential appraisals submitted to Fannie Mae and Freddie Mac, covering appraisal values, property characteristics, and g
  name: FHFA Uniform Appraisal Dataset (UAD) Aggregate Statistics API
  slug: fhfa-uad-aggregate-statistics-api
- description: FHFA's agency data catalog, published as a Project Open Data v1.1 (DCAT-US) JSON-LD document at https://www.fhfa.gov/data/data.json. 39 datasets and 50 distributions covering the House Price Index, Fe
  name: Federal Housing Finance Agency Data Catalog
  slug: federal-housing-finance-agency
- description: The FHFA House Price Index distributed as bulk files over anonymous HTTPS GET. The master series at https://www.fhfa.gov/hpi/download/monthly/hpi_master.json returns 186,011 observations spanning 1975
  name: FHFA House Price Index Data
  slug: house-price-index
artifact_total: 14
common:
- group: operate
  title: ''
  type: Support
  url: https://www.fhfa.gov/contact/data-and-research
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fhfa.gov/about/privacy
- group: auth
  href: https://artifacts.apis.io/fhfa/security/fhfa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fhfa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fhfa/security/fhfa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fhfa-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fhfa/conformance/fhfa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fhfa-conformance.yml
- group: design
  href: https://artifacts.apis.io/fhfa/conventions/fhfa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fhfa-conventions.yml
- group: design
  href: https://artifacts.apis.io/fhfa/lifecycle/fhfa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fhfa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fhfa/data-model/fhfa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fhfa-data-model.yml
- group: design
  href: https://artifacts.apis.io/fhfa/json-ld/fhfa-data-catalog.json
  title: ''
  type: JSONLD
  url: json-ld/fhfa-data-catalog.json
- group: docs
  href: https://artifacts.apis.io/fhfa/json-schema/fhfa-hpi-master.json
  title: ''
  type: JSONSchema
  url: json-schema/fhfa-hpi-master.json
- group: build
  href: https://artifacts.apis.io/fhfa/examples/fhfa-hpi-master-examples.json
  title: ''
  type: Examples
  url: examples/fhfa-hpi-master-examples.json
- group: agent
  href: https://artifacts.apis.io/fhfa/llms/fhfa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fhfa-llms.txt
- group: auth
  href: https://artifacts.apis.io/fhfa/security/fhfa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fhfa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fhfa.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.fhfa.gov/data/developer-information
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fhfa.gov/about/fhfa-policies/api-terms-of-service
- group: other
  title: ''
  type: Datasets
  url: https://www.fhfa.gov/data/datasets
- group: company
  title: ''
  type: Blog
  url: https://www.fhfa.gov/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fhfa
- group: other
  title: ''
  type: X
  url: https://x.com/FHFA
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/fhfa
- group: commercial
  href: https://artifacts.apis.io/fhfa/plans/fhfa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fhfa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fhfa/rate-limits/fhfa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fhfa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fhfa/finops/fhfa-finops.yml
  title: ''
  type: FinOps
  url: finops/fhfa-finops.yml
- group: commercial
  href: https://artifacts.apis.io/fhfa/terms/fhfa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fhfa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fhfa/privacy/fhfa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fhfa-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/fhfa/data-license/fhfa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fhfa-data-license.yml
created: '2026-06-13'
description: The Federal Housing Finance Agency (FHFA) is an independent federal regulator established in 2008 that supervises Fannie Mae, Freddie Mac, and the Federal Home Loan Bank System. FHFA provides publicly accessible data APIs and datasets covering house price indexes (FHFA HPI), mortgage market surveys, conforming loan limits, National Mortgage Database (NMDB) aggregate statistics, Public Use Databases (PUDB) for Fannie Mae and Freddie Mac, Uniform Appraisal Dataset (UAD) statistics, and GSE performance and duty-to-serve data. Data is available in CSV, JSON, XML, and Excel formats with open public access under FHFA's API Terms of Service.
finops:
- has_sources: false
  method: generated
  name: Federal Housing Finance Agency (FHFA) Finops
  primary_unit: ''
  service_category: API
  slug: fhfa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fhfa.png
json_schemas:
- name: FHFA House Price Index — hpi_master record
  property_count: 0
  slug: fhfa-hpi-master
jsonld:
- class_count: 22
  name: Fhfa Context
  property_count: 18
  slug: fhfa-context
layout: provider
modified: '2026-06-13'
name: Federal Housing Finance Agency (FHFA)
nav: Providers
network: true
overview: 'Federal Housing Finance Agency (FHFA) is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Housing Finance, House Price Index, Mortgage, Government, and Government-Sponsored Enterprise.


  The Federal Housing Finance Agency (FHFA) catalog on APIs.io includes 1 JSON-LD context.


  Federal Housing Finance Agency (FHFA)''s developer surface includes support, code examples, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Federal Housing Finance Agency (FHFA) Plans Pricing
  plan_count: 1
  slug: fhfa-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Federal Housing Finance Agency (FHFA) Rate Limits
  slug: fhfa-rate-limits
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.3
      score: 28.7
      weight: 0.15
    base: 28.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 27.6
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 30.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fhfa/fhfa-2026-06-20T181144.png
security:
- kind: domain-security
  name: Federal Housing Finance Agency (FHFA) Domain Security
  slug: fhfa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Federal Housing Finance Agency (FHFA) Vulnerability Disclosure
  slug: fhfa-vulnerability-disclosure
  summary_line: Bugcrowd
slug: fhfa
tags:
- Housing Finance
- House Price Index
- Mortgage
- Government
- Government-Sponsored Enterprise
- Fannie Mae
- Freddie Mac
- Federal
website: https://www.fhfa.gov
---
