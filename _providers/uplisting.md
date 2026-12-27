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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Uplisting Agentic Access
  operation_count: 18
  slug: uplisting-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Authenticated account/user context.
  name: Uplisting Account API
  slug: uplisting-account-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Properties available for a date range.
  name: Uplisting Availability API
  slug: uplisting-availability-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Reservations across all connected channels.
  name: Uplisting Bookings API
  slug: uplisting-bookings-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Availability, prices, and restrictions per property and date.
  name: Uplisting Calendar API
  slug: uplisting-calendar-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Guest records tied to bookings (modeled).
  name: Uplisting Guests API
  slug: uplisting-guests-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Guest messaging via the unified inbox (modeled).
  name: Uplisting Messages API
  slug: uplisting-messages-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Properties (listings) in the account.
  name: Uplisting Properties API
  slug: uplisting-properties-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Nightly rates and price adjustments (modeled via the calendar).
  name: Uplisting Rates API
  slug: uplisting-rates-api
- baseURL: https://connect.uplisting.io
  baseurl_source: declared
  description: Endpoints that receive booking change events.
  name: Uplisting Webhooks API
  slug: uplisting-webhooks-api
artifact_total: 27
collections:
- collection_type: open
  name: Uplisting Public and Partner Account API
  slug: open-uplisting-account-api
- collection_type: open
  name: Uplisting Public and Partner Account Availability API
  slug: open-uplisting-availability-api
- collection_type: open
  name: Uplisting Public and Partner Account Bookings API
  slug: open-uplisting-bookings-api
- collection_type: open
  name: Uplisting Public and Partner Account Calendar API
  slug: open-uplisting-calendar-api
- collection_type: open
  name: Uplisting Public and Partner Account Guests API
  slug: open-uplisting-guests-api
- collection_type: open
  name: Uplisting Public and Partner Account Messages API
  slug: open-uplisting-messages-api
- collection_type: open
  name: Uplisting Public and Partner Account Properties API
  slug: open-uplisting-properties-api
- collection_type: open
  name: Uplisting Public and Partner Account Rates API
  slug: open-uplisting-rates-api
- collection_type: open
  name: Uplisting Public and Partner Account Webhooks API
  slug: open-uplisting-webhooks-api
- collection_type: open
  name: Uplisting Public and Partner API
  slug: open-uplisting
common:
- group: other
  href: https://artifacts.apis.io/uplisting/capabilities/uplisting-capability-edges.yml
  title: Uplisting Business Capability Map
  type: CapabilityMap
  url: capabilities/uplisting-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uplisting/agentic-access/uplisting-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uplisting-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uplisting/security/uplisting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplisting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uplisting/authentication/uplisting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uplisting-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uplisting.io/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uplisting
- group: company
  title: ''
  type: Website
  url: https://www.uplisting.io
- group: docs
  title: ''
  type: Documentation
  url: https://support.uplisting.io/docs/api
- group: commercial
  href: https://artifacts.apis.io/uplisting/plans/uplisting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uplisting-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uplisting/rate-limits/uplisting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uplisting-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uplisting/finops/uplisting-finops.yml
  title: ''
  type: FinOps
  url: finops/uplisting-finops.yml
created: '2026-07-03'
description: Uplisting is short-term and vacation rental management software and a channel manager for professional hosts and property managers. It syncs listings, bookings, availability, rates, and guest messaging across Airbnb, Vrbo, and Booking.com, and powers a direct booking website and unified inbox. Uplisting exposes an invite-only Public and Partner REST API at https://connect.uplisting.io for reading properties, bookings, availability, and calendar (prices and restrictions), plus webhooks that push booking changes to partner endpoints. Authentication is HTTP Basic with a Base64-encoded API key generated on the Connect page. Uplisting is part of the AirDNA family.
finops:
- has_sources: true
  method: generated
  name: Uplisting Finops
  primary_unit: ''
  service_category: Property Management Software
  slug: uplisting-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uplisting.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.uplisting.io over HTTP.
  name: Uplisting MCP Server
  slug: uplisting
modified: '2026-07-03'
name: Uplisting
nav: Providers
network: true
overview: 'Uplisting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Availability API, Bookings API, and 6 more. Tagged areas include Vacation Rentals, Short-Term Rental, Channel Manager, Property Management, and Booking.


  The Uplisting catalog on APIs.io includes 1 Spectral governance ruleset.


  Uplisting''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Uplisting Plans Pricing
  plan_count: 3
  slug: uplisting-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Uplisting Rate Limits
  slug: uplisting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Uplisting API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: uplisting-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.32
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
    contract_quality: 49.1
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uplisting/uplisting-2026-09-02T165042.png
security:
- kind: authentication
  name: Uplisting Authentication
  slug: uplisting-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Uplisting Domain Security
  slug: uplisting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uplisting
tags:
- Vacation Rentals
- Short-Term Rental
- Channel Manager
- Property Management
- Booking
- Hospitality
website: https://www.uplisting.io
---
