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
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Beds24 Agentic Access
  operation_count: 23
  slug: beds24-agentic-access
  summary_line: 23 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Account-level information, sub-accounts, and users.
  name: Beds24 Accounts API
  slug: beds24-accounts-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Refresh and access token management and diagnostics.
  name: Beds24 Authentication API
  slug: beds24-authentication-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Read, create, and modify reservations across all channels.
  name: Beds24 Bookings API
  slug: beds24-bookings-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: OTA channel connection and mapping management.
  name: Beds24 Channels API
  slug: beds24-channels-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Per-day availability calendar, availability status, and fixed prices.
  name: Beds24 Inventory API
  slug: beds24-inventory-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Invoice items, charges, and payments attached to bookings.
  name: Beds24 Invoices API
  slug: beds24-invoices-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Guest and channel messages attached to bookings.
  name: Beds24 Messages API
  slug: beds24-messages-api
- baseURL: https://api.beds24.com/v2
  baseurl_source: declared
  description: Property and room configuration and bookable offers.
  name: Beds24 Properties API
  slug: beds24-properties-api
artifact_total: 24
collections:
- collection_type: open
  name: Beds24 API V2 Accounts API
  slug: open-beds24-accounts-api
- collection_type: open
  name: Beds24 API V2 Accounts Authentication API
  slug: open-beds24-authentication-api
- collection_type: open
  name: Beds24 API V2 Accounts Bookings API
  slug: open-beds24-bookings-api
- collection_type: open
  name: Beds24 API V2 Accounts Channels API
  slug: open-beds24-channels-api
- collection_type: open
  name: Beds24 API V2 Accounts Inventory API
  slug: open-beds24-inventory-api
- collection_type: open
  name: Beds24 API V2 Accounts Invoices API
  slug: open-beds24-invoices-api
- collection_type: open
  name: Beds24 API V2 Accounts Messages API
  slug: open-beds24-messages-api
- collection_type: open
  name: Beds24 API V2 Accounts Properties API
  slug: open-beds24-properties-api
- collection_type: open
  name: Beds24 API V2
  slug: open-beds24
common:
- group: company
  title: ''
  type: Blog
  url: https://beds24.com/en/company/blog
- group: other
  href: https://artifacts.apis.io/beds24/capabilities/beds24-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/beds24-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beds24/agentic-access/beds24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beds24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beds24/security/beds24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beds24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beds24/authentication/beds24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beds24-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beds24
- group: company
  title: ''
  type: Website
  url: https://beds24.com
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.beds24.com/index.php/Category:API_V2
- group: commercial
  href: https://artifacts.apis.io/beds24/plans/beds24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beds24-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beds24/rate-limits/beds24-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beds24-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beds24/finops/beds24-finops.yml
  title: ''
  type: FinOps
  url: finops/beds24-finops.yml
created: '2026-07-03'
description: Beds24 is a vacation rental and hotel channel manager, property management system (PMS), and online booking engine. It synchronizes availability, rates, and reservations across OTAs such as Booking.com, Airbnb, Expedia, Vrbo, and Google, and exposes a documented REST API (v2 at api.beds24.com/v2, with a legacy JSON/XML v1) for reading and writing bookings, properties, room inventory, availability calendars, prices, invoices, channels, and account data. API V2 uses expiring access tokens generated from refresh tokens, scoped permissions, optional IP whitelisting, and a credit-based rate limit enforced per account over a rolling 5-minute window.
finops:
- has_sources: true
  method: generated
  name: Beds24 Finops
  primary_unit: ''
  service_category: Hospitality and Property Management
  slug: beds24-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beds24.png
layout: provider
modified: '2026-10-06'
name: Beds24
nav: Providers
network: true
overview: 'Beds24 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Authentication API, Bookings API, and 5 more. Tagged areas include Vacation Rentals, Hotels, Channel Manager, Property Management System, and Booking Engine.


  The Beds24 catalog on APIs.io includes 1 Spectral governance ruleset.


  Beds24''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Beds24 Plans Pricing
  plan_count: 5
  slug: beds24-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Beds24 Rate Limits
  slug: beds24-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Beds24 API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: beds24-rules
score:
  band: thin
  composite: 30.1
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
    base: 32.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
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
    contract_quality: 58.3
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/beds24/beds24-2026-07-25T202622.png
security:
- kind: authentication
  name: Beds24 Authentication
  slug: beds24-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Beds24 Domain Security
  slug: beds24-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: beds24
tags:
- Vacation Rentals
- Hotels
- Channel Manager
- Property Management System
- Booking Engine
- Hospitality
- Reservations
website: https://beds24.com
---
