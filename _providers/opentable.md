---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Restricted REST API for approved partners covering restaurant content, availability, reservations, and CRM. Access is granted through the OpenTable Partner Portal under contractual agreement.
  name: OpenTable Partner API
  slug: partner-api
- description: Widget and reservation embeds for affiliate sites, plus restaurant search/availability for approved partners.
  name: OpenTable Affiliate / Restaurant Search Widgets
  slug: affiliate-api
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/opentable/security/opentable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentable-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opentable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentable
- group: company
  title: ''
  type: Website
  url: https://www.opentable.com/
- group: other
  title: ''
  type: Developer
  url: https://dev.opentable.com/partner-portal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opentable.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opentable.com/restaurant-solutions/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opentable.com/
- group: operate
  title: ''
  type: Support
  url: https://support.opentable.com/
- group: operate
  title: ''
  type: FAQ
  url: https://www.opentable.com/restaurant-solutions/api-partners/faqs/
- group: build
  title: HorizonCalendar (Swift Calendar UI)
  type: Tools
  url: https://github.com/opentable/HorizonCalendar
- group: build
  title: otj-pg-embedded (Java Embedded PostgreSQL)
  type: Tools
  url: https://github.com/opentable/otj-pg-embedded
- group: build
  title: spur-ioc (Node.js Dependency Injection)
  type: Tools
  url: https://github.com/opentable/spur-ioc
- group: build
  title: mercury-bot (Static Translation Bot)
  type: Tools
  url: https://github.com/opentable/mercury-bot
- group: build
  title: eslint-config-opentable (Shared ESLint Config)
  type: Tools
  url: https://github.com/opentable/eslint-config-opentable
- group: commercial
  href: https://artifacts.apis.io/opentable/plans/opentable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentable/rate-limits/opentable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentable/finops/opentable-finops.yml
  title: ''
  type: FinOps
  url: finops/opentable-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.opentable.com/blog/feed/
created: '2026-05-08'
description: OpenTable is a global restaurant reservation platform owned by Booking Holdings. The OpenTable Partner Portal exposes restricted partner APIs for reservations, availability, restaurant content, reviews, and CRM integrations to approved partners.
features:
- description: Programmatic access to restaurant profiles, locations, and metadata for approved partners.
  name: Restaurant Content and Directory
- description: Real-time table availability lookups and reservation booking for partner experiences.
  name: Availability and Reservations
- description: Access to diner reviews and guest/CRM data for approved integrations under contract.
  name: Reviews and Guest Data
- description: Approved partners receive a sandbox for discovery and testing before production access.
  name: Sandbox Environment
finops:
- has_sources: true
  method: generated
  name: OpenTable Finops
  primary_unit: ''
  service_category: Hospitality
  slug: opentable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentable.png
integrations:
- description: OpenTable integrates with point-of-sale systems to sync reservations, covers, and guest spend data with restaurant operations.
  name: POS Integrations
- description: Guest profile, reservation, and review data can flow to partner CRM and marketing tools through approved partner integrations.
  name: CRM and Marketing Platforms
- description: Affiliate sites and third-party platforms embed OpenTable reservation widgets and deep links to surface real-time availability and drive bookings.
  name: Affiliate and Booking Widgets
layout: provider
modified: '2026-06-03'
name: OpenTable
nav: Providers
network: true
overview: 'OpenTable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Reservations, Restaurant, and Booking.


  OpenTable''s developer surface includes documentation, pricing, support, FAQ, tooling, engineering blog, and 13 more developer resources.'
plans:
- name: OpenTable Plans Pricing
  plan_count: 2
  slug: opentable-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: OpenTable Rate Limits
  slug: opentable-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 20.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.0
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opentable/opentable-2026-06-20T191050.png
security:
- kind: domain-security
  name: OpenTable Domain Security
  slug: opentable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opentable
tags:
- Hospitality
- Reservations
- Restaurant
- Booking
use_cases:
- description: Third-party apps and sites embed availability and booking flows to let diners reserve tables without leaving the partner experience.
  name: Embedded Restaurant Booking
- description: Restaurants connect OpenTable to POS, CRM, and operations systems to unify reservation and guest data.
  name: Tech Stack Integration
- description: Affiliate partners surface OpenTable availability and earn from referred reservations.
  name: Affiliate Referrals
website: https://www.opentable.com/
---
