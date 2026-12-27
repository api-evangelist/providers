---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 3
apis:
- description: Web portal for builders and developers in Vectren/CenterPoint Energy service territories in Indiana and Ohio. Provides self-service tools for ordering new gas and electric service, checking order stat
  name: CenterPoint Energy Builder Portal
  slug: centerpoint-energy-builder-portal
- description: Customer self-service portal providing access to account management, bill pay, usage history, and service requests for residential and business customers in the legacy Vectren service territories of I
  name: CenterPoint Energy Customer Account API
  slug: centerpoint-energy-customer-account-api
- description: Energy data portal for comparing current and historical energy usage, integrating with ENERGY STAR Portfolio Manager for benchmarking, and accessing customizable energy consumption analytics. Availabl
  name: CenterPoint Energy Data Portal
  slug: centerpoint-energy-data-portal
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/vectren/plans/vectren-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vectren-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vectren/rate-limits/vectren-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vectren-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vectren/finops/vectren-finops.yml
  title: ''
  type: FinOps
  url: finops/vectren-finops.yml
- group: auth
  href: https://artifacts.apis.io/vectren/security/vectren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vectren-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vectren-corporation
- group: company
  title: ''
  type: Website
  url: https://www.centerpointenergy.com/en-us/corporate/about-us/vectren-merger
- group: start
  title: ''
  type: Portal
  url: https://vectren.com
- group: start
  title: ''
  type: BuilderPortal
  url: https://builder.vectren.com/web/builder/login/login.jsp
- group: start
  title: ''
  type: Login
  url: https://vectren.com/login
- group: other
  title: ''
  type: MergerInfo
  url: https://investors.centerpointenergy.com/news-releases/news-release-details/centerpoint-energy-and-vectren-complete-merger
created: '2026-03-24'
description: Vectren Corporation was a Fortune 1000 energy holding company headquartered in Evansville (Newburgh), Indiana providing regulated natural gas and electric distribution services to customers in Indiana and Ohio, along with non-regulated infrastructure services and energy efficiency programs. Vectren merged with CenterPoint Energy on February 1, 2019 in a $6 billion transaction, becoming part of the combined company which serves over 7 million metered customers across Arkansas, Indiana, Louisiana, Minnesota, Mississippi, Ohio, Oklahoma, and Texas. Vectren customer-facing portals continue to operate at vectren.com redirecting to CenterPoint Energy services.
features:
- description: Regulated natural gas distribution serving residential and business customers in Indiana and Ohio.
  name: Natural Gas Distribution
- description: Regulated electric transmission and distribution in southwestern Indiana.
  name: Electric Distribution
- description: Self-service portal for new service orders, meter requests, and construction project management.
  name: Builder and Developer Services
- description: Programs and incentives for energy efficiency improvements for residential and commercial customers.
  name: Energy Efficiency Programs
- description: Historical energy usage data and ENERGY STAR Portfolio Manager integration for benchmarking.
  name: Energy Data Portal
- description: Infrastructure services and energy efficiency solutions through Vectren's non-regulated subsidiary.
  name: Non-Regulated Services
finops:
- has_sources: true
  method: generated
  name: Vectren (CenterPoint Energy) Finops
  primary_unit: ''
  service_category: Utility
  slug: vectren-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vectren.png
integrations:
- description: Automated data connection for benchmarking building energy performance.
  name: ENERGY STAR Portfolio Manager
- description: Vectren merged with CenterPoint Energy on February 1, 2019, becoming part of the combined utility.
  name: CenterPoint Energy
layout: provider
modified: '2026-05-03'
name: Vectren (CenterPoint Energy)
nav: Providers
network: true
overview: 'Vectren (CenterPoint Energy) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Utility, Energy, Natural Gas, Regulated Utility, and Utility.


  Vectren (CenterPoint Energy)''s developer surface includes developer portal and 9 more developer resources.'
plans:
- name: Vectren (CenterPoint Energy) Plans Pricing
  plan_count: 1
  slug: vectren-plans-pricing
press:
- date: ''
  title: CenterPoint Energy reports strong Q4 and FY 2025 results
  url: https://investors.centerpointenergy.com/news-releases/news-release-details/centerpoint-energy-reports-strong-q4-and-fy-2025-results-updates
- date: ''
  title: Guggenheim Securities' Post
  url: https://www.linkedin.com/posts/guggenheim-securities_guggenheim-securities-llc-congratulates-activity-7386399675412590592-oxC9
- date: ''
  title: CenterPoint Energy and Vectren complete merger
  url: https://www.prnewswire.com/news-releases/centerpoint-energy-and-vectren-complete-merger-300788450.html
- date: ''
  title: Leading Energy Company Deploys Acuity to Maximize ...
  url: https://www.touchpointone.com/news-events/leading-energy-company-deploys-acuity-to-maximize-contact-center-performance
- date: ''
  title: $6 Billion Merger with CenterPoint Energy, Inc. | Experience
  url: https://www.bakerbotts.com/experience/v/vectren-corporation--6-billion-merger-wi
random_paper: 39
rate_limits:
- limit_count: 1
  name: Vectren (CenterPoint Energy) Rate Limits
  slug: vectren-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vectren/vectren-2026-06-20T200948.png
security:
- kind: domain-security
  name: Vectren (CenterPoint Energy) Domain Security
  slug: vectren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vectren
tags:
- Electric Utility
- Energy
- Natural Gas
- Regulated Utility
- Utility
use_cases:
- description: Builders and developers order new gas and electric service connections for residential and commercial construction.
  name: New Construction Service
- description: Customers manage accounts, pay bills, track usage, and request service changes online.
  name: Account Self-Service
- description: Commercial building managers benchmark energy performance against ENERGY STAR standards.
  name: Energy Benchmarking
- description: Monitor energy consumption trends to identify efficiency opportunities and anomalies.
  name: Usage Monitoring
website: https://www.centerpointenergy.com/en-us/corporate/about-us/vectren-merger
---
