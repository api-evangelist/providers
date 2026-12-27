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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Service Points
  name: DB Schenker Delivery Point API
  phrasing_intents:
  - id: DeliveryPoint_GetAllServicePoints
    intent: List service points in a country
    question: Which DB Schenker service points exist in a given country?
  - id: DeliveryPoint_GetNearestServicePoint
    intent: Find service points near a location
    question: What service points are nearest to a postal code or address?
  phrasing_ops: 2
  slug: db-schenker-deliverypoint-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Service Points
  name: DB Schenker Delivery Point2 API
  phrasing_intents:
  - id: DeliveryPoint2_GetServicePoint
    intent: Get a service point by number
    question: How do I look up a DB Schenker service point by its number?
  - id: DeliveryPoint2_GetAllServicePoints
    intent: List all service points in a country
    question: Which service points exist in a given country?
  - id: DeliveryPoint2_GetNearestServicePoint
    intent: Find service points near a location
    question: Which service points are nearest to a postal code or address?
  phrasing_ops: 3
  slug: db-schenker-deliverypoint2-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Service Points
  name: DB Schenker Delivery Point3 API
  phrasing_intents:
  - id: DeliveryPoint3_GetServicePoint
    intent: Look up a service point by number
    question: How do I find the address of a specific service point?
  - id: DeliveryPoint3_GetAllServicePoints
    intent: List all service points in a country
    question: Which service points exist in a given country?
  - id: DeliveryPoint3_GetNearestServicePoint
    intent: Find the nearest service point to an address
    question: What is the closest service point to a given address?
  - id: DeliveryPoint3_GetBox
    intent: Get an iBox by address
    question: How do I find the iBox at a given address?
  - id: DeliveryPoint3_GetNearestBoxes
    intent: Find iBoxes near a location
    question: Which iBoxes are nearest to a customer's address?
  - id: DeliveryPoint3_GetNearestTerminal
    intent: Find terminals near an address
    question: What terminals are closest to a given address?
  phrasing_ops: 6
  slug: db-schenker-deliverypoint3-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Service Points
  name: DB Schenker Delivery Point4 API
  phrasing_intents:
  - id: DeliveryPoint4_GetServicePoint
    intent: Look up a service point
    question: How do I find the address and hours of a service point in a country?
  - id: DeliveryPoint4_GetAllServicePoints
    intent: List all service points in a country
    question: Which service points exist in a given country?
  - id: DeliveryPoint4_GetNearestServicePoint
    intent: Find service points near a location
    question: Which service points are closest to a postal code or address?
  - id: DeliveryPoint4_GetTerminal
    intent: Look up a terminal
    question: How do I find the address and hours of a terminal?
  - id: DeliveryPoint4_GetAllTerminals
    intent: List all terminals in a country
    question: Which terminals exist in a given country?
  - id: DeliveryPoint4_GetNearestTerminal
    intent: Find terminals near a location
    question: Which terminals are closest to a postal code or address?
  phrasing_ops: 6
  slug: db-schenker-deliverypoint4-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: 'Responsible for all Web API functions related to EDI (For example: Register, Register Return)'
  name: DB Schenker Edi API
  phrasing_intents:
  - id: Edi_RegisterEdi
    intent: Register an EDI shipment
    question: How do I create a new EDI shipment for a customer?
  - id: Edi_RegisterReturnEdi
    intent: Register a return EDI shipment
    question: How do I register a return shipment over EDI?
  phrasing_ops: 2
  slug: db-schenker-edi-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to HITTA
  name: DB Schenker Extended Delivery Point API
  phrasing_intents:
  - id: ExtendedDeliveryPoint_GetAllServicePoints
    intent: List service points in a country
    question: Which service points exist in a given country?
  phrasing_ops: 1
  slug: db-schenker-extendeddeliverypoint-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for (QR) print codes.
  name: DB Schenker Print Code API
  phrasing_intents:
  - id: PrintCode_GetQRCode
    intent: Get a shipment's QR print code
    question: How do I get the QR print code for a shipment?
  - id: PrintCode_GetQRCodeImage
    intent: Get a shipment's QR code as an image
    question: Can I download a shipment's QR code as a PNG image?
  phrasing_ops: 2
  slug: db-schenker-printcode-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to handling sorting codes in MANET.
  name: DB Schenker Sorting Code API
  phrasing_intents:
  - id: SortingCode_GetSortingCode
    intent: Get a sorting code for a postal code
    question: What sorting code corresponds to a given postal code?
  phrasing_ops: 1
  slug: db-schenker-sortingcode-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Advanced Track and Trace.
  name: DB Schenker Track And Trace Advanced2 API
  phrasing_intents:
  - id: TrackAndTraceAdvanced2_GetParcel
    intent: Track a parcel by reference
    question: How do I track a shipment using a reference number?
  phrasing_ops: 1
  slug: db-schenker-trackandtraceadvanced2-api
