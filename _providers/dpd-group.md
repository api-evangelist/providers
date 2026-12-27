---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: DPD Group Agentic Access
  operation_count: 38
  slug: dpd-group-agentic-access
  summary_line: 38 operations · 26 acting
api_count: 4
apis:
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Lists countries supported by DPD CZ GeoAPI. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Countries API
  slug: geoapi-countries
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Retrieves customer and address data for the authenticated DPD CZ account. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Customers API
  slug: geoapi-customers
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Returns details about the authenticated GeoAPI user. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Me API
  slug: geoapi-me
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Retrieves parcel details, tracking and labels from DPD CZ GeoAPI. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Parcels API
  slug: geoapi-parcels
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Creates and manages pickup orders with DPD CZ. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Pickup Orders API
  slug: geoapi-pickup-orders
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  description: Creates shipments in DPD CZ GeoAPI. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Shipments API
  slug: geoapi-shipments
- baseURL: https://geoapi.dpd.cz/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Lists DPD CZ shipping services available to the account. Part of DPD Czech Republic GeoAPI (v1).
  name: DPD Geo Shipping Services API
  slug: geoapi-shipping-services
- baseURL: https://api.dpdgroup.com
  baseurl_source: declared
  description: DPD Group META-API for creating shipments, generating labels and managing parcels across DPD Group business units.
  name: DPD META-API Shipment
  slug: meta-api-shipping
- description: DPD Belgium/Luxembourg SOAP web service (endofdayservicev10) for DPD shipping, tracking and parcel shop data.
  name: DPD Belgium/Luxembourg endofdayservicev10 SOAP Service
  slug: dpd-belux-endofdayservicev10
- description: DPD Belgium/Luxembourg SOAP web service (loginservicev21) for DPD shipping, tracking and parcel shop data.
  name: DPD Belgium/Luxembourg loginservicev21 SOAP Service
  slug: dpd-belux-loginservicev21
- description: DPD Belgium/Luxembourg SOAP web service (parcellifecycleservicev20) for DPD shipping, tracking and parcel shop data.
  name: DPD Belgium/Luxembourg parcellifecycleservicev20 SOAP Service
  slug: dpd-belux-parcellifecycleservicev20
- description: DPD Belgium/Luxembourg SOAP web service (parcelshopfinderservicev50) for DPD shipping, tracking and parcel shop data.
  name: DPD Belgium/Luxembourg parcelshopfinderservicev50 SOAP Service
  slug: dpd-belux-parcelshopfinderservicev50
- description: DPD Belgium/Luxembourg SOAP web service (shipmentservicev34) for DPD shipping, tracking and parcel shop data.
  name: DPD Belgium/Luxembourg shipmentservicev34 SOAP Service
  slug: dpd-belux-shipmentservicev34
- description: DPD Germany SOAP web service (depotdataservice-v1_0) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany depotdataservice-v1_0 SOAP Service
  slug: dpd-de-depotdataservice-v1_0
- description: DPD Germany SOAP web service (loginservice-v2_0) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany loginservice-v2_0 SOAP Service
  slug: dpd-de-loginservice-v2_0
- description: DPD Germany SOAP web service (parcellifecycleservice-v2_0) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany parcellifecycleservice-v2_0 SOAP Service
  slug: dpd-de-parcellifecycleservice-v2_0
- description: DPD Germany SOAP web service (parcelshopfinderservice-v5_0) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany parcelshopfinderservice-v5_0 SOAP Service
  slug: dpd-de-parcelshopfinderservice-v5_0
- description: DPD Germany SOAP web service (shipmentservice-v3_2) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany shipmentservice-v3_2 SOAP Service
  slug: dpd-de-shipmentservice-v3_2
- description: DPD Germany SOAP web service (shipmentservice-v4_4) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany shipmentservice-v4_4 SOAP Service
  slug: dpd-de-shipmentservice-v4_4
- description: DPD Germany SOAP web service (shipmentservice-v4_5) for DPD shipping, tracking and parcel shop data.
  name: DPD Germany shipmentservice-v4_5 SOAP Service
  slug: dpd-de-shipmentservice-v4_5
- description: DPD Poland SOAP web service (package-obj-services) for DPD shipping, tracking and parcel shop data.
  name: DPD Poland package-obj-services SOAP Service
  slug: dpd-pl-package-obj-services
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The courierOrderTag API from DPD Group, for courierordertag.
  name: DPD Group Courier Order Tag API
  slug: dpd-group-courierordertag-api
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The dropOffPinTag API from DPD Group, for dropoffpintag.
  name: DPD Group Drop Off Pin Tag API
  slug: dpd-group-dropoffpintag-api
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The labelsProtocolsTag API from DPD Group, for labelsprotocolstag.
  name: DPD Group Labels Protocols Tag API
  slug: dpd-group-labelsprotocolstag-api
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The packagesParcelsTag API from DPD Group, for packagesparcelstag.
  name: DPD Group Packages Parcels Tag API
  slug: dpd-group-packagesparcelstag-api
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The postalCodeTag API from DPD Group, for postalcodetag.
  name: DPD Group Postal Code Tag API
  slug: dpd-group-postalcodetag-api
- baseURL: https://dpdservices.dpd.com.pl
  baseurl_source: declared
  description: The returnParcelTag API from DPD Group, for returnparceltag.
  name: DPD Group Return Parcel Tag API
  slug: dpd-group-returnparceltag-api
