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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HRSA Health Center Data Service enables users to query for health centers by state, county, or ZIP Code, providing access to federally qualified health center location and service information.
  name: HRSA Health Center Data Service
  slug: hrsa-health-center-data-service
- description: The HRSA Ryan White HIV/AIDS Medical Care Provider Data Service enables users to query for HIV/AIDS care providers around a specified latitude and longitude, supporting access to Ryan White HIV/AIDS P
  name: HRSA Ryan White HIV/AIDS Medical Care Provider Data Service
  slug: hrsa-ryan-white-medical-care-provider
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/health-resources-and-services-administration/plans/health-resources-and-services-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/health-resources-and-services-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/health-resources-and-services-administration/rate-limits/health-resources-and-services-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/health-resources-and-services-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/health-resources-and-services-administration/finops/health-resources-and-services-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/health-resources-and-services-administration-finops.yml
- group: auth
  href: https://artifacts.apis.io/health-resources-and-services-administration/security/health-resources-and-services-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-resources-and-services-administration-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HHS-HRSA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hrsagov
- group: company
  title: ''
  type: Website
  url: https://www.hrsa.gov/
- group: start
  title: ''
  type: Portal
  url: https://data.hrsa.gov
- group: other
  title: ''
  type: Web Services
  url: https://data.hrsa.gov/tools/web-services
- group: operate
  title: ''
  type: Support
  url: https://www.hrsa.gov/about/contact/programsupport.html
created: '2024-12-03'
description: The Health Resources and Services Administration (HRSA) is the primary Federal agency for improving access to health care services for people who are uninsured, isolated, or medically vulnerable. HRSA provides data and web services for healthcare resources, facility locations, and program information.
finops:
- has_sources: false
  method: generated
  name: Health Resources and Services Administration Finops
  primary_unit: request
  service_category: API
  slug: health-resources-and-services-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/health-resources-and-services-administration.png
layout: provider
modified: '2026-04-28'
name: Health Resources and Services Administration
nav: Providers
network: true
overview: 'Health Resources and Services Administration is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Healthcare, Open Data, and Public Health.


  Health Resources and Services Administration''s developer surface includes developer portal, support, and 8 more developer resources.'
plans:
- name: Health Resources and Services Administration Plans Pricing
  plan_count: 3
  slug: health-resources-and-services-administration-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Health Resources and Services Administration Rate Limits
  slug: health-resources-and-services-administration-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 15.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-resources-and-services-administration/health-resources-and-services-administration-2026-06-20T182556.png
security:
- kind: domain-security
  name: Health Resources and Services Administration Domain Security
  slug: health-resources-and-services-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: health-resources-and-services-administration
tags:
- Federal Government
- Healthcare
- Open Data
- Public Health
website: https://www.hrsa.gov/
---
