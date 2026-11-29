---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Hospitable Agentic Access
  operation_count: 13
  slug: hospitable-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- description: Hospitable v2 webhooks push near-real-time event notifications (reservation.created, reservation.changed, property.created/changed/deleted/merged, message.created, review.created) as JSON POST request
  name: Hospitable Webhooks API
  slug: hospitable-webhooks-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Nightly availability, pricing, and restrictions per property.
  name: Hospitable Calendar API
  slug: hospitable-calendar-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Channel listings (Airbnb, Vrbo, Booking.com, direct) mapped to a property.
  name: Hospitable Listings API
  slug: hospitable-listings-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Guest-host message threads per reservation.
  name: Hospitable Messages API
  slug: hospitable-messages-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Vacation rental properties connected to the account.
  name: Hospitable Properties API
  slug: hospitable-properties-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Bookings across all connected channels.
  name: Hospitable Reservations API
  slug: hospitable-reservations-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: Guest reviews and host responses.
  name: Hospitable Reviews API
  slug: hospitable-reviews-api
- baseURL: https://public.api.hospitable.com/v2
  baseurl_source: declared
  description: The authenticated Hospitable user.
  name: Hospitable User API
  slug: hospitable-user-api
artifact_total: 23
collections:
- collection_type: open
  name: Hospitable Public Calendar API
  slug: open-hospitable-calendar-api
- collection_type: open
  name: Hospitable Public Calendar Listings API
  slug: open-hospitable-listings-api
- collection_type: open
  name: Hospitable Public Calendar Messages API
  slug: open-hospitable-messages-api
- collection_type: open
  name: Hospitable Public Calendar Properties API
  slug: open-hospitable-properties-api
- collection_type: open
  name: Hospitable Public Calendar Reservations API
  slug: open-hospitable-reservations-api
- collection_type: open
  name: Hospitable Public Calendar User API
  slug: open-hospitable-user-api
- collection_type: open
  name: Hospitable Public API v2
  slug: open-hospitable
common:
- group: company
  title: ''
  type: Blog
  url: https://hospitable.com/blog
- group: other
  href: https://artifacts.apis.io/hospitable/capabilities/hospitable-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hospitable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hospitable/agentic-access/hospitable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hospitable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hospitable/security/hospitable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hospitable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hospitable/authentication/hospitable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hospitable-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hospitable
- group: company
  title: ''
  type: Website
  url: https://hospitable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hospitable.com/docs/public-api-docs/
- group: commercial
  href: https://artifacts.apis.io/hospitable/plans/hospitable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hospitable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hospitable/rate-limits/hospitable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hospitable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hospitable/finops/hospitable-finops.yml
  title: ''
  type: FinOps
  url: finops/hospitable-finops.yml
created: '2026-07-03'
description: Hospitable (formerly Smartbnb) is a short-term and vacation rental automation platform for Airbnb, Vrbo, Booking.com, and direct-booking hosts and property managers. It centralizes multi-channel calendar syncing, AI-powered guest messaging in a unified inbox, cleaning and operations tasks, reviews, and a direct booking website. The Hospitable Public API v2 is a REST API at https://public.api.hospitable.com/v2 that lets hosts and vendors programmatically manage properties, channel listings, reservations, guest messaging, calendar availability and pricing, and reviews, authenticated with OAuth 2.0 (for vendors) or Personal Access Tokens (for personal use). v2 webhooks push reservation, property, message, and review events to a host's server.
finops:
- has_sources: true
  method: generated
  name: Hospitable Finops
  primary_unit: ''
  service_category: Vacation Rental Management Software
  slug: hospitable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hospitable.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hospitable.com over HTTP.
  name: Hospitable MCP Server
  slug: hospitable
modified: '2026-10-06'
name: Hospitable
nav: Providers
network: true
overview: 'Hospitable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Calendar API, Listings API, Messages API, and 5 more. Tagged areas include Vacation Rentals, Short-Term Rental, Property Management, Airbnb, and Hospitality.


  The Hospitable catalog on APIs.io includes 1 Spectral governance ruleset.


  Hospitable''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Hospitable Plans Pricing
  plan_count: 5
  slug: hospitable-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Hospitable Rate Limits
  slug: hospitable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Hospitable API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: hospitable-rules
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
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 32.1
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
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
screenshot: https://apis.io/screenshots/hospitable/hospitable-2026-07-25T221454.png
security:
- kind: authentication
  name: Hospitable Authentication
  slug: hospitable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hospitable Domain Security
  slug: hospitable-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hospitable
tags:
- Vacation Rentals
- Short-Term Rental
- Property Management
- Airbnb
- Hospitality
- Automation
website: https://hospitable.com/
---
