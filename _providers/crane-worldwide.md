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
api_count: 1
apis:
- description: The Crane Worldwide Logistics API is a REST API that lets partners and customers connect their systems directly to Crane's logistics platform. Through a single approved API key, developers can request
  name: Crane Worldwide Logistics API
  slug: crane-worldwide-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/crane-worldwide/plans/crane-worldwide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crane-worldwide-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crane-worldwide/rate-limits/crane-worldwide-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crane-worldwide-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crane-worldwide/finops/crane-worldwide-finops.yml
  title: ''
  type: FinOps
  url: finops/crane-worldwide-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.craneww.com/insights
- group: auth
  href: https://artifacts.apis.io/crane-worldwide/security/crane-worldwide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crane-worldwide-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crane-worldwide-logistics_2
- group: company
  title: ''
  type: Website
  url: https://www.craneww.com/
- group: start
  title: ''
  type: Portal
  url: https://api-portal.craneww.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.craneww.com/api/documentation/
- group: company
  title: ''
  type: About
  url: https://www.craneww.com/about-us/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.craneww.com/contact-us/
- group: other
  title: ''
  type: Services
  url: https://www.craneww.com/services/
- group: company
  title: ''
  type: News
  url: https://www.craneww.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.craneww.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.craneww.com/terms-of-use/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.craneww.com/llms.txt
- group: other
  href: https://artifacts.apis.io/crane-worldwide/privacy/crane-worldwide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crane-worldwide-privacy-policy.yml
created: '2024-11-07'
description: Crane Worldwide Logistics is a global third-party logistics provider delivering air freight, ocean freight, customs brokerage, warehousing, trucking, and supply chain solutions across more than 30 countries. Crane exposes a developer API portal powered by Tyk that gives partners and customers programmatic access to shipment, booking, and tracking data across the company's supply chain operations.
finops:
- has_sources: false
  method: generated
  name: Crane Worldwide Logistics Finops
  primary_unit: request
  service_category: API
  slug: crane-worldwide-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crane-worldwide.png
layout: provider
modified: '2026-10-06'
name: Crane Worldwide Logistics
nav: Providers
network: true
overview: 'Crane Worldwide Logistics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3PL, Air Freight, Customs Brokerage, Distribution, and Freight.


  Crane Worldwide Logistics'' developer surface includes engineering blog, developer portal, documentation, product news, and 13 more developer resources.'
plans:
- name: Crane Worldwide Logistics Plans Pricing
  plan_count: 3
  slug: crane-worldwide-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Crane Worldwide Logistics Rate Limits
  slug: crane-worldwide-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crane-worldwide/crane-worldwide-2026-06-20T175210.png
security:
- kind: domain-security
  name: Crane Worldwide Logistics Domain Security
  slug: crane-worldwide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crane-worldwide
tags:
- 3PL
- Air Freight
- Customs Brokerage
- Distribution
- Freight
- Logistics
- Ocean Freight
- Supply Chain
- Trucking
- Warehousing
- Fortune 1000
website: https://www.craneww.com/
---
