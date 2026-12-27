---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: The Waste Connections MyAccount customer portal provides online access to account management, service scheduling, pickup notifications, billing, and payment services for residential and commercial cus
  name: Waste Connections Customer Portal
  slug: waste-connections-customer-portal
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/waste-connections/plans/waste-connections-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waste-connections-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/waste-connections/rate-limits/waste-connections-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/waste-connections-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/waste-connections/finops/waste-connections-finops.yml
  title: ''
  type: FinOps
  url: finops/waste-connections-finops.yml
- group: auth
  href: https://artifacts.apis.io/waste-connections/security/waste-connections-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waste-connections-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waste-connections
- group: company
  title: ''
  type: Website
  url: https://www.wasteconnections.com
- group: start
  title: ''
  type: Portal
  url: https://myaccount.wasteconnections.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.wasteconnections.com/
- group: design
  href: https://artifacts.apis.io/waste-connections/vocabulary/waste-connections-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waste-connections-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/waste-connections/json-ld/waste-connections-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/waste-connections-context.jsonld
created: '2026-03-24'
description: Waste Connections is the third-largest integrated provider of solid waste services in North America, serving approximately nine million residential, commercial, and industrial customers across 46 U.S. states and six Canadian provinces. The company provides non-hazardous waste collection, transfer, disposal, and recycling services, primarily in exclusive and secondary markets. Waste Connections is investing in AI-powered dynamic routing and expanding customer connectivity features through its online customer portal.
finops:
- has_sources: true
  method: generated
  name: Waste Connections Finops
  primary_unit: ''
  service_category: Environmental / Waste Services
  slug: waste-connections-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waste-connections.png
jsonld:
- class_count: 10
  name: Waste Connections Context
  property_count: 13
  slug: waste-connections-context
layout: provider
modified: '2026-05-03'
name: Waste Connections
nav: Providers
network: true
overview: 'Waste Connections is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Environmental Services, Fortune 500, Recycling, Solid Waste, and Sustainability.


  The Waste Connections catalog on APIs.io includes 1 JSON-LD context.


  Waste Connections'' developer surface includes developer portal and 9 more developer resources.'
plans:
- name: Waste Connections Plans Pricing
  plan_count: 1
  slug: waste-connections-plans-pricing
press:
- date: ''
  title: WASTE CONNECTIONS REPORTS SECOND QUARTER ...
  url: https://www.newswire.ca/news-releases/waste-connections-reports-second-quarter-2025-results-and-updates-full-year-outlook-842198739.html
- date: ''
  title: Waste Connections 2025 Annual Report
  url: https://s21.q4cdn.com/540990023/files/doc_financials/2025/ar/index.html
- date: ''
  title: Waste Connections Q4 Earnings
  url: https://www.waste360.com/industry-insights/waste-connections-q4-earnings-highlight-pricing-strength-acquisition-growth-and-expanded-ai-strategy
- date: ''
  title: Waste Connections previews AI, RNG investments for 2026
  url: https://www.wastedive.com/news/waste-connections-q4-earnings-2025-rng-artifical-intelligence/812095/
- date: ''
  title: AMP to Operate Waste Connections Recycling Facility ...
  url: https://ampsortation.com/articles/first-of-its-kind-facility-featuring-fully-integra
random_paper: 20
rate_limits:
- limit_count: 1
  name: Waste Connections Rate Limits
  slug: waste-connections-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/waste-connections/waste-connections-2026-06-20T201242.png
security:
- kind: domain-security
  name: Waste Connections Domain Security
  slug: waste-connections-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waste-connections
tags:
- Environmental Services
- Fortune 500
- Recycling
- Solid Waste
- Sustainability
- Waste Management
website: https://www.wasteconnections.com
---
