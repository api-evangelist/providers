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
api_count: 1
apis:
- description: A direct system-to-system API that Emirates SkyCargo advertises on its own Digital Booking Channels page, described as connecting a freight forwarder's in-house system for real-time instant booking co
  name: Emirates SkyCargo Host-to-Host API
  slug: emirates-skycargo-host-to-host-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/emirates-skycargo/security/emirates-skycargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emirates-skycargo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skycargo.com/
- group: start
  title: ''
  type: Portal
  url: https://eskycargo.emirates.com/app/offerandorder/
- group: docs
  title: ''
  type: Documentation
  url: https://www.skycargo.com/my-shipments/digital-booking-channels/
- group: docs
  title: ''
  type: Documentation
  url: https://www.skycargo.com/my-shipments/e-awb/
- group: operate
  title: ''
  type: Support
  url: https://www.skycargo.com/contact-support/
- group: operate
  title: ''
  type: FAQ
  url: https://www.skycargo.com/contact-support/frequently-asked-question-faqs/
- group: learn
  title: ''
  type: Training
  url: https://www.skycargo.com/contact-support/e-skycargo-training/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skycargo.com/website-user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skycargo.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.skycargo.com/media-centre
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emirates-skycargo
- group: commercial
  href: https://artifacts.apis.io/emirates-skycargo/terms/emirates-skycargo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emirates-skycargo-terms-of-service.yml
created: '2026-07-30'
description: 'Emirates SkyCargo is the air cargo division of Emirates Airline, headquartered at Dubai International Airport in the United Arab Emirates, moving general freight, pharmaceuticals, perishables, live animals, valuables, mail and courier traffic across a network of more than 140 destinations on six continents using both freighters and passenger-aircraft bellyhold capacity. In the shipment chain it is the airborne carrier leg sitting between the freight forwarder and the ground handler, and it books almost exclusively through intermediaries rather than shippers directly. Its API posture is advertised but not published: Emirates SkyCargo states on its own Digital Booking Channels page that it offers "a direct API connection to your in-house system" covering booking creation, amendments, cancellations and track and trace, yet there is no developer portal, no API reference, no OpenAPI or AsyncAPI document, no base URL and no self-serve signup anywhere on skycargo.com. Access is obtained
  only by emailing SkyCargoAPISupport@emirates.com to negotiate a host-to-host connection, by integrating through the CargoWise transport management system, by submitting Freight Forwarding Requests over EDI, or by booking through the WebCargo, CargoAi, Pelicargo and cargo.one marketplaces, which themselves require IATA/CASS accreditation. The one standard the organization documents on its own surface is IATA e-AWB: agents must sign the IATA Multilateral e-AWB Agreement before submitting FWB and FHL cargo messages over EDI messaging. This is an EDI-and-bilateral-integration carrier with a customer-contract portal veneer, not a public API provider.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emirates-skycargo.png
layout: provider
modified: '2026-07-30'
name: Emirates SkyCargo
nav: Providers
network: true
overview: 'Emirates SkyCargo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, United Arab Emirates, Air Cargo, and Airlines.


  Emirates SkyCargo''s developer surface includes developer portal, documentation, support, FAQ, training material, engineering blog, and 7 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emirates-skycargo/emirates-skycargo-2026-08-07T164847.png
security:
- kind: domain-security
  name: Emirates SkyCargo Domain Security
  slug: emirates-skycargo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emirates-skycargo
tags:
- Logistics
- Supply Chain
- United Arab Emirates
- Air Cargo
- Airlines
- Freight
- Track and Trace
- EDI
- e-AWB
- Standards
- Aviation
website: https://www.skycargo.com/
---
