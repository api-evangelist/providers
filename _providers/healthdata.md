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
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Socrata Open Data API (SODA) provides programmatic access to all public datasets hosted on HealthData.gov. Each dataset is accessible through a unique eight-character identifier inserted into the '
  name: HealthData.gov SODA API
  slug: healthdatagov-soda-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/healthdata/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/healthdata/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/healthdata/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://healthdata.gov/catalog.rss
- group: auth
  href: https://artifacts.apis.io/healthdata/security/healthdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthdata-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://healthdata.gov
- group: other
  title: ''
  type: Developer
  url: https://dev.socrata.com/consumers/getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.socrata.com/docs/endpoints.html
- group: auth
  title: ''
  type: Authentication
  url: https://dev.socrata.com/docs/authentication.html
- group: auth
  title: ''
  type: AppTokenRegistration
  url: https://dev.socrata.com/docs/app-tokens.html
- group: other
  title: ''
  type: DataCatalog
  url: https://healthdata.gov/browse
- group: build
  title: ''
  type: GitHub
  url: https://github.com/HHS/healthdata.gov
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthdata.gov/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthdata.gov/privacy-policy
- group: company
  title: ''
  type: AboutPage
  url: https://healthdata.gov/stories/s/About-Healthdata-gov/jw2e-4hhu/
- group: company
  title: ''
  type: Blog
  url: https://healthdata.gov/blog
- group: other
  title: ''
  type: HHSDeveloperCenter
  url: https://www.hhs.gov/web/developer/index.html
- group: commercial
  title: ''
  type: OpenDataPlan
  url: https://cdo.hhs.gov/s/open-data
created: '2026-06-13'
description: HealthData.gov is the U.S. Department of Health and Human Services open data platform providing public access to federal health datasets including Medicare claims, hospital quality ratings, drug utilization data, public health indicators, and data from agencies such as CMS, CDC, FDA, and NIH. The platform is powered by the Socrata Open Data API (SODA) and exposes every dataset through a consistent REST API using SoQL query language, enabling developers to build applications, conduct research, and create data visualizations from authoritative government health data.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/healthdata.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: HealthData.gov
nav: Providers
network: true
overview: 'HealthData.gov is listed with 1 API on the [APIs.io](https://apis.io/) network: SODA API. Tagged areas include Health, Open Data, Federal Government, Medicare, and Medicaid.


  The HealthData.gov catalog on APIs.io includes 1 JSON-LD context.


  HealthData.gov''s developer surface includes developer portal, documentation, authentication, GitHub presence, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 24.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 36.5
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.5
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthdata/healthdata-2026-06-20T182600.png
security:
- kind: domain-security
  name: HealthData.gov Domain Security
  slug: healthdata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: healthdata
tags:
- Health
- Open Data
- Federal Government
- Medicare
- Medicaid
- Hospital Quality
- Drug Utilization
- Public Health
- CMS
- FDA
- NIH
- SODA
- Socrata
website: https://healthdata.gov
---
