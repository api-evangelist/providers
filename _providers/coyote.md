---
access_model:
  confidence: low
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Coyote Logistics Agentic Access
  operation_count: 22
  slug: coyote-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- description: The primary REST API for Coyote Logistics enabling shippers and carriers to integrate freight operations directly into their TMS, WMS, ERP, or accounting systems. Provides real-time freight quotes for
  name: CoyoteGO API
  slug: coyotego-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Associated Entities API API from Coyote Logistics — 1 operation(s) for associated entities api.
  name: Coyote Logistics Associated Entities API
  slug: coyote-associated-entities-api-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Carrier - Available Load APIs API from Coyote Logistics — 2 operation(s) for carrier - available load apis.
  name: Coyote Logistics Carrier - Available Load APIs API
  slug: coyote-carrier-available-load-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Carrier - Booking APIs API from Coyote Logistics — 2 operation(s) for carrier - booking apis.
  name: Coyote Logistics Carrier - Booking APIs API
  slug: coyote-carrier-booking-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Carrier - Offer APIs API from Coyote Logistics — 4 operation(s) for carrier - offer apis.
  name: Coyote Logistics Carrier - Offer APIs API
  slug: coyote-carrier-offer-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Document APIs API from Coyote Logistics — 2 operation(s) for document apis.
  name: Coyote Logistics Document APIs API
  slug: coyote-document-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Shipper - Quoting APIs API from Coyote Logistics — 2 operation(s) for shipper - quoting apis.
  name: Coyote Logistics Shipper - Quoting APIs API
  slug: coyote-shipper-quoting-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Shipper - Shipment APIs API from Coyote Logistics — 4 operation(s) for shipper - shipment apis.
  name: Coyote Logistics Shipper - Shipment APIs API
  slug: coyote-shipper-shipment-apis-api
- baseURL: https://api.coyote.com
  baseurl_source: declared
  description: The Shipper - Tracking APIs API from Coyote Logistics — 4 operation(s) for shipper - tracking apis.
  name: Coyote Logistics Shipper - Tracking APIs API
  slug: coyote-shipper-tracking-apis-api
artifact_total: 165
collections:
- collection_type: open
  name: CoyoteGO Associated Entities API API
  slug: open-coyote-associated-entities-api-api
- collection_type: open
  name: CoyoteGO Associated Entities API Carrier - Available Load APIs API
  slug: open-coyote-carrier-available-load-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Carrier - Booking APIs API
  slug: open-coyote-carrier-booking-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Carrier - Offer APIs API
  slug: open-coyote-carrier-offer-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Document APIs API
  slug: open-coyote-document-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Shipper - Quoting APIs API
  slug: open-coyote-shipper-quoting-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Shipper - Shipment APIs API
  slug: open-coyote-shipper-shipment-apis-api
- collection_type: open
  name: CoyoteGO Associated Entities API Shipper - Tracking APIs API
  slug: open-coyote-shipper-tracking-apis-api
common:
- group: design
  href: https://artifacts.apis.io/coyote/rules/coyote-rules.yml
  title: ''
  type: Spectral
  url: rules/coyote-rules.yml
- group: design
  href: https://artifacts.apis.io/coyote/rules/coyote-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coyote-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coyote/json-ld/coyote-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coyote-context.jsonld
- group: design
  href: https://artifacts.apis.io/coyote/vocabulary/coyote-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coyote-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coyote/data-model/coyote-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coyote-data-model.yml
- group: design
  href: https://artifacts.apis.io/coyote/errors/coyote-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coyote-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coyote/conformance/coyote-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coyote-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coyote/well-known/coyote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coyote-well-known.yml
- group: other
  href: https://artifacts.apis.io/coyote/hosts/coyote-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coyote-hosts.yml
- group: other
  href: https://artifacts.apis.io/coyote/vendors/coyote-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coyote-vendors.yml
- group: other
  title: RXO
  type: ParentCompany
  url: https://apis.io/providers/rxo/
