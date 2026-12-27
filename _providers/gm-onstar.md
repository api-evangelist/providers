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
    agentic_commerce: platform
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
  score: 0.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gm-onstar/plans/gm-onstar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gm-onstar-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gm-onstar/well-known/gm-onstar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gm-onstar-well-known.yml
- group: other
  href: https://artifacts.apis.io/gm-onstar/hosts/gm-onstar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gm-onstar-hosts.yml
- group: other
  href: https://artifacts.apis.io/gm-onstar/vendors/gm-onstar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gm-onstar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onstar.com/content/dam/onstar/tcps/html/us/20180227/terms_conditions.html
- group: operate
  title: ''
  type: Support
  url: https://www.onstar.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onstar.com/legal/privacy-statement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onstar.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.onstar.com/
- group: auth
  href: https://artifacts.apis.io/gm-onstar/security/gm-onstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gm-onstar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onstar.com
- group: other
  title: ''
  type: BusinessSolutions
  url: https://www.onstar.com/business-solutions
- group: other
  title: ''
  type: Developer
  url: https://developer.gm.com
- group: other
  title: ''
  type: GeneralMotors
  url: https://www.gm.com
- group: other
  title: ''
  type: PublicSafety
  url: https://www.public-safety.onstar.com
- group: other
  title: ''
  type: Canada
  url: https://www.onstar.ca/en/business-solutions/api-data-services
- group: build
  title: ''
  type: SamsaraIntegration
  url: https://kb.samsara.com/hc/en-us/articles/9792810797709-Integrate-with-General-Motors-OnStar-Business-Solutions
- group: build
  title: ''
  type: SmartcarIntegration
  url: https://smartcar.com/brand/gm
- group: build
  title: ''
  type: GitHub
  url: https://github.com/generalmotors
- group: company
  title: ''
  type: Newsroom
  url: https://news.gm.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OnStar
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OnStar
coverage:
  checked: '2026-12-09'
  detail: The API documentation indicates access is gated through sales or authorized integration partners, with no public OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.gm.com
  reason: auth-required
  state: gated
created: '2026-05-25'
description: GM OnStar is General Motors' connected vehicle services platform, originally launched in 1996 as an in-vehicle safety, security, and concierge service and since extended into a commercial data platform under OnStar Business Solutions. The OnStar Business Solutions API and Data Services product delivers near-real-time embedded telematics straight from properly equipped 2015-model-year-or-newer GM vehicles — Chevrolet, Buick, GMC, and Cadillac — without aftermarket hardware, exposing vehicle location, speed, ignition status, odometer, fuel level, EV state-of-charge and charging status, tire pressure, seatbelt status, diagnostic trouble codes, and driver-behavior events such as hard brake and hard acceleration. The product is packaged into tiered plans (commonly referenced as API Starter and API Pro) and is distributed primarily through OnStar's enterprise channel under the GM Envolve commercial brand, plus integrations with fleet management providers including Samsara, Geotab,
  Wheels, Verizon Connect, and other approved telematic service providers. There is no public self-serve developer portal or published OpenAPI specification — access is gated through GM/OnStar sales (developer.gm.com is a request-access endpoint) or via an authorized integration partner. Consumer-facing OnStar mobile features (remote start, remote lock, vehicle locate, in-vehicle Wi-Fi, Super Cruise telemetry) are delivered through GM's myChevrolet, myBuick, myGMC, and myCadillac apps and are not part of the published API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gm-onstar.png
layout: provider
modified: '2026-05-25'
name: OnStar
nav: Providers
network: true
overview: 'OnStar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Connected Vehicles, Telematics, Fleet Management, and Vehicle Data.


  OnStar''s developer surface includes support, pricing, documentation, GitHub presence, YouTube channel, and 17 more developer resources.'
plans:
- name: OnStar Plans Pricing
  plan_count: 4
  slug: gm-onstar-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gm-onstar/gm-onstar-2026-06-20T181932.png
security:
- kind: domain-security
  name: OnStar Domain Security
  slug: gm-onstar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gm-onstar
tags:
- Automotive
- Connected Vehicles
- Telematics
- Fleet Management
- Vehicle Data
- Vehicle Location
- Vehicle Diagnostics
- Driver Behavior
- Electric Vehicles
- EV Charging
- On Star
- General Motors
- Embedded Connectivity
- OEM Telematics
website: https://www.onstar.com
---
