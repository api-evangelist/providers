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
    openapi_examples: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bureau of Justice Statistics Agentic Access
  operation_count: 6
  slug: bureau-of-justice-statistics-agentic-access
  summary_line: 6 operations
api_count: 5
apis:
- description: Provides access to victimization data from the National Crime Victimization Survey (NCVS), covering personal and household victimization data along with population estimates. No authentication require
  name: National Crime Victimization Survey (NCVS) API
  slug: ncvs-api
- description: A suite of interactive web-based data tools providing access to BJS statistical data on crime, corrections, courts, law enforcement, and victimization. Tools include LEARCAT (law enforcement agency cr
  name: BJS Data Analysis Tools
  slug: bjs-data-analysis-tools
- baseURL: https://api.ojp.gov/bjsdataset/v1/
  baseurl_source: declared
  description: The Property Crime API from Bureau of Justice Statistics — 2 operation(s) for property crime.
  name: Bureau of Justice Statistics Property Crime API
  slug: bureau-of-justice-statistics-property-crime-api
- baseURL: https://api.ojp.gov/bjsdataset/v1/
  baseurl_source: declared
  description: The Victimization API from Bureau of Justice Statistics — 2 operation(s) for victimization.
  name: Bureau of Justice Statistics Victimization API
  slug: bureau-of-justice-statistics-victimization-api
- baseURL: https://api.ojp.gov/bjsdataset/v1/
  baseurl_source: declared
  description: The Violent Crime API from Bureau of Justice Statistics — 2 operation(s) for violent crime.
  name: Bureau of Justice Statistics Violent Crime API
  slug: bureau-of-justice-statistics-violent-crime-api
artifact_total: 15
collections:
- collection_type: open
  name: BJS NIBRS National Estimates Property Crime API
  slug: open-bureau-of-justice-statistics-property-crime-api
- collection_type: open
  name: BJS NIBRS National Estimates Property Crime Victimization API
  slug: open-bureau-of-justice-statistics-victimization-api
- collection_type: open
  name: BJS NIBRS National Estimates Property Crime Violent Crime API
  slug: open-bureau-of-justice-statistics-violent-crime-api
- collection_type: open
  name: BJS NIBRS National Estimates API
  slug: open-bureau-of-justice-statistics
common:
- group: commercial
  href: https://artifacts.apis.io/bureau-of-justice-statistics/plans/bureau-of-justice-statistics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bureau-of-justice-statistics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bureau-of-justice-statistics/rate-limits/bureau-of-justice-statistics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bureau-of-justice-statistics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-justice-statistics/finops/bureau-of-justice-statistics-finops.yml
  title: ''
  type: FinOps
  url: finops/bureau-of-justice-statistics-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://bjs.ojp.gov/news
- group: agent
  href: https://artifacts.apis.io/bureau-of-justice-statistics/agentic-access/bureau-of-justice-statistics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bureau-of-justice-statistics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bureau-of-justice-statistics/security/bureau-of-justice-statistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureau-of-justice-statistics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-justice-statistics
- group: company
  title: ''
  type: Website
  url: https://bjs.ojp.gov/
- group: start
  title: ''
  type: Portal
  url: https://bjs.ojp.gov/data
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bjs.ojp.gov/legal/privacy-policy
- group: build
  title: ''
  type: Data Collections
  url: https://bjs.ojp.gov/data-collections/search
- group: start
  title: ''
  type: Data Portal
  url: https://catalog.data.gov/dataset?organization=ojp-gov
created: '2024-11-30'
description: The Bureau of Justice Statistics (BJS) publishes information on crime, criminal offenders, victims of crime, and the operation of justice systems.
finops:
- has_sources: false
  method: generated
  name: Bureau of Justice Statistics Finops
  primary_unit: request
  service_category: API
  slug: bureau-of-justice-statistics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bureau-of-justice-statistics.png
layout: provider
modified: '2026-10-06'
name: Bureau of Justice Statistics
nav: Providers
network: true
overview: 'Bureau of Justice Statistics is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Property Crime API, Victimization API, Violent Crime API, and 2 more. Tagged areas include Crime, Federal Government, Justice, Statistics, and Victimization.


  The Bureau of Justice Statistics catalog on APIs.io includes 1 Spectral governance ruleset.


  Bureau of Justice Statistics'' developer surface includes engineering blog, developer portal, and 10 more developer resources.'
plans:
- name: Bureau of Justice Statistics Plans Pricing
  plan_count: 3
  slug: bureau-of-justice-statistics-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Bureau of Justice Statistics Rate Limits
  slug: bureau-of-justice-statistics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Bureau of Justice Statistics API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: bureau-of-justice-statistics-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 25.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bureau-of-justice-statistics/bureau-of-justice-statistics-2026-06-20T173810.png
security:
- kind: domain-security
  name: Bureau of Justice Statistics Domain Security
  slug: bureau-of-justice-statistics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bureau-of-justice-statistics
tags:
- Crime
- Federal Government
- Justice
- Statistics
- Victimization
- Recidivism
website: https://bjs.ojp.gov/
---