- group: other
  href: https://artifacts.apis.io/coyote/capabilities/coyote-capability-edges.yml
  title: Coyote Logistics Business Capability Map
  type: X-CapabilityMap
  url: capabilities/coyote-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coyote/agentic-access/coyote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coyote-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coyote/security/coyote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coyote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coyote.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api2-dev.coyote.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coyote-team
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coyote-logistics
- group: operate
  title: ''
  type: StatusPage
  url: https://tracking.coyote.com/
- group: other
  title: ''
  type: X
  url: https://x.com/CoyoteLogistics
- group: commercial
  href: https://artifacts.apis.io/coyote/plans/coyote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coyote-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coyote/rate-limits/coyote-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coyote-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coyote/finops/coyote-finops.yml
  title: ''
  type: FinOps
  url: finops/coyote-finops.yml
coverage:
  checked: '2026-12-22'
  detail: API documentation pages return HTML shells and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://api.coyote.com/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Coyote Logistics is a global third-party logistics (3PL) provider and freight brokerage platform, now part of RXO, offering REST APIs for truckload capacity, less-than-truckload (LTL) shipping, freight quoting, shipment tracking, load management, customs brokerage, and supply chain visibility. Originally founded in 2006 and acquired by UPS in 2015, Coyote was subsequently acquired by RXO in 2024. The CoyoteGO API platform serves both shippers and carriers, providing real-time freight quotes, live tracking updates, and load booking capabilities. The API uses OAuth 2.0 client credentials flow and is backed by a network of 100,000 carriers serving 15,000 customers. Integration is available at no additional cost for shippers and carriers working with Coyote, with native connectors to leading TMS, WMS, and ERP systems.
examples:
- key_count: 2
  name: Get _Api_V1_Associatedentities Response 200
  slug: get-_api_v1_associatedentities-response-200
- key_count: 2
  name: Get _Api_V1_Availableloads_{Loadid} Response 200
  slug: get-_api_v1_availableloads_{loadid}-response-200
- key_count: 2
  name: Get _Api_V1_Documents_{Loadid}_{Documenttype} Response 200
  slug: get-_api_v1_documents_{loadid}_{documenttype}-response-200
- key_count: 2
  name: Get _Api_V1_Loads_Search Response 200
  slug: get-_api_v1_loads_search-response-200
- key_count: 2
  name: Get _Api_V1_Loads_{Loadrequestid}_Buildstatus Response 200
  slug: get-_api_v1_loads_{loadrequestid}_buildstatus-response-200
- key_count: 2
  name: Get _Api_V1_Locationstatuses_{Loadid} Response 200
  slug: get-_api_v1_locationstatuses_{loadid}-response-200
- key_count: 2
  name: Get _Api_V1_Locationstatuses_{Loadid}_Latest Response 200
  slug: get-_api_v1_locationstatuses_{loadid}_latest-response-200
- key_count: 2
  name: Get _Api_V1_Offer_{Id} Response 200
  slug: get-_api_v1_offer_{id}-response-200
- key_count: 2
  name: Get _Api_V1_Trackings_{Loadid}_Stopdetails Response 200
  slug: get-_api_v1_trackings_{loadid}_stopdetails-response-200
- key_count: 2
  name: Get _Api_V1_Trackings_{Loadid}_Summaries Response 200
  slug: get-_api_v1_trackings_{loadid}_summaries-response-200
- key_count: 2
  name: Post _Api_V1_Availableloads_Search Request
  slug: post-_api_v1_availableloads_search-request
- key_count: 2
  name: Post _Api_V1_Availableloads_Search Response 200
  slug: post-_api_v1_availableloads_search-response-200
- key_count: 2
  name: Post _Api_V1_Booking Request
  slug: post-_api_v1_booking-request
- key_count: 2
  name: Post _Api_V1_Booking Response 200
  slug: post-_api_v1_booking-response-200
- key_count: 2
  name: Post _Api_V1_Booking Response 409
  slug: post-_api_v1_booking-response-409
- key_count: 2
  name: Post _Api_V1_Documents Request
  slug: post-_api_v1_documents-request
- key_count: 2
  name: Post _Api_V1_Loads Request
  slug: post-_api_v1_loads-request
