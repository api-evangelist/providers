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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Query and mutate client (customer) records synced from Boulevard's CRM - profiles, contact details, custom fields, loyalty point balances, and appointment history. Third parties such as Klaviyo and Ex
  name: Boulevard Admin API - Clients & CRM
  slug: boulevard-admin-clients-crm-api
- description: Read and sync appointment, staff, and location data across a business's calendar - past, current, and future appointments, professional rosters, and the physical/virtual locations services are deliver
  name: Boulevard Admin API - Appointments, Staff & Locations
  slug: boulevard-admin-appointments-scheduling-api
- description: 'Access recurring membership and prepaid package data - plan status, renewal state, and entitlements. Membership lifecycle changes are also pushed outbound as MEMBERSHIP_CREATED, MEMBERSHIP_CANCELLED, '
  name: Boulevard Admin API - Memberships & Packages
  slug: boulevard-admin-memberships-packages-api
- description: Issue and manage stored-value gift cards, service vouchers, and account credit adjustments as a certified payment facilitator. Documented mutations include `CreateGiftCard`, `vouchersCreate`, and `cre
  name: Boulevard Admin API - Payments, Gift Cards & Vouchers
  slug: boulevard-admin-payments-gift-cards-api
- description: Build custom, on-brand self-booking experiences on top of a cart workflow - create a cart for a location, add a selected purchasable (service) item, reserve an available timeslot, attach a tokenized c
  name: Boulevard Client API - Booking Cart & Checkout
  slug: boulevard-client-booking-cart-api
- description: Public-facing catalog reads that power a booking widget before a client ever creates a cart - business and location lookup, bookable service categories, staff/professional listings, and bookable dates
  name: Boulevard Client API - Catalog & Availability
  slug: boulevard-client-catalog-availability-api
- description: A narrow, non-GraphQL REST endpoint (`POST https://vault.blvd.co/cards/tokenize`, confirmed in the public `promotion-demo` reference client's source) used to exchange raw card details for a reusable p
  name: Boulevard Tokenization API
  slug: boulevard-tokenization-api
artifact_total: 12
collections:
- collection_type: open
  name: Boulevard API
  slug: open-boulevard
common:
- group: company
  title: ''
  type: Blog
  url: https://www.joinblvd.com/blog
- group: auth
  href: https://artifacts.apis.io/boulevard/security/boulevard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boulevard-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Boulevard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boulevard
- group: company
  title: ''
  type: Website
  url: https://www.joinblvd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.joinblvd.com/
- group: commercial
  href: https://artifacts.apis.io/boulevard/plans/boulevard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boulevard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boulevard/rate-limits/boulevard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boulevard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boulevard/finops/boulevard-finops.yml
  title: ''
  type: FinOps
  url: finops/boulevard-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.joinblvd.com/rss.xml
created: '2026-07-03'
description: Boulevard is a client experience platform purpose-built for appointment-based self-care businesses - hair salons, spas, medspas, barbershops, and nail salons. The platform covers self-scheduling, CRM, marketing, payments (as a certified PayFac), and reporting. Boulevard exposes its integration surface as GraphQL - a Client API for building custom booking experiences and an Admin API for syncing business operations data (clients, appointments, staff, locations, memberships, gift cards) - plus a separate Tokenization API for PCI-scope-reducing card capture. API access is gated to the Enterprise tier and provisioned through a developer sandbox (business ID + API key) via the Boulevard Developer Portal.
finops:
- has_sources: true
  method: generated
  name: Boulevard Finops
  primary_unit: ''
  service_category: Vertical SaaS - Salon, Spa & Med Spa Management
  slug: boulevard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boulevard.png
layout: provider
modified: '2026-10-06'
name: Boulevard
nav: Providers
network: true
overview: 'Boulevard is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Salon Software, Spa Software, Med Spa, Appointment Scheduling, and GraphQL.


  Boulevard''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Boulevard Plans Pricing
  plan_count: 5
  slug: boulevard-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Boulevard Rate Limits
  slug: boulevard-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/boulevard/boulevard-2026-07-25T203646.png
security:
- kind: domain-security
  name: Boulevard Domain Security
  slug: boulevard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boulevard
tags:
- Salon Software
- Spa Software
- Med Spa
- Appointment Scheduling
- GraphQL
- CRM
- Payments
- Self-Care
- Scheduling
website: https://www.joinblvd.com/
---
