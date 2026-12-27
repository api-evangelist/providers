---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AK Steel Holding Corporation investor relations portal providing access to financial reports, SEC filings, news releases, and shareholder information. Following acquisition by Cleveland-Cliffs in 2020
  name: AK Steel Investor Relations
  provenance: unpublished
  slug: investor-relations
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/ak-steel-holding/finops/ak-steel-holding-finops.yml
  title: ''
  type: FinOps
  url: finops/ak-steel-holding-finops.yml
- group: auth
  href: https://artifacts.apis.io/ak-steel-holding/security/ak-steel-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ak-steel-holding-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ak-steel-holding/lifecycle/ak-steel-holding-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ak-steel-holding-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ak-steel-holding/llms/ak-steel-holding-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ak-steel-holding-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ak-steel-holding/plans/ak-steel-holding-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ak-steel-holding-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ak-steel-holding/rate-limits/ak-steel-holding-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ak-steel-holding-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ak-steel
coverage:
  checked: '2026-08-30'
  detail: 'AK Steel Holding was absorbed into Cleveland-Cliffs on 2020-03-13 and has no web presence left to read: aksteel.com is still registered and routes mail to Cleveland-Cliffs'' Microsoft 365 tenant, but the apex, www and ir subdomains publish no DNS address record at all, so probes fail at resolution and never reach an HTTP status.'
  evidence:
  - status: <no response>
    url: https://ir.aksteel.com/
  - status: <no response>
    url: https://www.aksteel.com/
  - status: 404
    url: https://www.clevelandcliffs.com/.well-known/api-catalog
  - status: 200
    url: https://www.clevelandcliffs.com/news/news-releases/detail/35/cleveland-cliffs-completes-acquisition-of-ak-steel
  reason: defunct
  state: none
created: '2025-01-01'
description: AK Steel Holding Corporation was a leading producer of flat-rolled carbon, stainless, and electrical steel products, as well as carbon and stainless tubular products, primarily serving the automotive, infrastructure, manufacturing, and electrical power markets. AK Steel was acquired by Cleveland-Cliffs Inc. in March 2020 and now operates as a subsidiary.
features:
- description: High-quality flat-rolled carbon steel products serving automotive and manufacturing sectors, including advanced high-strength steel grades for lightweighting applications.
  name: Flat-Rolled Carbon Steel
- description: Stainless and electrical steel products for infrastructure, manufacturing, and electrical power generation applications.
  name: Stainless Steel Products
- description: Carbon and stainless tubular products and related customer solutions through subsidiary operations.
  name: Tubular Products
- description: Specialized automotive steel production including hot- and cold-stamped components, die design, and tooling services.
  name: Automotive Steel Solutions
finops:
- has_sources: true
  method: generated
  name: AK Steel Holding Finops
  primary_unit: ''
  service_category: Steel / Manufacturing
  slug: ak-steel-holding-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ak-steel-holding.png
layout: provider
modified: '2026-09-15'
name: AK Steel Holding
nav: Providers
network: true
overview: AK Steel Holding publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Automotive, Manufacturing, Materials, Steel, and Metals.
plans:
- name: AK Steel Holding Plans Pricing
  plan_count: 0
  slug: ak-steel-holding-plans-pricing
press:
- date: ''
  title: AK Steel Holding Management Discusses Q3 2013 Results
  url: https://seekingalpha.com/article/1761112-ak-steel-holding-management-discusses-q3-2013-results-earnings-call-transcript
- date: ''
  title: AK Steel and TimkenSteel report higher EPS and revenue ...
  url: https://www.proactiveinvestors.com/companies/news/207943/ak-steel-and-timkensteel-report-higher-eps-and-revenue-in-3q-results-but-fall-short-of-expectations-207943.html
- date: ''
  title: Cleveland-Cliffs Looks to AK Steel Acquisition, New HBI ...
  url: https://www.industrialinfo.com/news/article/cleveland-cliffs-looks-to-ak-steel-acquisition-new-hbi-plant-for-positive-outlook-in-2020--281603
- date: ''
  title: Ak steel prices stock offering at $4.4 per share
  url: https://www.reuters.com/article/business/ak-steel-prices-stock-offering-at-44-per-share-idUSASD08G5X/
- date: ''
  title: AK Steel Holding (AKS,N) reports earnings for 3d qtr to Sept 30
  url: https://www.nytimes.com/1995/10/12/business/ak-steel-holding-aksn-reports-earnings-for-3d-qtr-to-sept-30.html
random_paper: 16
rate_limits:
- limit_count: 0
  name: AK Steel Holding Rate Limits
  slug: ak-steel-holding-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ak-steel-holding/ak-steel-holding-2026-06-20T171441.png
security:
- kind: domain-security
  name: AK Steel Holding Domain Security
  slug: ak-steel-holding-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ak-steel-holding
tags:
- Automotive
- Manufacturing
- Materials
- Steel
- Metals
- Fortune 500
- Defunct
use_cases:
- description: Steel suppliers and automotive OEMs source advanced high-strength steel for vehicle body structures and components.
  name: Automotive Manufacturing
- description: Utilities and electrical equipment manufacturers source specialized electrical steel for transformers and motors.
  name: Electrical Power Infrastructure
- description: Infrastructure projects source flat-rolled carbon steel for structural applications.
  name: Construction and Infrastructure
---