- key_count: 2
  name: Post _Api_V1_Loads Response 200
  slug: post-_api_v1_loads-response-200
- key_count: 2
  name: Post _Api_V1_Ltlspotquotes Request
  slug: post-_api_v1_ltlspotquotes-request
- key_count: 2
  name: Post _Api_V1_Ltlspotquotes Response 200
  slug: post-_api_v1_ltlspotquotes-response-200
- key_count: 2
  name: Post _Api_V1_Offer_Create Request
  slug: post-_api_v1_offer_create-request
- key_count: 2
  name: Post _Api_V1_Offer_Create Response 200
  slug: post-_api_v1_offer_create-response-200
- key_count: 2
  name: Post _Api_V1_Spotquotes Request
  slug: post-_api_v1_spotquotes-request
- key_count: 2
  name: Post _Api_V1_Spotquotes Response 200
  slug: post-_api_v1_spotquotes-response-200
finops:
- has_sources: true
  method: generated
  name: Coyote Logistics Finops
  primary_unit: ''
  service_category: ''
  slug: coyote-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coyote.png
json_schemas:
- name: Accessorial
  property_count: 2
  slug: accessorial
- name: Address
  property_count: 6
  slug: address
- name: Appointment
  property_count: 4
  slug: appointment
- name: AppointmentDate
  property_count: 2
  slug: appointmentdate
- name: AssociatedEntity
  property_count: 2
  slug: associatedentity
- name: AvailableLoad
  property_count: 4
  slug: availableload
- name: AvailableLoadsFilterMode
  property_count: 0
  slug: availableloadsfiltermode
- name: AvailableLoadsRequest
  property_count: 4
  slug: availableloadsrequest
- name: BookingConflict
  property_count: 4
  slug: bookingconflict
- name: BookingRequest
  property_count: 2
  slug: bookingrequest
- name: BookingRequestStatus
  property_count: 4
  slug: bookingrequeststatus
- name: BookingStatus
  property_count: 0
  slug: bookingstatus
- name: CarrierQuote
  property_count: 12
  slug: carrierquote
- name: Commodity
  property_count: 11
  slug: commodity
- name: Contact
  property_count: 5
  slug: contact
- name: Coyote.Systems.ExternalApi.Contracts.Models.AssociatedEntities.AssociatedEntity
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-associated-entities-associated-entity
- name: Coyote.Systems.ExternalApi.Contracts.Models.AvailableLoads.AvailableLoad
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-available-loads-available-load
- name: Coyote.Systems.ExternalApi.Contracts.Models.AvailableLoads.AvailableLoadsRequest
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-available-loads-available-loads-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.AvailableLoads.PagedAvailableLoads
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-available-loads-paged-available-loads
- name: Coyote.Systems.ExternalApi.Contracts.Models.Booking.BookingRequest
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-booking-booking-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.Booking.BookingRequestStatus
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-booking-booking-request-status
- name: Coyote.Systems.ExternalApi.Contracts.Models.Documents.DocumentRequest
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-documents-document-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.LoadBuilding.LoadRequestStatus
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-load-building-load-request-status
- name: Coyote.Systems.ExternalApi.Contracts.Models.LoadBuilding.Load
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-load-building-load
- name: Coyote.Systems.ExternalApi.Contracts.Models.LoadSearch.LoadSearchResult
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-load-search-load-search-result
- name: Coyote.Systems.ExternalApi.Contracts.Models.Offer.OfferDetails
  property_count: 5
  slug: coyote-coyote-systems-external-api-contracts-models-offer-offer-details
- name: Coyote.Systems.ExternalApi.Contracts.Models.Offer.OfferRequest
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-offer-offer-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.Spot.LTLSpotQuoteRequest
  property_count: 9
  slug: coyote-coyote-systems-external-api-contracts-models-spot-ltlspot-quote-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.Spot.LTLSpotQuote
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-spot-ltlspot-quote
- name: Coyote.Systems.ExternalApi.Contracts.Models.Spot.SpotQuoteRequest
  property_count: 12
  slug: coyote-coyote-systems-external-api-contracts-models-spot-spot-quote-request
