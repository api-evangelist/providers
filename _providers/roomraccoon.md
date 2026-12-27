---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/roomraccoon/security/roomraccoon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomraccoon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomraccoon.com
- group: other
  title: ''
  type: Platform
  url: https://roomraccoon.com/platform/
- group: other
  title: ''
  type: PMS
  url: https://roomraccoon.com/solutions/hotel-management-software/
- group: other
  title: ''
  type: ChannelManager
  url: https://roomraccoon.com/platform/channel-manager/
- group: other
  title: ''
  type: BookingEngine
  url: https://roomraccoon.com/platform/booking-engine/
- group: other
  title: ''
  type: Payments
  url: https://roomraccoon.com/platform/payments/
- group: other
  title: ''
  type: Solutions
  url: https://roomraccoon.com/solutions/
- group: build
  title: ''
  type: Integrations
  url: https://roomraccoon.com/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://roomraccoon.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://roomraccoon.com/blog/
- group: company
  title: ''
  type: About
  url: https://roomraccoon.com/about-roomraccoon/
- group: company
  title: ''
  type: Careers
  url: https://roomraccoon.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://roomraccoon.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://help.roomraccoon.com/
- group: operate
  title: ''
  type: ConnectivityContact
  url: mailto:connectivity@roomraccoon.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roomraccoon
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/roomraccoon
created: '2026-05-25'
description: 'RoomRaccoon is an all-in-one hotel management software platform for independent hotels, B&Bs, guesthouses, hostels, and small chains, founded in 2017 by Tymen van Dyl and Nadja Buckenberger and headquartered in Breda, Netherlands with major operations in Cape Town, South Africa, plus offices in Valencia, Spain and Lisbon, Portugal. The platform bundles a cloud Property Management System (PMS), a Channel Manager that synchronises rates, availability, and restrictions across 200+ OTAs, metasearch engines, GDSs, and bedbanks, a commission-free Booking Engine for direct website bookings with bookable add-ons, RaccoonPay for integrated, multi-currency guest payments, and RaccoonRev for competitor insights and revenue management. RoomRaccoon advertises 400+ integrations with partners such as Booking.com, Expedia, Lightspeed, and Sage, and was named World''s Best Hotel Channel Manager at the 2023 World Travel Tech Awards. A connectivity / partner API exists at api.roomraccoon.com
  (e.g. POS endpoint at /api/?type=POS&version=2) but is access-controlled: prospective integrators must request an API key and Hotel ID by emailing connectivity@roomraccoon.com, and no public OpenAPI specification, public SDKs, or public GitHub organisation are published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roomraccoon.png
layout: provider
modified: '2026-05-25'
name: RoomRaccoon
nav: Providers
network: true
overview: 'RoomRaccoon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Hotel Management, Property Management System, and PMS.


  RoomRaccoon''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roomraccoon/roomraccoon-2026-06-20T193221.png
security:
- kind: domain-security
  name: RoomRaccoon Domain Security
  slug: roomraccoon-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: roomraccoon
tags:
- Hospitality
- Hotels
- Hotel Management
- Property Management System
- PMS
- Channel Manager
- Booking Engine
- Payments
- Revenue Management
- Independent Hotels
- Bed And Breakfast
- Guesthouse
- Travel
- Software-as-a-Service
website: https://roomraccoon.com
---
