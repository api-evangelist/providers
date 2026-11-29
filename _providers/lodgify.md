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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Lodgify Agentic Access
  operation_count: 23
  slug: lodgify-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Availability calendars for properties and room types.
  name: Lodgify Availability API
  slug: lodgify-availability-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Booking and reservation lifecycle management.
  name: Lodgify Bookings API
  slug: lodgify-bookings-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Guest conversation threads and messages.
  name: Lodgify Messaging API
  slug: lodgify-messaging-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Vacation rental properties and their room types.
  name: Lodgify Properties API
  slug: lodgify-properties-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Daily rates, rate settings, and priced stay quotes.
  name: Lodgify Rates & Quotes API
  slug: lodgify-rates-quotes-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Event subscriptions for real-time notifications.
  name: Lodgify Webhooks API
  slug: lodgify-webhooks-api
artifact_total: 20
collections:
- collection_type: open
  name: Lodgify Public Availability API
  slug: open-lodgify-availability-api
- collection_type: open
  name: Lodgify Public Availability Bookings API
  slug: open-lodgify-bookings-api
- collection_type: open
  name: Lodgify Public Availability Messaging API
  slug: open-lodgify-messaging-api
- collection_type: open
  name: Lodgify Public Availability Properties API
  slug: open-lodgify-properties-api
- collection_type: open
  name: Lodgify Public Availability Rates & Quotes API
  slug: open-lodgify-rates-quotes-api
- collection_type: open
  name: Lodgify Public Availability Webhooks API
  slug: open-lodgify-webhooks-api
- collection_type: open
  name: Lodgify Public API
  slug: open-lodgify
common:
- group: other
  href: https://artifacts.apis.io/lodgify/capabilities/lodgify-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lodgify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lodgify/agentic-access/lodgify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lodgify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lodgify/security/lodgify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lodgify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lodgify/authentication/lodgify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lodgify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lodgify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lodgify
- group: company
  title: ''
  type: Website
  url: https://www.lodgify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lodgify.com
- group: commercial
  href: https://artifacts.apis.io/lodgify/plans/lodgify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lodgify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lodgify/rate-limits/lodgify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lodgify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lodgify/finops/lodgify-finops.yml
  title: ''
  type: FinOps
  url: finops/lodgify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lodgify.com/blog/feed/
created: '2026-06-25'
description: Lodgify is all-in-one vacation rental software for property owners and managers, providing a website builder, booking engine, channel manager, and property management system. The Lodgify Public API (v1 and v2) exposes a REST interface at https://api.lodgify.com for managing properties, availability, rates and quotes, bookings and reservations, guest messaging, and webhook subscriptions, authenticated with an X-ApiKey header.
finops:
- has_sources: true
  method: generated
  name: Lodgify Finops
  primary_unit: ''
  service_category: Vacation Rental Software
  slug: lodgify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lodgify.png
layout: provider
modified: '2026-06-25'
name: Lodgify
nav: Providers
network: true
overview: 'Lodgify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Availability API, Bookings API, Messaging API, and 3 more. Tagged areas include Vacation Rentals, Property Management, Booking, Channel Manager, and Travel.


  The Lodgify catalog on APIs.io includes 1 Spectral governance ruleset.


  Lodgify''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Lodgify Plans Pricing
  plan_count: 4
  slug: lodgify-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Lodgify Rate Limits
  slug: lodgify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Lodgify API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: lodgify-rules
score:
  band: thin
  composite: 29.8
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
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.0
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 29.8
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
screenshot: https://apis.io/screenshots/lodgify/lodgify-2026-07-25T225448.png
security:
- kind: authentication
  name: Lodgify Authentication
  slug: lodgify-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lodgify Domain Security
  slug: lodgify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lodgify
tags:
- Vacation Rentals
- Property Management
- Booking
- Channel Manager
- Travel
website: https://www.lodgify.com
---