artifact_total: 58
collections:
- collection_type: open
  name: DPD GeoAPI
  slug: open-dpd-cz-geoapi-v1
- collection_type: open
  name: DPD GeoAPI
  slug: open-dpd-cz-geoapi-v2
- collection_type: open
  name: META-API Shipment
  slug: open-dpd-group-meta-api-shipping
common:
- group: other
  href: https://artifacts.apis.io/dpd-group/capabilities/dpd-group-capability-edges.yml
  title: DPD Group Business Capability Map
  type: CapabilityMap
  url: capabilities/dpd-group-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dpd-group/agentic-access/dpd-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dpd-group-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dpd-group/rules/dpd-group-rules.yml
  title: ''
  type: Spectral
  url: rules/dpd-group-rules.yml
- group: design
  href: https://artifacts.apis.io/dpd-group/json-ld/dpd-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dpd-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/dpd-group/vocabulary/dpd-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dpd-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dpd-group/data-model/dpd-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dpd-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/dpd-group/errors/dpd-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dpd-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dpd-group/conformance/dpd-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dpd-group-conformance.yml
- group: other
  href: https://artifacts.apis.io/dpd-group/hosts/dpd-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dpd-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/dpd-group/vendors/dpd-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dpd-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dpd-group/security/dpd-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dpd-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dpd-group/authentication/dpd-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dpd-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dpd.com
- group: start
  title: ''
  type: Portal
  url: https://esolutions.dpd.com/entwickler.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://nst-preprod.dpsin.dpdgroup.com/api/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geopost.com/en/data-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geopost.com/en/legal-and-copyright-notice-disclaimer-dispute-settlement/
- group: commercial
  href: https://artifacts.apis.io/dpd-group/terms/dpd-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dpd-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dpd-group/privacy/dpd-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dpd-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dpd-group/data-license/dpd-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dpd-group-data-license.yml
created: '2026-10-13'
description: DPD Group (part of Geopost) is a European parcel delivery network. Its business units publish shipping APIs including the DPD Group META-API Shipment REST API, the DPD Czech Republic GeoAPI, and SOAP web services from DPD Germany, DPD Belgium/Luxembourg and DPD Poland for shipment creation, labels, tracking, pickups and parcel shop lookup.
json_schemas:
- name: Country
  property_count: 5
  slug: dpd-group-country
- name: CustomerAddress
  property_count: 4
  slug: dpd-group-customer-address
- name: Customer
  property_count: 3
  slug: dpd-group-customer
- name: DropoffCodes
  property_count: 2
  slug: dpd-group-dropoff-codes
- name: LabelBinary
  property_count: 0
  slug: dpd-group-label-binary
- name: LabelScript
  property_count: 0
  slug: dpd-group-label-script
- name: Me
  property_count: 2
  slug: dpd-group-me
- name: NewPickupOrder
  property_count: 0
  slug: dpd-group-new-pickup-order
- name: New Shipment
  property_count: 11
  slug: dpd-group-new-shipment
- name: Parcel
  property_count: 6
  slug: dpd-group-parcel
- name: _parcels_labels_post_request
  property_count: 0
  slug: dpd-group-parcels-labels-post-request
- name: PickupOrder
  property_count: 4
  slug: dpd-group-pickup-order
- name: _pickup_orders__pickupOrderId__delete_200_response
  property_count: 1
  slug: dpd-group-pickup-orders-pickup-order-id-delete-200-response
- name: PickupSchedule
  property_count: 15
  slug: dpd-group-pickup-schedule
- name: pickupscheduling.PickupSchedule
  property_count: 15
  slug: dpd-group-pickupscheduling-pickup-schedule
- name: ShipmentResponse
  property_count: 10
  slug: dpd-group-shipment-response
- name: Shipment
  property_count: 11
  slug: dpd-group-shipment
- name: shipment.ShipmentResponse
  property_count: 10
  slug: dpd-group-shipment-shipment-response
- name: shipment.Shipment
  property_count: 20
  slug: dpd-group-shipment-shipment
- name: ShippingServiceList
  property_count: 2
  slug: dpd-group-shipping-service-list
- name: SuccessfulTrackingResult
  property_count: 2
  slug: dpd-group-successful-tracking-result
- name: TrackingResultItem
  property_count: 0
  slug: dpd-group-tracking-result-item
- name: TrackingResult
  property_count: 2
  slug: dpd-group-tracking-result
jsonld:
- class_count: 120
  name: Dpd Group Context
  property_count: 248
  slug: dpd-group-context
layout: provider
modified: '2026-10-13'
name: DPD Group
nav: Providers
network: true
overview: 'DPD Group publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including DPD Geo Countries API, DPD Geo Customers API, DPD Geo Me API, and 24 more. Tagged areas include Logistics, Parcel, Shipping, Tracking, and Carrier.


  The DPD Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DPD Group''s developer surface includes authentication, developer portal, documentation, and 17 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: DPD Group API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: dpd-group-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.12
      facet: regulatory
      mean: 20.4
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 34.4
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.9
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dpd-group/dpd-group-2026-11-03T131015.png
security:
- kind: authentication
  name: DPD Group Authentication
  slug: dpd-group-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DPD Group Domain Security
  slug: dpd-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dpd-group
tags:
- Logistics
- Parcel
- Shipping
- Tracking
- Carrier
website: https://www.dpd.com
---