- name: Coyote.Systems.ExternalApi.Contracts.Models.Spot.SpotQuote
  property_count: 9
  slug: coyote-coyote-systems-external-api-contracts-models-spot-spot-quote
- name: Coyote.Systems.ExternalApi.Contracts.Models.Tracking.LocationStatus
  property_count: 4
  slug: coyote-coyote-systems-external-api-contracts-models-tracking-location-status
- name: Coyote.Systems.ExternalApi.Contracts.Models.Tracking.StopDetail
  property_count: 2
  slug: coyote-coyote-systems-external-api-contracts-models-tracking-stop-detail
- name: Coyote.Systems.ExternalApi.Contracts.Models.Tracking.Summary
  property_count: 5
  slug: coyote-coyote-systems-external-api-contracts-models-tracking-summary
- name: CurrencyType
  property_count: 0
  slug: currencytype
- name: Customer
  property_count: 2
  slug: customer
- name: DestinationRequirements
  property_count: 8
  slug: destinationrequirements
- name: Dimension
  property_count: 2
  slug: dimension
- name: Distance
  property_count: 2
  slug: distance
- name: DocumentRequest
  property_count: 4
  slug: documentrequest
- name: DriverWorkType
  property_count: 0
  slug: driverworktype
- name: Enums_Currency
  property_count: 0
  slug: enums_currency
- name: Enums_CurrencyType
  property_count: 0
  slug: enums_currencytype
- name: Enums_DimensionUnit
  property_count: 0
  slug: enums_dimensionunit
- name: Enums_DistanceUnit
  property_count: 0
  slug: enums_distanceunit
- name: Enums_DocumentExtensionType
  property_count: 0
  slug: enums_documentextensiontype
- name: Enums_DocumentType
  property_count: 0
  slug: enums_documenttype
- name: Enums_EquipmentType
  property_count: 0
  slug: enums_equipmenttype
- name: Enums_FreightClass
  property_count: 0
  slug: enums_freightclass
- name: Enums_LengthUnitType
  property_count: 0
  slug: enums_lengthunittype
- name: Enums_LimitedAccessType
  property_count: 0
  slug: enums_limitedaccesstype
- name: Enums_MultipleNumberType
  property_count: 0
  slug: enums_multiplenumbertype
- name: Enums_WeightType
  property_count: 0
  slug: enums_weighttype
- name: Enums_WeightUnitType
  property_count: 0
  slug: enums_weightunittype
- name: EquipmentAttributes
  property_count: 33
  slug: equipmentattributes
- name: EquipmentDetails
  property_count: 6
  slug: equipmentdetails
- name: EquipmentType
  property_count: 0
  slug: equipmenttype
- name: Facility
  property_count: 3
  slug: facility
- name: GenericAttributeItem
  property_count: 2
  slug: genericattributeitem
- name: GeoCoordinates
  property_count: 2
  slug: geocoordinates
- name: GeoLocation
  property_count: 2
  slug: geolocation
- name: HazMatClass
  property_count: 0
  slug: hazmatclass
- name: HazMatProperties
  property_count: 3
  slug: hazmatproperties
- name: Load
  property_count: 2
  slug: load
- name: LoadAttributes
  property_count: 49
  slug: loadattributes
- name: LoadBuildStatus
  property_count: 0
  slug: loadbuildstatus
- name: LoadCommodity
  property_count: 24
  slug: loadcommodity
- name: LoadDetail
  property_count: 8
  slug: loaddetail
- name: LoadDetails
  property_count: 8
  slug: loaddetails
- name: LoadEquipmentRequirement
  property_count: 2
  slug: loadequipmentrequirement
- name: LoadEquipmentRequirementType
  property_count: 0
  slug: loadequipmentrequirementtype
- name: LoadRequestStatus
  property_count: 4
  slug: loadrequeststatus
- name: LoadRequirement
  property_count: 2
  slug: loadrequirement
- name: LoadRequirementType
  property_count: 0
  slug: loadrequirementtype
- name: LoadSearchResult
  property_count: 4
  slug: loadsearchresult
