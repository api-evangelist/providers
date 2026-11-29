---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: HotelRunner Agentic Access
  operation_count: 15
  slug: hotelrunner-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Connected OTA / sales channel status.
  name: HotelRunner Channels API
  slug: hotelrunner-channels-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Room types, master rates, availability, and restrictions.
  name: HotelRunner Inventory API
  slug: hotelrunner-inventory-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Read-only lookup data used for property and integration setup.
  name: HotelRunner Reference Data API
  slug: hotelrunner-reference-data-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Retrieve, confirm, cancel, and acknowledge reservations.
  name: HotelRunner Reservations API
  slug: hotelrunner-reservations-api
artifact_total: 16
collections:
- collection_type: open
  name: HotelRunner Custom Apps REST Channels API
  slug: open-hotelrunner-channels-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Inventory API
  slug: open-hotelrunner-inventory-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Reference Data API
  slug: open-hotelrunner-reference-data-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Reservations API
  slug: open-hotelrunner-reservations-api
- collection_type: open
  name: HotelRunner Custom Apps REST API
  slug: open-hotelrunner
common:
- group: other
  href: https://artifacts.apis.io/hotelrunner/capabilities/hotelrunner-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hotelrunner-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hotelrunner/agentic-access/hotelrunner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelrunner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hotelrunner/security/hotelrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelrunner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotelrunner/authentication/hotelrunner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelrunner-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hotelrunner
- group: company
  title: ''
  type: Website
  url: https://hotelrunner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hotelrunner.com/
- group: commercial
  href: https://artifacts.apis.io/hotelrunner/plans/hotelrunner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotelrunner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hotelrunner/rate-limits/hotelrunner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotelrunner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotelrunner/finops/hotelrunner-finops.yml
  title: ''
  type: FinOps
  url: finops/hotelrunner-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://hotelrunner.com/en/blog/
created: '2026-07-03'
description: HotelRunner is a Turkey-founded global hospitality technology platform - a channel manager, central reservation system, booking engine, and website/content manager for hotels, apartments, and travel agencies. Its Custom Apps program exposes a token-authenticated REST API (and a legacy OTA-style XML/SOAP API) so a property's PMS or revenue management system can pull room and rate configuration, push availability/rate/restriction updates to connected OTAs and channels, retrieve and acknowledge reservations, and receive real-time reservation pushes via an HTTP webhook callback.
finops:
- has_sources: true
  method: generated
  name: HotelRunner Finops
  primary_unit: ''
  service_category: Hospitality Technology / Channel Management
  slug: hotelrunner-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotelrunner.png
layout: provider
modified: '2026-07-03'
name: HotelRunner
nav: Providers
network: true
overview: 'HotelRunner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Channels API, Inventory API, Reference Data API, and 1 more. Tagged areas include Hospitality, Hotels, Channel Manager, Booking Engine, and PMS.


  The HotelRunner catalog on APIs.io includes 1 Spectral governance ruleset.


  HotelRunner''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: HotelRunner Plans Pricing
  plan_count: 5
  slug: hotelrunner-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: HotelRunner Rate Limits
  slug: hotelrunner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HotelRunner API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: hotelrunner-rules
score:
  band: thin
  composite: 28.5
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
    base: 30.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/hotelrunner/hotelrunner-2026-07-25T221503.png
security:
- kind: authentication
  name: HotelRunner Authentication
  slug: hotelrunner-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HotelRunner Domain Security
  slug: hotelrunner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotelrunner
tags:
- Hospitality
- Hotels
- Channel Manager
- Booking Engine
- PMS
- Travel
website: https://hotelrunner.com/
---
