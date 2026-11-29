---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Hotelbeds Agentic Access
  operation_count: 13
  slug: hotelbeds-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Activities API from Hotelbeds — 1 operation(s) for activities.
  name: Hotelbeds Activities API
  slug: hotelbeds-activities-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Booking API from Hotelbeds — 5 operation(s) for booking.
  name: Hotelbeds Booking API
  slug: hotelbeds-booking-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Cache API from Hotelbeds — 1 operation(s) for cache.
  name: Hotelbeds Cache API
  slug: hotelbeds-cache-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Content API from Hotelbeds — 3 operation(s) for content.
  name: Hotelbeds Content API
  slug: hotelbeds-content-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Transfers API from Hotelbeds — 1 operation(s) for transfers.
  name: Hotelbeds Transfers API
  slug: hotelbeds-transfers-api
artifact_total: 18
collections:
- collection_type: open
  name: Hotelbeds APItude Activities API
  slug: open-hotelbeds-activities-api
- collection_type: open
  name: Hotelbeds APItude Activities Booking API
  slug: open-hotelbeds-booking-api
- collection_type: open
  name: Hotelbeds APItude Activities Cache API
  slug: open-hotelbeds-cache-api
- collection_type: open
  name: Hotelbeds APItude Activities Content API
  slug: open-hotelbeds-content-api
- collection_type: open
  name: Hotelbeds APItude Activities Transfers API
  slug: open-hotelbeds-transfers-api
- collection_type: open
  name: Hotelbeds APItude API
  slug: open-hotelbeds
common:
- group: company
  title: ''
  type: Blog
  url: https://discover.hotelbeds.com/products-and-services/services-for-distributors/insights
- group: agent
  href: https://artifacts.apis.io/hotelbeds/agentic-access/hotelbeds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelbeds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hotelbeds/security/hotelbeds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelbeds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotelbeds/authentication/hotelbeds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelbeds-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hbxgroup
- group: company
  title: ''
  type: Website
  url: https://www.hotelbeds.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hotelbeds.com/documentation/
- group: commercial
  href: https://artifacts.apis.io/hotelbeds/plans/hotelbeds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotelbeds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hotelbeds/rate-limits/hotelbeds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotelbeds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotelbeds/finops/hotelbeds-finops.yml
  title: ''
  type: FinOps
  url: finops/hotelbeds-finops.yml
created: '2026-06-25'
description: Hotelbeds (now part of HBX Group) is a global B2B travel bedbank and accommodation wholesaler. Its APItude suite of REST APIs lets travel sellers search, price, and book hotels, activities, and transfers, and pull static content and cached availability, authenticated with an Api-key plus a SHA256 X-Signature of the API key, secret, and request timestamp.
finops:
- has_sources: true
  method: generated
  name: Hotelbeds Finops
  primary_unit: ''
  service_category: Travel and Distribution
  slug: hotelbeds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotelbeds.png
layout: provider
modified: '2026-10-06'
name: Hotelbeds
nav: Providers
network: true
overview: 'Hotelbeds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activities API, Booking API, Cache API, and 2 more. Tagged areas include Travel, Hotels, Bedbank, Accommodation, and Booking.


  The Hotelbeds catalog on APIs.io includes 1 Spectral governance ruleset.


  Hotelbeds'' developer surface includes engineering blog, authentication, documentation, and 7 more developer resources.'
plans:
- name: Hotelbeds Plans Pricing
  plan_count: 2
  slug: hotelbeds-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Hotelbeds Rate Limits
  slug: hotelbeds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Hotelbeds API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: hotelbeds-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hotelbeds/hotelbeds-2026-07-25T221500.png
security:
- kind: authentication
  name: Hotelbeds Authentication
  slug: hotelbeds-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Hotelbeds Domain Security
  slug: hotelbeds-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hotelbeds
tags:
- Travel
- Hotels
- Bedbank
- Accommodation
- Booking
website: https://www.hotelbeds.com
---
