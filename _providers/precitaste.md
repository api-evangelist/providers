---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://precitaste.com/
- group: company
  title: ''
  type: Blog
  url: https://precitaste.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://precitaste.com/customer-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://precitaste.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://precitaste.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/precitaste/llms/precitaste-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precitaste-llms.txt
- group: auth
  href: https://artifacts.apis.io/precitaste/security/precitaste-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precitaste-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/precitaste/plans/precitaste-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precitaste-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/precitaste/rate-limits/precitaste-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/precitaste-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/precitaste/terms/precitaste-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/precitaste-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/precitaste/privacy/precitaste-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/precitaste-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/precitaste/eligibility/precitaste-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/precitaste-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/precitaste/data-license/precitaste-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/precitaste-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PreciTaste sells an AI kitchen-management platform to restaurant operators and consumes point-of-sale data through partner integrations such as Toast rather than publishing an API of its own; precitaste.com/api/ and /developers/ both 404, the api., docs., app., developer. and portal. subdomains do not resolve in DNS, and the company's own llms.txt maps 30+ canonical URLs without naming a single developer, API, or integration page.
  evidence:
  - status: 404
    url: https://precitaste.com/api/
  - status: 404
    url: https://precitaste.com/developers/
  - status: 404
    url: https://precitaste.com/openapi.json
  - status: 200
    url: https://precitaste.com/llms.txt
  - status: 404
    url: https://precihub.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'PreciTaste is an AI kitchen management platform for restaurants and foodservice operators. Founded as PreciBake by Ingo and Laura Stork-Wersborg, with offices in New York City, Munich, and India, the company applies demand forecasting and computer vision to kitchen operations: forecasting demand from sales, weather and event signals, telling crews what to prep and cook and how much, planning hourly production, driving predictive inventory ordering, and tracking food levels on the line in real time. Its modules include Do''Cast demand forecasting, Daily Prep Management, Hourly Production Planning, Predictive Ordering, Recipe Viewer, Checklist, Label Printer, Real-Time Food Tracking and Data Analytics, sold into QSR, fast-casual, full-service, c-store and in-store bakery operations and deployed across 5,000+ locations. PreciTaste consumes restaurant point-of-sale data through partner integrations such as Toast rather than publishing a developer API of its own.'
image: https://precitaste.com/og-default.jpg
layout: provider
modified: '2026-08-26'
name: PreciTaste
nav: Providers
network: true
overview: 'PreciTaste is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Restaurant, Food Service, and Demand Forecasting.


  PreciTaste''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: PreciTaste Plans Pricing
  plan_count: 0
  slug: precitaste-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: PreciTaste Rate Limits
  slug: precitaste-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/precitaste/precitaste-2026-09-02T151910.png
security:
- kind: domain-security
  name: PreciTaste Domain Security
  slug: precitaste-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: precitaste
tags:
- Company
- Artificial Intelligence
- Restaurant
- Food Service
- Demand Forecasting
- Computer Vision
- Kitchen Operations
- Inventory
- Food Waste
website: https://precitaste.com/
---
