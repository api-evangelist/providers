---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Converts a license plate number and state into a VIN with full vehicle decode (year, make, model, trim). Each QuickVIN lookup includes access to a CARFAX Vehicle History Report. Available to lenders, '
  name: CARFAX QuickVIN API
  slug: quickvin-api
- description: Enables automotive repair shops and DMS/SMS providers to submit vehicle service and repair records to CARFAX. Data is transmitted via FTP batch upload. Integration requires a CARFAX Service Data Trans
  name: CARFAX Service History Reporting API
  slug: service-history-reporting-api
- description: 'Provides Market-Based and History-Based vehicle valuations for lenders, insurers, and government entities. Market-Based values use machine learning on year, make, model, trim, odometer, location, and '
  name: CARFAX Vehicle Valuation API
  slug: vehicle-valuation-api
- description: Delivers comprehensive VIN-level data in ten groupings including vehicle description, demographic information, activity logs, problem indicators, damage assessment, ownership history, and fraud detect
  name: CARFAX VIN Scan Detail API
  slug: vin-scan-detail-api
- description: Enterprise API for retrieving CARFAX Vehicle History Reports (VHR) by VIN. Provides accident and damage history, service records, ownership history, title problems, lemon history, and recall informati
  name: CARFAX Vehicle History Report API
  slug: vehicle-history-report-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/carfax/hosts/carfax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carfax-hosts.yml
- group: other
  href: https://artifacts.apis.io/carfax/vendors/carfax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carfax-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.carfax.com/home
- group: auth
  href: https://artifacts.apis.io/carfax/security/carfax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carfax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carfax.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.carfax.com/company/partners
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/CARFAX
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carfax
- group: company
  title: ''
  type: Blog
  url: https://www.carfax.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.carfax.com/vehicle-history-reports/
- group: operate
  title: ''
  type: StatusPage
  url: https://support.carfax.com/
- group: other
  title: ''
  type: X
  url: https://x.com/carfaxinc
- group: commercial
  href: https://artifacts.apis.io/carfax/plans/carfax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carfax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carfax/rate-limits/carfax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carfax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carfax/finops/carfax-finops.yml
  title: ''
  type: FinOps
  url: finops/carfax-finops.yml
coverage:
  checked: '2026-12-08'
  detail: Provider's API documentation pages return rendered 403 error pages, preventing access to machine-readable specs.
  evidence:
  - status: 403
    url: https://apireference.carfax.ca/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: CARFAX is a vehicle history reporting company that provides VIN-based history reports, dealer inventory solutions, QuickVIN license plate decoding, and used car valuations based on service records, accident history, ownership history, and title data. APIs are available to dealers, lenders, insurers, and service shops through enterprise partnership agreements.
finops:
- has_sources: false
  method: generated
  name: CARFAX Finops
  primary_unit: ''
  service_category: ''
  slug: carfax-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carfax.png
layout: provider
modified: '2026-07-25'
name: CARFAX
nav: Providers
network: true
overview: 'CARFAX is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Vehicle Valuation API, and 4 more. Tagged areas include Vehicle History, VIN Lookup, Automotive, Used Cars, and Dealer Tools.


  CARFAX''s developer surface includes support, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: CARFAX Plans Pricing
  plan_count: 6
  slug: carfax-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: CARFAX Rate Limits
  slug: carfax-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 22.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 23.8
  previous_composite: 20.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carfax/carfax-2026-06-20T173958.png
security:
- kind: domain-security
  name: CARFAX Domain Security
  slug: carfax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carfax
tags:
- Vehicle History
- VIN Lookup
- Automotive
- Used Cars
- Dealer Tools
- Insurance
- Lending
- QuickVIN
- Service History
website: https://www.carfax.com
---
