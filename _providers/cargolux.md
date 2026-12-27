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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cargolux/security/cargolux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargolux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cargolux.com/
- group: start
  title: ''
  type: CustomerPortal
  url: https://my.cargolux.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cargolux.com/customer-service/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cargolux.com/your-shipment-s-journey/
- group: other
  title: ''
  type: TrackAndTrace
  url: https://www.cargolux.com/track-and-trace/
- group: other
  title: ''
  type: Schedules
  url: https://www.cargolux.com/flight-scheduler/
- group: other
  title: ''
  type: EAWB
  url: https://www.cargolux.com/your-shipment-s-journey/go-paperless/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cargolux.com/terms-of-use/
- group: other
  title: ''
  type: ConditionsOfCarriage
  url: https://www.cargolux.com/conditions-of-carriage/
- group: other
  title: ''
  type: ConditionsOfContract
  url: https://www.cargolux.com/conditions-of-contract/
- group: commercial
  title: ''
  type: GeneralTermsAndConditions
  url: https://www.cargolux.com/general-terms-and-conditions-of-cargo-sales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cargolux.com/data-protection/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.cargolux.com/cookie-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.cargolux.com/media/media-releases/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargolux-airlines/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CargoluxAirlines
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Cargolux_Intl
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cargolux
- group: operate
  title: ''
  type: Contact
  url: https://www.cargolux.com/contact/
- group: commercial
  href: https://artifacts.apis.io/cargolux/terms/cargolux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cargolux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cargolux/privacy/cargolux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cargolux-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cargolux/data-license/cargolux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cargolux-data-license.yml
created: '2026-07-30'
description: 'Cargolux Airlines International S.A. is Europe''s largest all-cargo airline, headquartered at Luxembourg Findel Airport in Luxembourg and operating a global Boeing 747 freighter network under IATA designator CV and air waybill prefix 172 (with Cargolux Italia on prefix 356). In the logistics chain Cargolux is the main-leg air carrier: it sells capacity to freight forwarders and general sales agents rather than to shippers, hands cargo to terminal and ground handling operators such as its Luxcargo Handling subsidiary, and files customs and security data on behalf of the contracted forwarder. Its API posture is honestly a customer-contract one. Cargolux publishes no developer portal and no machine-readable contract of any kind — developer.cargolux.com, developers.cargolux.com and docs.cargolux.com do not resolve, and /developers, /api, /openapi.json, /swagger.json, /api-docs and /.well-known/ all return 404 on www.cargolux.com. The only public self-service surfaces are HTML:
  a track-and-trace widget and a flight scheduler on the marketing site, plus a login-walled Customer Portal at my.cargolux.com. A real quote-and- booking API exists, but it is a bilateral, commercially negotiated forwarder interface — piloted with Kuehne+Nagel in 2021 and extended to DB Schenker — with no published reference, and it is complemented by indirect distribution through the cargo.one, CargoAi and WebCargo by Freightos marketplaces. Underneath, Cargolux runs IBS Software''s iCargo SaaS cargo management system and holds a large minority stake in Luxembourg''s CHAMP Cargosystems, whose developer.champ.aero portal is the developer surface Cargolux''s ecosystem actually reads — CHAMP''s, not Cargolux''s. IATA e-AWB "Single Process" is documented; no IATA ONE Record or Cargo-XML publication was found.'
layout: provider
modified: '2026-07-30'
name: Cargolux
nav: Providers
network: true
overview: 'Cargolux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, Luxembourg, Air Cargo, and Airlines.


  Cargolux''s developer surface includes documentation, engineering blog, and 21 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cargolux/cargolux-2026-08-07T163019.png
security:
- kind: domain-security
  name: Cargolux Domain Security
  slug: cargolux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cargolux
tags:
- Logistics
- Supply Chain
- Luxembourg
- Air Cargo
- Airlines
- Freight
- Track and Trace
- Standards
- Aviation
website: https://www.cargolux.com/
---