- name: LoadStop
  property_count: 4
  slug: loadstop
- name: LoadStopAttributes
  property_count: 86
  slug: loadstopattributes
- name: LoadStopLocationInfo
  property_count: 3
  slug: loadstoplocationinfo
- name: LoadStopProgress
  property_count: 5
  slug: loadstopprogress
- name: LoadStopRequirement
  property_count: 2
  slug: loadstoprequirement
- name: LoadStopRequirementType
  property_count: 0
  slug: loadstoprequirementtype
- name: Location
  property_count: 3
  slug: location
- name: LocationData
  property_count: 4
  slug: locationdata
- name: LocationStatus
  property_count: 4
  slug: locationstatus
- name: LtlLocationData
  property_count: 4
  slug: ltllocationdata
- name: LTLSpotQuote
  property_count: 2
  slug: ltlspotquote
- name: LTLSpotQuoteRequest
  property_count: 9
  slug: ltlspotquoterequest
- name: Milestone
  property_count: 5
  slug: milestone
- name: Mode
  property_count: 0
  slug: mode
- name: OfferDetails
  property_count: 5
  slug: offerdetails
- name: OfferRequest
  property_count: 4
  slug: offerrequest
- name: OfferStatus
  property_count: 0
  slug: offerstatus
- name: OriginRequirements
  property_count: 6
  slug: originrequirements
- name: PackagingType
  property_count: 0
  slug: packagingtype
- name: PagedAvailableLoads
  property_count: 2
  slug: pagedavailableloads
- name: Pagination
  property_count: 3
  slug: pagination
- name: Radius
  property_count: 2
  slug: radius
- name: Rate
  property_count: 2
  slug: rate
- name: RateCode
  property_count: 0
  slug: ratecode
- name: RateItem
  property_count: 6
  slug: rateitem
- name: ReferenceNumber
  property_count: 2
  slug: referencenumber
- name: SpotQuote
  property_count: 9
  slug: spotquote
- name: SpotQuoteRequest
  property_count: 12
  slug: spotquoterequest
- name: StopDetail
  property_count: 2
  slug: stopdetail
- name: StopDetails
  property_count: 5
  slug: stopdetails
- name: StopType
  property_count: 0
  slug: stoptype
- name: Summary
  property_count: 5
  slug: summary
- name: Temperature
  property_count: 2
  slug: temperature
- name: TemperatureSettings
  property_count: 3
  slug: temperaturesettings
- name: TemperatureSettingType
  property_count: 0
  slug: temperaturesettingtype
- name: TemperatureUnit
  property_count: 0
  slug: temperatureunit
- name: TimeSpan
  property_count: 11
  slug: timespan
- name: TrackingAddress
  property_count: 7
  slug: trackingaddress
- name: Unit
  property_count: 0
  slug: unit
- name: Weight
  property_count: 2
  slug: weight
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
- class_count: 112
  name: Coyote Context
  property_count: 346
  slug: coyote-context
layout: provider
modified: '2026-09-16'
name: Coyote Logistics
nav: Providers
network: true
overview: 'Coyote Logistics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Associated Entities API, Carrier - Available Load APIs API, Carrier - Booking APIs API, and 6 more. Tagged areas include Freight Brokerage, Logistics, Truckload, LTL, and Shipping.


  The Coyote Logistics catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Coyote Logistics'' developer surface includes documentation and 22 more developer resources.'
plans:
- name: Coyote Logistics Plans Pricing
  plan_count: 3
  slug: coyote-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Coyote Logistics Rate Limits
  slug: coyote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Coyote Logistics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: coyote-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Coyote Logistics API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 7
  slug: coyote-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coyote/coyote-2026-06-20T175149.png
security:
- kind: domain-security
  name: Coyote Logistics Domain Security
  slug: coyote-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: coyote
tags:
- Freight Brokerage
- Logistics
- Truckload
- LTL
- Shipping
- Supply Chain
- freight quotes
- Shipment Tracking
- Load Management
- 3PL
- Customs Brokerage
- Carrier API
- Shipper API
website: https://coyote.com/
---
