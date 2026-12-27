---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/chefs-warehouse/security/chefs-warehouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chefs-warehouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chefswarehouse.com
- group: start
  title: B2B Ordering Portal
  type: OrderingPortal
  url: https://order.chefswarehouse.com
- group: other
  title: iOS Ordering App
  type: Application
  url: https://apps.apple.com/us/app/chefs-warehouse/id1287617737
- group: other
  title: Android Ordering App
  type: Application
  url: https://play.google.com/store/apps/details?id=com.chefswarehouse.app
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.chefswarehouse.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-chefs-warehouse
- group: build
  title: GitHub Organization (no public repositories)
  type: GitHubOrganization
  url: https://github.com/chefswarehouse
created: '2026-05-04'
description: 'The Chefs'' Warehouse, Inc. (NASDAQ: CHEF) is a premier distributor of specialty food products to high-end independent restaurants, fine dining establishments, country clubs, hotels, caterers, culinary schools, bakeries, and specialty food stores across North America and the Middle East. The company offers a broad portfolio of artisan, exotic, and signature ingredients spanning center-of-the-plate proteins, specialty dry goods, produce, pastry, cheese and charcuterie, dairy and eggs, oils and vinegars, and kitchen supplies. Customers order through a B2B e-commerce platform (re-platformed to Optimizely B2B in 2021, previously Magento) and companion iOS and Android wholesale-ordering apps built in partnership with Unbound Commerce. As of this profiling, Chefs'' Warehouse does not publish a public developer portal, API documentation, SDKs, or open-source repositories; its digital surface is a buyer-facing ordering experience rather than a programmatic API. This profile documents
  the company''s public footprint for the API Evangelist network.'
image: https://www.chefswarehouse.com/favicon.ico
layout: provider
modified: '2026-06-02'
name: Chefs' Warehouse
nav: Providers
network: true
overview: Chefs' Warehouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Distribution, Specialty Food, Food Service, Wholesale, and Restaurant.
random_paper: 25
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chefs-warehouse/chefs-warehouse-2026-06-20T174307.png
security:
- kind: domain-security
  name: Chefs' Warehouse Domain Security
  slug: chefs-warehouse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chefs-warehouse
tags:
- Food Distribution
- Specialty Food
- Food Service
- Wholesale
- Restaurant
- E-Commerce
- B2B Commerce
- Supply Chain
- Food and Beverage
website: https://www.chefswarehouse.com
---
