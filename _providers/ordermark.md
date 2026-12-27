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
  href: https://artifacts.apis.io/ordermark/security/ordermark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordermark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ordermark.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordermark.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ordermark.com/terms
- group: commercial
  href: https://artifacts.apis.io/ordermark/terms/ordermark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ordermark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ordermark/privacy/ordermark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ordermark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ordermark/eligibility/ordermark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ordermark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ordermark/ai-preferences/ordermark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ordermark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ordermark/data-license/ordermark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ordermark-data-license.yml
created: '2026-07-17'
description: Ordermark is a restaurant technology company that consolidates online food delivery and takeout orders from third-party channels such as DoorDash, Uber Eats, Grubhub, and Postmates into a single dashboard and printer, with menu synchronization, order management, and analytics across delivery partners and 250+ POS systems. Ordermark was acquired by and now operates under UrbanPiper; the ordermark.com property is maintained by UrbanPiper. As of this enrichment pass Ordermark publishes no public developer API, developer portal, API documentation, or SDKs on its own surface. It was surfaced to the API Evangelist network as a Techstars portfolio company lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ordermark.png
layout: provider
modified: '2026-07-20'
name: Ordermark
nav: Providers
network: true
overview: Ordermark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant Technology, Food Delivery, Order Management, and Order Aggregation.
random_paper: 7
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ordermark/ordermark-2026-08-07T190918.png
security:
- kind: domain-security
  name: Ordermark Domain Security
  slug: ordermark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ordermark
tags:
- Company
- Restaurant Technology
- Food Delivery
- Order Management
- Order Aggregation
- POS Integration
- Restaurant
website: https://ordermark.com/
---
