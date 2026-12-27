---
access_model:
  confidence: high
  label: Application approval · portal registration reviewed by LH Cargo API managers
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.lufthansa-cargo.com/partneronboardingprocess
  - https://developer.lufthansa-cargo.com/how-to-connect
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.lufthansa-cargo.com
  baseurl_source: declared
  description: Retrieves the current status of an air freight shipment by IATA Air Waybill, keyed on a 3-digit AWB prefix (020 = Lufthansa Cargo) plus an 8-digit AWB number. Returns the milestone plan, booking, flig
  name: Lufthansa Cargo Shipment Tracking API
  slug: lufthansa-cargo-shipment-tracking-api
- baseURL: https://api.lufthansa-cargo.com
  baseurl_source: declared
  description: Subscription API that pushes shipment milestone updates to a caller-supplied HTTPS callback URL. Create, read, update, delete and list subscriptions for a given Air Waybill and status filter; the Open
  name: Lufthansa Cargo Shipment Tracking Subscribe API
  slug: lufthansa-cargo-shipment-tracking-subscribe-api
- description: 'Prior-agreement API. Lufthansa Cargo''s digital booking connect for forwarders wiring an in-house system to the carrier and for ePlatforms integrating LH Cargo offers and bookings. Documented services '
  name: Lufthansa Cargo Smart Booking API
  slug: lufthansa-cargo-smartbooking-api
- description: Prior-agreement API. Manages advance notification of truck deliveries as an alternative to the Quick Drop-Off/Pick-Up page in the Lufthansa ePortal. Documented functions are Save (create Visit Declara
  name: Lufthansa Cargo TruckPreAdvice API
  slug: lufthansa-cargo-truck-preadvice-api
- description: 'Prior-agreement API behind the smartULD add-on service. Exposes sensory data from smart Unit Load Devices - ambient temperature, battery level, geodata - plus container check status from handling for '
  name: Lufthansa Cargo ULDStatus API
  slug: lufthansa-cargo-uld-status-api
- description: Prior-agreement API product named CargoXML in the Lufthansa Cargo portfolio, referencing the IATA Cargo-XML message standard. The portal publishes an OpenAPI 3.0.3 info block titled "CargoXML APIs" wh
  name: Lufthansa Cargo CargoXML API
  slug: lufthansa-cargo-cargoxml-api
- description: Prior-agreement API product listed as CargoIMP in the portfolio, referencing the legacy IATA Cargo Interchange Message Procedures EDI message set. The portal publishes an OpenAPI 3.0.1 info block titl
  name: Lufthansa Cargo CargoIMP API
  slug: lufthansa-cargo-cargoimp-api
- description: Prior-agreement API product covering airmail carriage for postal operators. The portal publishes an OpenAPI 3.0.3 info block titled "AirMail APIs" whose entire description is the prior-approval notice
  name: Lufthansa Cargo AirMail API
  slug: lufthansa-cargo-airmail-api
- baseURL: https://api.lufthansa-cargo.com
  baseurl_source: declared
  description: The routes API from Lufthansa Cargo — 1 operation(s) for routes.
  name: Lufthansa Cargo Routes API
  slug: lufthansa-cargo-routes-api
- baseURL: https://api.lufthansa-cargo.com
  baseurl_source: declared
  description: The stations API from Lufthansa Cargo — 3 operation(s) for stations.
  name: Lufthansa Cargo Stations API
  slug: lufthansa-cargo-stations-api
artifact_total: 16
collections:
- collection_type: open
  name: Routing Offer API
  slug: open-lufthansa-cargo-routing-offer-api
- collection_type: open
  name: Shipment Tracking API
  slug: open-lufthansa-cargo-shipment-tracking-api
- collection_type: open
  name: Shipment Tracking Subscribe API
  slug: open-lufthansa-cargo-shipment-tracking-subscribe-api
- collection_type: open
  name: Station Information API
  slug: open-lufthansa-cargo-station-information-api
common:
- group: auth
  href: https://artifacts.apis.io/lufthansa-cargo/security/lufthansa-cargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lufthansa-cargo-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lufthansa-cargo.com/en/ci/newsroom
- group: other
  href: https://artifacts.apis.io/lufthansa-cargo/capabilities/lufthansa-cargo-capability-edges.yml
  title: Lufthansa Cargo Business Capability Map
  type: CapabilityMap
  url: capabilities/lufthansa-cargo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.lufthansa-cargo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lufthansa-cargo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lufthansa-cargo.com/how-to-connect
- group: start
  title: ''
  type: Onboarding
  url: https://developer.lufthansa-cargo.com/partneronboardingprocess
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.lufthansa-cargo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://developer.lufthansa-cargo.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.lufthansa-cargo.com/news
- group: start
  title: ''
  type: SignUp
  url: https://developer.lufthansa-cargo.com/login
- group: start
  title: ''
  type: Sandbox
  url: https://developer-test.lufthansa-cargo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LufthansaCargo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lufthansa-cargo
created: '2026-07-30'
description: 'Lufthansa Cargo AG is the air freight arm of the Lufthansa Group, headquartered in Frankfurt, Germany. It sells and operates belly capacity across the Lufthansa passenger fleet plus its own Boeing 777F freighters, and runs the Frankfurt Cargo Center hub, so it sits in the chain as the airline carrier between the freight forwarder and the destination handling agent. Its API posture is real but two-speed: a live Apigee developer portal at developer.lufthansa-cargo.com publishes four OpenAPI 3.0 contracts anonymously downloadable without a login (Routing Offer, Shipment Tracking, Shipment Tracking Subscribe, Station Information), while six further API products in the same portfolio - smartBooking, Truck PreAdvice, ULD Status, AirMail, CargoXML and CargoIMP - are published only as info-block stubs carrying the sentence that access is granted upon prior approval and agreement. Registration is reviewed by Lufthansa Cargo API managers before keys are issued and production access requires
  successful test-environment validation, so this is application-approval, not self-serve. The published REST surface is a proprietary Lufthansa Cargo shape, but it carries open air-cargo vocabulary inside it - IATA AWB prefix 020 plus 8-digit AWB numbers, 3-letter IATA station codes and the IATA cargo status code set (RCS, MAN, DEP, ARR, RCF, NFD, DLV) - while the legacy Cargo-IMP and Cargo-XML EDI message sets remain in the portfolio as gated products and IATA ONE Record went live in July 2026 through the IBS Software ONE Record server rather than as anything Lufthansa Cargo publishes itself.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Lufthansa Cargo
nav: Providers
network: true
overview: 'Lufthansa Cargo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Shipment Tracking API, Shipment Tracking Subscribe API, Routes API, and 7 more. Tagged areas include Logistics, Supply Chain, Germany, Air Cargo, and Freight.


  The Lufthansa Cargo catalog on APIs.io includes 1 Spectral governance ruleset.


  Lufthansa Cargo''s developer surface includes engineering blog, documentation, support, changelog, signup flow, sandbox, and 8 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Lufthansa Cargo API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: lufthansa-cargo-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 55.9
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lufthansa-cargo/lufthansa-cargo-2026-08-07T171824.png
security:
- kind: domain-security
  name: Lufthansa Cargo Domain Security
  slug: lufthansa-cargo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lufthansa-cargo
tags:
- Logistics
- Supply Chain
- Germany
- Air Cargo
- Freight
- Track and Trace
- Standards
- Aviation
website: https://www.lufthansa-cargo.com/
---
