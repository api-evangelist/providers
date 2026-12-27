---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: United Auto Credit Corporation dealer financing integration providing non-prime auto lending origination, 24/7 application access, instant credit decisions, and contract printing for dealership partne
  name: UACC Dealer Financing Portal
  slug: uacc-dealer-portal
- description: AI-powered automotive retail analytics platform providing vehicle appraisal intelligence, market promotion data, and profit optimization tools for dealerships, leveraging machine learning across 7 mil
  name: CarStory Automotive Analytics Platform
  slug: carstory-analytics
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/vroom/security/vroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vroom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vroom.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.vroom.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.unitedautocredit.net/dealers/faq
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/vroom-project
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vroom
- group: company
  title: ''
  type: Blog
  url: https://ir.vroom.com/news-events/press-releases/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unitedautocredit.net/dealerpartners.aspx
- group: operate
  title: ''
  type: StatusPage
  url: https://ir.vroom.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/vroomcars
- group: commercial
  href: https://artifacts.apis.io/vroom/plans/vroom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vroom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vroom/rate-limits/vroom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vroom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vroom/finops/vroom-finops.yml
  title: ''
  type: FinOps
  url: finops/vroom-finops.yml
created: '2026-06-13'
description: Vroom, Inc. is a Houston-based automotive technology company that operated as an online used vehicle retailer offering no-haggle pricing, nationwide home delivery, and digital financing. In January 2024 Vroom ceased direct-to-consumer e-commerce vehicle sales and pivoted to focus on its two B2B subsidiaries — United Auto Credit Corporation (UACC), a non-prime automotive finance lender serving 7,300+ dealerships, and CarStory, an AI-powered analytics and digital retail services platform processing over 7 million vehicle listings per day. The company exited Chapter 11 bankruptcy protection in January 2025. Current API-adjacent services include the UACC dealer portal for financing origination and the CarStory analytics platform for inventory appraisal, promotion, and profit tracking — both available to dealer partners under negotiated B2B agreements.
finops:
- has_sources: false
  method: generated
  name: Vroom Finops
  primary_unit: ''
  service_category: ''
  slug: vroom-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vroom.png
jsonld:
- class_count: 0
  name: Vroom Context
  property_count: 6
  slug: vroom-context
layout: provider
modified: '2026-06-13'
name: Vroom
nav: Providers
network: true
overview: 'Vroom is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Used Vehicles, Vehicle Financing, Auto Finance, and Dealer Analytics.


  The Vroom catalog on APIs.io includes 1 JSON-LD context.


  Vroom''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Vroom Plans Pricing
  plan_count: 2
  slug: vroom-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Vroom Rate Limits
  slug: vroom-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vroom/vroom-2026-06-20T201143.png
security:
- kind: domain-security
  name: Vroom Domain Security
  slug: vroom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vroom
tags:
- Automotive
- Used Vehicles
- Vehicle Financing
- Auto Finance
- Dealer Analytics
- AI Analytics
- Non-Prime Lending
- Vehicle Inventory
website: https://www.vroom.com
---
