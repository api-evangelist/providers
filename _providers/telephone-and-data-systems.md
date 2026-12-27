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
api_count: 2
apis:
- description: TDS Telecom provides high-speed broadband, video, and voice services to residential and business customers across more than 900 rural and suburban communities in 30 states. TDS Telecom delivers fiber-
  name: TDS Telecom
  slug: tds-telecom
- description: Array Digital Infrastructure (formerly United States Cellular Corporation / U.S. Cellular) is a wireless infrastructure company that retains approximately 4,400 owned towers, noncontrolling investment
  name: Array Digital Infrastructure
  slug: array-digital-infrastructure
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/telephone-and-data-systems/plans/telephone-and-data-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telephone-and-data-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/telephone-and-data-systems/rate-limits/telephone-and-data-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telephone-and-data-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telephone-and-data-systems/finops/telephone-and-data-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/telephone-and-data-systems-finops.yml
- group: auth
  href: https://artifacts.apis.io/telephone-and-data-systems/security/telephone-and-data-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telephone-and-data-systems-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telephone-and-data-systems
- group: company
  title: ''
  type: Website
  url: https://www.tdsinc.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://www.tdsinc.com/home/default.aspx
- group: company
  title: ''
  type: News
  url: https://www.tdsinc.com/news/default.aspx
- group: company
  title: ''
  type: About
  url: https://www.tdsinc.com/about/our-businesses/default.aspx
- group: operate
  title: ''
  type: Support
  url: https://tdstelecom.com/support.html
description: Telephone and Data Systems (TDS) is a diversified telecommunications holding company providing broadband, video, and voice services across the United States through its subsidiary TDS Telecom, and wireless infrastructure through Array Digital Infrastructure (formerly U.S. Cellular). TDS serves customers in rural and suburban communities across 30 states, delivering fiber-based broadband and advanced connectivity solutions.
finops:
- has_sources: true
  method: generated
  name: Telephone and Data Systems Finops
  primary_unit: ''
  service_category: Telecommunications / Connectivity
  slug: telephone-and-data-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telephone-and-data-systems.png
jsonld:
- class_count: 3
  name: Telephone And Data Systems Context
  property_count: 7
  slug: telephone-and-data-systems-context
layout: provider
modified: '2026-05-03'
name: Telephone and Data Systems
nav: Providers
network: true
overview: 'Telephone and Data Systems is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Broadband, Fiber Internet, Fortune 500, Rural Connectivity, and Telecommunications.


  The Telephone and Data Systems catalog on APIs.io includes 1 JSON-LD context.


  Telephone and Data Systems'' developer surface includes product news, support, and 8 more developer resources.'
plans:
- name: Telephone and Data Systems Plans Pricing
  plan_count: 1
  slug: telephone-and-data-systems-plans-pricing
press:
- date: ''
  title: 'Research Update: Telephone & Data Systems Rtgs Lo'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/3935539
- date: ''
  title: US Signal Earns Spot on CRN 2025 Tech Elite 250 List
  url: https://www.stocktitan.net/news/TDS/us-signal-earns-spot-on-crn-2025-tech-elite-250-u3eafh2exera.html
- date: ''
  title: Telephone & Data Systems Inc. (TDS) AI Stock Analysis
  url: https://www.tipranks.com/stocks/tds/stock-analysis
- date: ''
  title: Telephone And Data Systems, Inc. TDS | US News Best Stocks
  url: https://money.usnews.com/investing/stocks/tds-telephone-and-data-systems-inc
- date: ''
  title: Telephone & Data Systems (TDS) on Track to Boost Fiber Suite
  url: https://finance.yahoo.com/news/telephone-data-systems-tds-track-122312251.html
random_paper: 8
rate_limits:
- limit_count: 1
  name: Telephone and Data Systems Rate Limits
  slug: telephone-and-data-systems-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.18
      facet: regulatory
      mean: 20.4
      score: 5.9
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telephone-and-data-systems/telephone-and-data-systems-2026-06-20T195038.png
security:
- kind: domain-security
  name: Telephone and Data Systems Domain Security
  slug: telephone-and-data-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telephone-and-data-systems
tags:
- Broadband
- Fiber Internet
- Fortune 500
- Rural Connectivity
- Telecommunications
- Wireless Infrastructure
website: https://www.tdsinc.com/
---
