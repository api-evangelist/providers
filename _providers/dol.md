---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: 'Access to Current Employment Statistics (CES), Current Population Survey (CPS), Occupational Employment Statistics Survey (OES), Quarterly Census Employment and Wage (CEW), and Consumer Price Indexes '
  name: DOL Employment Statistics API
  slug: dol-employment-statistics-api
- description: Access OSHA inspection and enforcement data including inspection details, violations, citations, penalties, and accident injury reports. Covers all OSHA compliance actions with summary information abo
  name: DOL OSHA Enforcement API
  slug: dol-osha-enforcement-api
- description: Access Wage and Hour Division (WHD) compliance action data covering all concluded compliance actions since FY 2005, including back wages, violations, and employer information. Also includes Farm Labor
  name: DOL Wage and Hour Compliance API
  slug: dol-wage-and-hour-compliance-api
- description: Access Labor Condition Application (LCA) data collected by the Employment and Training Administration's Office of Foreign Labor Certification (OFLC) covering H-1B, H-1B1, E-3, H-2A, H-2B, and D-1 visa
  name: DOL H-1B Foreign Labor Certification API
  slug: dol-h-1b-foreign-labor-certification-api
- description: Access Mine Safety and Health Administration (MSHA) data including mine-by-mine information, accidents and injuries, inspections, violations, assessments, employment and production reports. Covers Ful
  name: DOL Mine Safety and Health API
  slug: dol-mine-safety-and-health-api
- description: Access Public Workforce System data including Initial Unemployment Insurance (UI) Claims, Workforce Investment Act data, job openings, and workforce development program information from the Employment
  name: DOL Public Workforce System API
  slug: dol-public-workforce-system-api
- description: Access VETS-4212 and VETS-100 datasets containing veteran employment data reported by federal contractors and subcontractors, including hiring benchmarks and veteran representation across contractor o
  name: DOL Veterans Employment API
  slug: dol-veterans-employment-api
- description: Access the International Labor Affairs Bureau (ILAB) Sweat and Toil data covering child labor and forced labor worldwide, including goods produced with child or forced labor by country and good, sourc
  name: DOL Sweat and Toil API
  slug: dol-sweat-and-toil-api
- description: The DOL Open Data API v4 is the Department of Labor's modernized REST API replacing the retired developer.dol.gov APIv1 and APIv2. It is served from the DOL Data Portal at dataportal.dol.gov and expos
  name: DOL Open Data API V4
  slug: dol-api-v4
- description: The Bureau of Labor Statistics Public Data API v2 provides programmatic access to historical BLS time series data in JSON or Excel. Version 2 requires registration to obtain a registrationkey query pa
  name: BLS Public Data API V2
  slug: bls-public-data-api
- description: The DOL Enforcement Data site at data.dol.gov publishes the Department's enforcement records from agencies including the Wage and Hour Division, OSHA, MSHA, OFCCP, and the Employee Benefits Security A
  name: DOL Enforcement Data
  slug: dol-enforcement-data
- description: The DOL API Sampler is an interactive playground for exploring the DOL Open Data API v4 endpoints. It serves as a quick way to issue sample requests, browse parameters, and inspect responses against t
  name: DOL API Sampler
  slug: dol-api-sampler
- description: The Department of Labor Open Data Catalog publishes datasets across labor statistics, enforcement, employment training, and worker protection programs. Datasets are surfaced on Data.gov under the dol-
  name: DOL Open Data Catalog
  slug: dol-open-data-catalog
artifact_total: 18
common:
- group: design
  href: https://artifacts.apis.io/dol/json-ld/dol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dol-context.jsonld
- group: design
  href: https://artifacts.apis.io/dol/vocabulary/dol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dol-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/dol/hosts/dol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dol-hosts.yml
- group: build
  href: https://artifacts.apis.io/dol/integrations/dol-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dol-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dol/vendors/dol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dol-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dol.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/dol/security/dol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dol.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dol.gov/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USDepartmentofLabor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-department-of-labor
- group: company
  title: ''
  type: Blog
  url: https://blog.dol.gov/
- group: commercial
  title: ''
  type: Pricing
  url: https://dataportal.dol.gov/
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.dol.gov/others/api-metrics-per-key/
- group: other
  title: ''
  type: X
  url: https://x.com/USDOL
- group: commercial
  href: https://artifacts.apis.io/dol/plans/dol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dol/rate-limits/dol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dol/finops/dol-finops.yml
  title: ''
  type: FinOps
  url: finops/dol-finops.yml
- group: start
  title: ''
  type: OpenDataPortal
  url: https://dataportal.dol.gov/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.dol.gov/release-notes/
- group: other
  title: ''
  type: EnforceData
  url: https://enforcedata.dol.gov/
created: '2026-06-13'
description: The U.S. Department of Labor provides REST APIs exposing over 200 datasets covering employment statistics, H-1B and foreign labor visa data, OSHA inspections and enforcement, wage and hour violations, job openings, union reports, workforce development data, mine safety, and Bureau of Labor Statistics economic indicators including CPI, CES, OES, and CPS. APIs are free to use with registration via the Open Data Portal.
finops:
- has_sources: false
  method: generated
  name: Department of Labor Finops
  primary_unit: ''
  service_category: ''
  slug: dol-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dol.png
jsonld:
- class_count: 14
  name: Dol Context
  property_count: 30
  slug: dol-context
layout: provider
modified: '2026-10-06'
name: Department of Labor
nav: Providers
network: true
overview: 'Department of Labor is listed with 13 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Employment, Labor, Workforce, and OSHA.


  The Department of Labor catalog on APIs.io includes 1 JSON-LD context.


  Department of Labor''s developer surface includes documentation, engineering blog, pricing, changelog, and 17 more developer resources.'
plans:
- name: Department of Labor Plans Pricing
  plan_count: 2
  slug: dol-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Department of Labor Rate Limits
  slug: dol-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.3
      score: 13.5
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.27
  coverage:
    artifact_dirs: 15
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 15.1
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dol/dol-2026-06-20T180132.png
security:
- kind: domain-security
  name: Department of Labor Domain Security
  slug: dol-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dol
tags:
- Government
- Employment
- Labor
- Workforce
- OSHA
- Safety
- Wages
- H-1B
- Statistics
- Open Data
website: https://www.dol.gov/
---
