---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - x-api-posture
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: Private connected-vehicle backend (formerly branded Subaru STARLINK) that powers the MySubaru mobile app and owner portal. Supports remote lock / unlock, remote engine start with climate control, vehi
  name: MySubaru Connected Services API
  slug: mysubaru-connected-services-api
- description: Plan tier surface (2026+ model years) covering SOS Emergency Assistance, Enhanced Roadside Assistance, Locate Vehicle, plus the premium remote engine start and climate control add-ons. Subscription, p
  name: MySubaru Companion Plan API
  slug: mysubaru-companion-plan-api
- description: Plan tier surface (2016-2025 model years) covering safety and security protection services with an upper tier adding Remote Engine Start and Remote Vehicle Locate. Same private backend as MySubaru Con
  name: MySubaru Safety & Security Plan API
  slug: mysubaru-safety-security-plan-api
- description: In-vehicle 4G LTE Wi-Fi hotspot service delivered through a partnership with AT&T. Activation, plan management, and data billing are handled by AT&T's connected-car backend, not by Subaru. No Subaru-s
  name: Subaru AT&T Wi-Fi Hotspot API
  slug: subaru-att-wifi-hotspot-api
- description: In-vehicle satellite and streaming audio service delivered through SiriusXM. Trial activation, subscription, and entitlements are managed by SiriusXM. Subaru does not expose a developer API for this s
  name: Subaru SiriusXM API
  slug: subaru-siriusxm-api
- description: Web-facing dealer locator and inventory search powering subaru.com. Backed by an internal HTTP service; not documented or offered as a public developer API.
  name: Subaru Dealer Locator API
  slug: subaru-dealer-locator-api
- description: VIN-based recall lookup exposed through subaru.com. Backed by an internal service that aggregates Subaru and NHTSA recall data; not offered as a public API. NHTSA itself provides a public VIN recall A
  name: Subaru Recall Lookup API
  slug: subaru-recall-lookup-api
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/subaru-of-america/security/subaru-of-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subaru-of-america-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.subaru.com/
- group: start
  title: ''
  type: Owner Portal
  url: https://www.mysubaru.com/
- group: company
  title: ''
  type: About
  url: https://www.subaru.com/our-company/about-us.html
- group: other
  title: ''
  type: Connected Services
  url: https://www.subaru.com/owners/connected-services.html
- group: other
  title: ''
  type: STARLINK / MySubaru
  url: https://www.subaru.com/owners/starlink.html
- group: operate
  title: ''
  type: Support
  url: https://www.subaru.com/customer-support.html
- group: other
  title: ''
  type: Vehicle Recalls
  url: https://www.subaru.com/owners/vehicle-recalls.html
- group: company
  title: ''
  type: Press Room
  url: https://media.subaru.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/subaru-of-america
- group: other
  title: ''
  type: X
  url: https://x.com/subaru_usa
- group: commercial
  href: https://artifacts.apis.io/subaru-of-america/plans/subaru-of-america-plans-pricing.yml
  title: ''
  type: Plans Pricing
  url: plans/subaru-of-america-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/subaru-of-america/rate-limits/subaru-of-america-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/subaru-of-america-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/subaru-of-america/finops/subaru-of-america-finops.yml
  title: ''
  type: FinOps
  url: finops/subaru-of-america-finops.yml
created: '2026-05-23'
description: Subaru of America, Inc. is the United States subsidiary of Subaru Corporation (Japan), headquartered in Camden, New Jersey. SOA sells, services, and supports the Subaru lineup through more than 600 U.S. dealers and operates the MySubaru / STARLINK connected-vehicle platform that powers the MySubaru mobile app, owner portal, remote vehicle commands, safety and security services, in-vehicle Wi-Fi, and dealer integration. None of these surfaces are exposed as a public developer API; all known interfaces are private, OEM-internal, or partner-only.
finops:
- has_sources: false
  method: generated
  name: Subaru of America Finops
  primary_unit: vehicle-month
  service_category: Connected Vehicle / Telematics
  slug: subaru-of-america-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/subaru-of-america.png
layout: provider
modified: '2026-05-23'
name: Subaru of America
nav: Providers
network: true
overview: 'Subaru of America is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automobiles, Automotive, Cars, Vehicles, and Connected Vehicles.


  Subaru of America''s developer surface includes support and 13 more developer resources.'
plans:
- name: Subaru of America Plans Pricing
  plan_count: 5
  slug: subaru-of-america-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Subaru of America Rate Limits
  slug: subaru-of-america-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/subaru-of-america/subaru-of-america-2026-06-20T194631.png
security:
- kind: domain-security
  name: Subaru of America Domain Security
  slug: subaru-of-america-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: subaru-of-america
tags:
- Automobiles
- Automotive
- Cars
- Vehicles
- Connected Vehicles
- Telematics
- OEM
website: https://www.subaru.com/
---
