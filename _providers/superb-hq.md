---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: Logical capability for creating and managing restaurant reservations - availability, floor and table assignment, booking creation and status changes. Superb surfaces this to guests through a hosted bo
  name: Superb Reservations API
  provenance: modeled
  slug: superb-hq-reservations-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/superb-hq/security/superb-hq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superb-hq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superbexperience.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/superbexperience
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.superbexperience.com/en/
- group: company
  title: ''
  type: Partners
  url: https://partner.superbexperience.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.superbexperience.com/platform/integrations
- group: start
  title: ''
  type: SignUp
  url: https://etch.superbexperience.com/reserve/experience
- group: commercial
  href: https://artifacts.apis.io/superb-hq/plans/superb-hq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superb-hq-plans-pricing.yml
- group: other
  title: ''
  type: ProductPage
  url: https://helpcenter.superbexperience.com/en/article/how-to-use-booking-statuses-ne8q0n/
created: '2026-07-05'
description: Superb is a Denmark-based all-in-one Guest Experience Management (GXM) platform for restaurants, cafes and bars, bringing reservations, point of sale, payments, gift cards, online takeaway, guest CRM and marketing together in a single system. Superb does not publish a self-serve, documented public developer API. Guest bookings are taken through a hosted reservation widget, and third-party systems connect through Superb's catalog of pre-built connectors (accounting, payments, staff and stock management, marketing) plus a partner portal at partner.superbexperience.com. Any programmatic reservation, guest, booking or CRM access is partner-gated and arranged directly with Superb. The APIs listed below are logical capability groupings modeled from Superb's public product and help-center material - they are marked endpointsModeled because Superb does not publish endpoint-level REST documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superb-hq.png
layout: provider
modified: '2026-07-25'
name: Superb
nav: Providers
network: true
overview: 'Superb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Reservations, Hospitality, Guest Experience, and GXM.


  Superb''s developer surface includes documentation, signup flow, and 7 more developer resources.'
plans:
- name: Superb Plans Pricing
  plan_count: 3
  slug: superb-hq-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 6.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.37
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/superb-hq/superb-hq-2026-09-02T161214.png
security:
- kind: domain-security
  name: Superb Domain Security
  slug: superb-hq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superb-hq
tags:
- Restaurant
- Reservations
- Hospitality
- Guest Experience
- GXM
- Point-of-Sale
- CRM
- Payments
website: https://www.superbexperience.com/
---