- baseURL: https://parcelservices-se.dbschenker.com/Apipartner
  baseurl_source: declared
  description: Responsible for all Web API functions related to Boxes Track and Trace.
  name: DB Schenker Track And Trace Boxes API
  phrasing_intents:
  - id: TrackAndTraceBoxes_GetParcel
    intent: Track a parcel by reference
    question: How do I track a shipment using its barcode?
  phrasing_ops: 1
  slug: db-schenker-trackandtraceboxes-api
artifact_total: 16
collections:
- collection_type: open
  name: Partner services API V1.
  slug: open-db-schenker-partner-services-v1-swagger
- collection_type: open
  name: Partner services API V2.
  slug: open-db-schenker-partner-services-v2-swagger
- collection_type: open
  name: Partner services API V3.
  slug: open-db-schenker-partner-services-v3-swagger
- collection_type: open
  name: Partner services API V4.
  slug: open-db-schenker-partner-services-v4-swagger
common:
- group: auth
  href: https://artifacts.apis.io/db-schenker/security/db-schenker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/db-schenker-domain-security.yml
- group: other
  href: https://artifacts.apis.io/db-schenker/capabilities/db-schenker-capability-edges.yml
  title: DB Schenker Business Capability Map
  type: CapabilityMap
  url: capabilities/db-schenker-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.dbschenker.com/
- group: docs
  title: ''
  type: APIReference
  url: https://parcelservices-se.dbschenker.com/Apipartner/swagger/ui/index
- group: docs
  title: ''
  type: Documentation
  url: https://parcelservices-se.dbschenker.com/Apipartner/Help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dbschenker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/db-schenker
- group: docs
  title: ''
  type: SupportDocumentation
  url: https://help.eschenker.dbschenker.com/helpsystem/content/
- group: other
  title: ''
  type: SuccessorOrganization
  url: https://www.dsv.com/en
created: '2026-07-30'
description: DB Schenker (Schenker AG, headquartered in Essen, Germany) is one of the world's largest freight forwarders and contract logistics providers, moving air, ocean, land and rail freight and running warehousing for shippers across roughly 1,850 locations. As a forwarder it sits in the intermediation layer of the supply chain — between the shipper who owns the cargo and the carriers, terminals and customs authorities who move and clear it — buying capacity it does not own and reselling visibility it did not have to publish. Its API posture is honestly a customer-contract posture, not a public developer posture. Deutsche Bahn sold DB Schenker to DSV A/S, completing 30 April 2025, and as of this profile www.dbschenker.com 301-redirects to dsv.com while the global developer portal at api-portal.dbschenker.com answers HTTP 410 Gone. The one DB Schenker-branded machine-readable API surface still live is the Nordic parcel "Partner services API" at parcelservices-se.dbschenker.com/Apipartner,
  which publishes four Swagger 2.0 documents openly but returns 401 on every operation without HTTP Basic credentials issued against a signed Swedish transport agreement. Its EDI endpoints are proprietary JSON, not EDIFACT or X12, and no DCSA, IATA ONE Record, GS1 EPCIS or WCO Data Model conformant contract was found on any reachable host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-30'
name: DB Schenker
nav: Providers
network: true
overview: 'DB Schenker publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Delivery Point API, Delivery Point2 API, Delivery Point3 API, and 7 more. Tagged areas include Logistics, Supply Chain, Germany, Freight Forwarding, and Parcel.


  The DB Schenker catalog on APIs.io includes 1 Spectral governance ruleset.


  DB Schenker''s developer surface includes API reference, documentation, and 7 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DB Schenker API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: db-schenker-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 47.2
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 24.8
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/db-schenker/db-schenker-2026-08-07T164220.png
security:
- kind: domain-security
  name: DB Schenker Domain Security
  slug: db-schenker-domain-security
  summary_line: TLSv1.3 · DMARC
slug: db-schenker
tags:
- Logistics
- Supply Chain
- Germany
- Freight Forwarding
- Parcel
- Track and Trace
- Customs
- Air Cargo
- Ocean Freight
- Contract Logistics
- EDI
- Freight
website: https://www.dbschenker.com/
---
