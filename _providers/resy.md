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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Partner-only REST API for reservations, availability, and restaurant metadata. Access is granted through Resy''s partnerships team for approved POS, CRM, loyalty, and discovery integrations. No public '
  name: Resy Partner API
  slug: partner-api
- description: Embeddable "Book with Resy" booking button/widget that restaurants and partners can place on their own websites to drive reservations into Resy. This is the primary publicly available integration surf
  name: Resy Booking Widget
  slug: booking-widget
- description: Resy's web and mobile clients communicate with an internal API at api.resy.com. This API is not publicly documented or supported, requires credentials extracted from a logged-in session, and is subjec
  name: Resy Internal Web/Mobile API (Undocumented)
  slug: internal-web-api
artifact_total: 21
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resy.com/privacy
- group: agent
  href: https://artifacts.apis.io/resy/llms/resy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resy-llms.txt
- group: other
  href: https://artifacts.apis.io/resy/hosts/resy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resy-hosts.yml
- group: build
  href: https://artifacts.apis.io/resy/integrations/resy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/resy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/resy/vendors/resy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resy-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://resy.com/join/plans-pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://resy.com/join/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.resy.com/
- group: company
  title: ''
  type: Website
  url: https://www.resy.com/
- group: auth
  href: https://artifacts.apis.io/resy/security/resy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resy-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://resy.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.resy.com/
- group: company
  title: ''
  type: Partners
  url: https://resy.com/join/integrations/
- group: operate
  title: ''
  type: Contact
  url: mailto:api@resy.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resy-inc
- group: commercial
  href: https://artifacts.apis.io/resy/plans/resy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/resy/rate-limits/resy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/resy/finops/resy-finops.yml
  title: ''
  type: FinOps
  url: finops/resy-finops.yml
coverage:
  checked: '2026-12-11'
  detail: GraphQL endpoint at https://blog.resy.com/graphql returns only generic errors and requires query parameters, no machine‑readable schema.
  evidence:
  - status: 200
    url: https://blog.resy.com/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Resy is a restaurant reservation and discovery platform owned by American Express. Resy does not maintain a publicly self-serve developer portal; integration is restricted to approved partners (POS, CRM, loyalty, marketing, and discovery) under direct partnership agreements. The primary public surface is the consumer web and mobile app and an embeddable "Book with Resy" booking widget for restaurants. The unofficial internal client API at api.resy.com has been widely reverse-engineered by the community, but it is undocumented, unsupported, and may change without notice.
features:
- description: Online table reservations, waitlists, and notify lists for diners and restaurants.
  name: Reservation Management
- description: Editorial dining guides, curated lists (e.g. the Resy 100), and search across cities.
  name: Restaurant Discovery
- description: Restaurant-facing operating system for table, guest, and reservation management.
  name: Resy OS
- description: Embeddable "Book with Resy" button restaurants place on their own sites.
  name: Booking Widget
- description: Guestbook, guest communications, and reservation notifications.
  name: Guest CRM and Notifications
finops:
- has_sources: true
  method: generated
  name: Resy Finops
  primary_unit: ''
  service_category: Hospitality
  slug: resy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resy.png
integrations:
- description: Toast, Square, Lightspeed, Aloha, Micros Simphony, Micros 3700, Heartland Xpient, Positouch, Squirrel, Lavu, Maitre D.
  name: POS Systems
- description: Tripleseat for private events and group bookings.
  name: Events and Bookings
- description: Loyalist, Fishbowl CRM, Bloom Intelligence.
  name: CRM and Guest Management
- description: Reserve with Google, MICHELIN, The Infatuation, Meta, Anthropic, Wine Enthusiast.
  name: Discovery and Distribution
- description: Google Analytics.
  name: Analytics
- description: WineDirect, Commerce7.
  name: Winery and eCommerce
layout: provider
modified: '2026-06-03'
name: Resy
nav: Providers
network: true
overview: 'Resy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Reservations, Restaurant, Dining, and Booking.


  Resy''s developer surface includes pricing, getting-started guide, documentation, developer portal, engineering blog, and 15 more developer resources.'
plans:
- name: Resy Plans Pricing
  plan_count: 2
  slug: resy-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Resy Rate Limits
  slug: resy-rate-limits
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 22.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 22.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resy/resy-2026-06-20T193036.png
security:
- kind: domain-security
  name: Resy Domain Security
  slug: resy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resy
tags:
- Hospitality
- Reservations
- Restaurant
- Dining
- Booking
use_cases:
- description: Add the "Book with Resy" booking button to a restaurant website to capture bookings.
  name: Embed Reservations on a Restaurant Site
- description: Approved partners synchronize reservation, guest, and reporting data with POS/CRM systems.
  name: Sync Reservations with POS and CRM
- description: Surface restaurant availability through Resy and partner discovery channels.
  name: Discovery and Marketing Distribution
website: https://www.resy.com/
---
