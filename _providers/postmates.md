---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: 'The Postmates Fleet API (also referred to as the Postmates On-Demand Delivery API and Postmates Anywhere API) was a REST API that let merchants programmatically create delivery jobs, quote pickup and '
  name: Postmates Fleet API (Historical / Deprecated)
  slug: postmates-fleet-api-historical
- description: Uber Direct is the supported successor to the Postmates Fleet and Postmates Customer APIs for programmatic on-demand delivery. Merchants use Direct to quote, create, and track deliveries dispatched to
  name: Uber Direct API (Successor)
  slug: uber-direct-successor
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/postmates/plans/postmates-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postmates-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postmates/rate-limits/postmates-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postmates-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postmates/finops/postmates-finops.yml
  title: ''
  type: FinOps
  url: finops/postmates-finops.yml
- group: auth
  href: https://artifacts.apis.io/postmates/security/postmates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postmates-domain-security.yml
- group: company
  title: Postmates Website
  type: Website
  url: https://postmates.com
- group: company
  title: About Postmates
  type: About
  url: https://postmates.com/about
- group: operate
  title: Postmates Help Center
  type: Support
  url: https://help.uber.com/postmates
- group: other
  title: Uber Completes Acquisition of Postmates
  type: Announcement
  url: https://www.uber.com/newsroom/uber-completes-acquisition-of-postmates/
- group: start
  title: Uber Developer Portal (Successor)
  type: Portal
  url: https://developer.uber.com
- group: docs
  title: Uber Direct API Documentation
  type: Documentation
  url: https://developer.uber.com/docs/deliveries
- group: commercial
  title: Uber Terms of Use
  type: TermsOfService
  url: https://www.uber.com/legal/en/document/?name=general-terms-of-use
- group: commercial
  title: Uber Privacy Notice
  type: PrivacyPolicy
  url: https://www.uber.com/legal/en/document/?name=privacy-notice
- group: other
  title: Postmates on X
  type: X
  url: https://x.com/Postmates
- group: company
  title: Postmates on Facebook
  type: Facebook
  url: https://www.facebook.com/Postmates
- group: company
  title: Postmates on Instagram
  type: Instagram
  url: https://www.instagram.com/postmates
created: '2024-01-01'
description: Postmates was an on-demand delivery platform founded in 2011 that pioneered urban courier-style delivery of food, groceries, alcohol, and convenience goods across the United States. Uber acquired Postmates in December 2020 for approximately $2.65 billion, and by 2023 the Postmates merchant, courier, and consumer experiences were fully absorbed into the Uber Eats and Uber Direct product lines. The historical Postmates Fleet API (courier dispatch) and Postmates Customer API (anonymous delivery) have been retired and replaced by Uber Direct as the supported on-demand delivery API surface. The Postmates consumer brand still operates as a front door that funnels orders into the Uber Eats marketplace. This profile is maintained as a historical record and redirect pointer to the successor Uber developer APIs.
finops:
- has_sources: false
  method: generated
  name: Postmates Finops
  primary_unit: ''
  service_category: API
  slug: postmates-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postmates.png
layout: provider
modified: '2026-05-23'
name: Postmates
nav: Providers
network: true
overview: 'Postmates is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Couriers, Delivery, Food Delivery, and Historical.


  Postmates'' developer surface includes support, developer portal, documentation, and 12 more developer resources.'
plans:
- name: Postmates Plans Pricing
  plan_count: 1
  slug: postmates-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Postmates Rate Limits
  slug: postmates-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postmates/postmates-2026-06-20T192010.png
security:
- kind: domain-security
  name: Postmates Domain Security
  slug: postmates-domain-security
  summary_line: TLSv1.3 · DMARC
slug: postmates
tags:
- Acquired
- Couriers
- Delivery
- Food Delivery
- Historical
- Logistics
- On-Demand
- Restaurant
website: https://postmates.com
---
