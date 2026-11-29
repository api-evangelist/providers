---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Smoobu Agentic Access
  operation_count: 19
  slug: smoobu-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Properties / listings in the Smoobu account.
  name: Smoobu Apartments API
  slug: smoobu-apartments-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Guest contact records.
  name: Smoobu Guests API
  slug: smoobu-guests-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Reservation messages and unified inbox threads.
  name: Smoobu Messaging API
  slug: smoobu-messaging-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Daily rates, prices, availability, and booking availability checks.
  name: Smoobu Rates and Availability API
  slug: smoobu-rates-and-availability-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Bookings across all connected channels and their price elements.
  name: Smoobu Reservations API
  slug: smoobu-reservations-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: The authenticated Smoobu account.
  name: Smoobu User API
  slug: smoobu-user-api
artifact_total: 20
collections:
- collection_type: open
  name: Smoobu Apartments API
  slug: open-smoobu-apartments-api
- collection_type: open
  name: Smoobu Apartments Guests API
  slug: open-smoobu-guests-api
- collection_type: open
  name: Smoobu Apartments Messaging API
  slug: open-smoobu-messaging-api
- collection_type: open
  name: Smoobu Apartments Rates and Availability API
  slug: open-smoobu-rates-and-availability-api
- collection_type: open
  name: Smoobu Apartments Reservations API
  slug: open-smoobu-reservations-api
- collection_type: open
  name: Smoobu Apartments User API
  slug: open-smoobu-user-api
- collection_type: open
  name: Smoobu API
  slug: open-smoobu
common:
- group: other
  href: https://artifacts.apis.io/smoobu/capabilities/smoobu-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/smoobu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smoobu/agentic-access/smoobu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smoobu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smoobu/security/smoobu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smoobu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smoobu/authentication/smoobu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smoobu-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smoobu
- group: company
  title: ''
  type: Website
  url: https://www.smoobu.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smoobu.com/
- group: commercial
  href: https://artifacts.apis.io/smoobu/plans/smoobu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smoobu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smoobu/rate-limits/smoobu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smoobu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smoobu/finops/smoobu-finops.yml
  title: ''
  type: FinOps
  url: finops/smoobu-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.smoobu.com/blog/
created: '2026-07-03'
description: Smoobu is an all-in-one vacation rental channel manager and property management system for short-term rental hosts and property managers. It synchronizes availability, rates, and reservations across Airbnb, Booking.com, Vrbo, and other channels, and provides a booking website, unified guest inbox, automated messaging, guest online check-in, invoicing, and dynamic pricing. The Smoobu REST API (base https://login.smoobu.com/api) lets Professional subscribers and integration partners read and write apartments, reservations, rates and availability, guests, and guest messages, and receive webhook notifications when bookings change. Authentication is via an API key header (with HMAC-signed requests recommended and OAuth 2 available for partners).
finops:
- has_sources: true
  method: generated
  name: Smoobu Finops
  primary_unit: ''
  service_category: Vacation Rental Management Software
  slug: smoobu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smoobu.png
layout: provider
modified: '2026-07-03'
name: Smoobu
nav: Providers
network: true
overview: 'Smoobu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Apartments API, Guests API, Messaging API, and 3 more. Tagged areas include Vacation Rentals, Channel Manager, Property Management, Short-Term Rental, and Reservations.


  The Smoobu catalog on APIs.io includes 1 Spectral governance ruleset.


  Smoobu''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Smoobu Plans Pricing
  plan_count: 4
  slug: smoobu-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Smoobu Rate Limits
  slug: smoobu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Smoobu API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: smoobu-rules
score:
  band: thin
  composite: 29.1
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
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/smoobu/smoobu-2026-09-02T155950.png
security:
- kind: authentication
  name: Smoobu Authentication
  slug: smoobu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Smoobu Domain Security
  slug: smoobu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: smoobu
tags:
- Vacation Rentals
- Channel Manager
- Property Management
- Short-Term Rental
- Reservations
- Hospitality
website: https://www.smoobu.com
---
