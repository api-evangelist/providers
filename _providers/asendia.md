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
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 4
  name: Asendia Agentic Access
  operation_count: 50
  slug: asendia-agentic-access
  summary_line: 50 operations · 33 acting · 4 human-in-the-loop
api_count: 16
apis:
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The CloseShipment API from Asendia — 2 operation(s) for closeshipment.
  name: Asendia Close Shipment API
  phrasing_intents:
  - id: postApiA1CloseShipmentCloseShipment
    intent: Close a shipment for a carrier
    question: How do I close a shipment with a carrier using the A1 API?
  - id: postApiA1CloseShipmentCloseDAShipment
    intent: Close a DHL Express shipment
    question: How do I close a DHL Express shipment?
  phrasing_ops: 2
  slug: asendia-closeshipment-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The Consolidation API from Asendia — 1 operation(s) for consolidation.
  name: Asendia Consolidation API
  phrasing_intents:
  - id: postApiA1V10ConsolidationOrders
    intent: Create a consolidation order
    question: How do I create a consolidation order for several packages?
  phrasing_ops: 1
  slug: asendia-consolidation-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The DPDTracking API from Asendia — 1 operation(s) for dpdtracking.
  name: Asendia DPD Tracking API
  phrasing_intents:
  - id: postApiA1V10DPDTrackingTTEvents
    intent: Send DPD tracking events
    question: How do I post DPD tracking events to the A1 API?
  phrasing_ops: 1
  slug: asendia-dpdtracking-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The DWS API from Asendia — 8 operation(s) for dws.
  name: Asendia DWS API
  phrasing_intents:
  - id: postApiA1OperationDWSPreProcessParcel2
    intent: Pre-process parcels for DWS (v2)
    question: How do I pre-process several parcels for DWS with the v2 endpoint?
  - id: postApiA1OperationDWSPreProcessParcel
    intent: Pre-process parcels for DWS (legacy)
    question: How do I pre-process parcels for DWS with the older endpoint?
  - id: postApiA1OperationDWSGenericPreProcessParcel
    intent: Pre-process a parcel on a DWS machine
    question: How do I pre-process a parcel on a specific DWS machine?
  - id: putApiA1OperationDWSPreProcessParcelSimulator
    intent: Simulate DWS pre-processing
    question: Can I simulate DWS pre-processing for testing?
  - id: getApiA1OperationDWSPackageLabel
    intent: Get a DWS package label
    question: How do I get the label for a DWS parcel?
  - id: getApiA1OperationDWSPackageLabelManagerOverride
    intent: Get a DWS label with manager override
    question: Can a manager override a DWS label?
  - id: postApiA1OperationDWSVolumizerPreProcessParcel
    intent: Pre-process parcels on a volumizer machine
    question: How do I pre-process parcels on a volumizer machine?
  - id: getApiA1OperationDWSVitronicDashboardItems
    intent: List items on the Vitronic dashboard
    question: What does the Vitronic dashboard show?
  phrasing_ops: 8
  slug: asendia-dws-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The ExternalInvoiceImport API from Asendia — 1 operation(s) for externalinvoiceimport.
  name: Asendia External Invoice Import API
  phrasing_intents:
  - id: postApiA1V10ExternalInvoiceImportInvoice
    intent: Import an external invoice
    question: How do I import an invoice from a customer's billing system?
  phrasing_ops: 1
  slug: asendia-externalinvoiceimport-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The Fulfillment API from Asendia — 4 operation(s) for fulfillment.
  name: Asendia Fulfillment API
  phrasing_intents:
  - id: getApiA1FulfillmentSalesOrder
    intent: Get a fulfillment sales order
    question: How do I look up a fulfillment sales order by its order number?
  - id: postApiA1FulfillmentSalesOrder
    intent: Create a fulfillment sales order
    question: How do I ship a batch of packaged goods into the Asendia fulfillment network?
  - id: putApiA1FulfillmentVoidSalesOrder
    intent: Void a fulfillment sales order
    question: How do I void a fulfillment sales order that was placed by mistake?
  - id: getApiA1FulfillmentInventoryAdjustments
    intent: Get inventory adjustments
    question: What inventory adjustments were made to my fulfillment account last month?
  - id: getApiA1FulfillmentPurchaseOrder
    intent: Get a fulfillment purchase order
    question: How do I look up a purchase order on my fulfillment account?
  - id: postApiA1FulfillmentPurchaseOrder
    intent: Create a fulfillment purchase order
    question: How do I create a purchase order for items I'm receiving into fulfillment?
  phrasing_ops: 6
  slug: asendia-fulfillment-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The IDMailInterface API from Asendia — 3 operation(s) for idmailinterface.
  name: Asendia ID Mail Interface API
  phrasing_intents:
  - id: postApiA1ExternalIDMailInterfaceInsertProcessingEntry
    intent: Insert an entry into the ID Mail processing interface
    question: How do I add a record to the ID Mail processing interface?
  - id: putApiA1ExternalIDMailInterfaceCloseBag
    intent: Close an ID Mail bag
    question: How do I close an ID Mail bag and record the dispatcher?
  - id: putApiA1ExternalIDMailInterfaceFinishRun
    intent: Finish an ID Mail processing run
    question: How do I mark an ID Mail processing run as finished?
  phrasing_ops: 3
  slug: asendia-idmailinterface-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The NPI API from Asendia — 2 operation(s) for npi.
  name: Asendia NPI API
  phrasing_intents:
  - id: getApiA1OperationNPIBin
    intent: Get the bin for a tracking number
    question: Which bin is a given tracking number assigned to?
  - id: putApiA1OperationNPIBin
    intent: Assign a bin to a tracking number
    question: How do I assign a bin to a tracking number?
  - id: putApiA1OperationNPIBinClose
    intent: Close an NPI bin
    question: How do I close an NPI bin?
  phrasing_ops: 3
  slug: asendia-npi-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The Parcel API from Asendia — 4 operation(s) for parcel.
  name: Asendia Parcel API
  phrasing_intents:
  - id: postApiA1V10ParcelCreateParcel
    intent: Create a parcel with the A1 endpoint
    question: How do I create a parcel using the A1 parcel create endpoint?
  - id: postApiA1V10ParcelCustomerCreateParcel
    intent: Create a parcel for a customer
    question: Can a customer create their own parcel through the API?
  - id: postApiA1V10ParcelUKCreateParcel
    intent: Create a UK parcel
    question: How do I create a UK parcel with A1?
  - id: putApiA1V10ParcelUKCreateParcel
    intent: Replace a UK parcel with the A1 endpoint
    question: How do I replace a UK parcel using the A1 endpoint?
  - id: putApiA1V10ParcelDeleteParcel
    intent: Replace a parcel with the A1 endpoint
    question: How do I delete a parcel using the A1 endpoint?
  phrasing_ops: 5
  slug: asendia-parcel-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The PudoLocator API from Asendia — 1 operation(s) for pudolocator.
  name: Asendia Pudo Locator API
  phrasing_intents:
  - id: getApiA1V26PudoLocatorPudoLocation
    intent: Find the nearest PUDO location
    question: Which PUDO pickup locations are near a recipient's address?
  phrasing_ops: 1
  slug: asendia-pudolocator-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The PutToLight API from Asendia — 2 operation(s) for puttolight.
  name: Asendia Put To Light API
  phrasing_intents:
  - id: postApiA1OperationPutToLightBarcode
    intent: Send Put To Light barcodes to A1
    question: How do I send scanned barcodes to the A1 Put To Light operation?
  - id: postApiA1OperationPutToLightBarcode2
    intent: Send Put To Light barcodes to A1 (Barcode2)
    question: Is there a second A1 barcode endpoint that takes a subscription ID?
  phrasing_ops: 2
  slug: asendia-puttolight-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The ReceptacleSorting API from Asendia — 2 operation(s) for receptaclesorting.
  name: Asendia Receptacle Sorting API
  phrasing_intents:
  - id: postApiA1V10ReceptacleSortingCreateReceptacle
    intent: Create a receptacle for sorting
    question: How do I register a new sorting receptacle with its weight and sender?
  - id: getApiA1V10ReceptacleSortingGetReceptacle
    intent: Get a sorting receptacle
    question: What is the weight and sender of a sorting receptacle?
  phrasing_ops: 2
  slug: asendia-receptaclesorting-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The ServiceNow API from Asendia — 2 operation(s) for servicenow.
  name: Asendia Service Now API
  phrasing_intents:
  - id: getApiA1V10ServiceNowAccount
    intent: Look up a ServiceNow account
    question: How do I get the ServiceNow account record for an account number?
  - id: getApiA1V10ServiceNowContact
    intent: Get a contact in ServiceNow
    question: How do I look up a contact record in ServiceNow by account number?
  phrasing_ops: 2
  slug: asendia-servicenow-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The ShippingPlatform API from Asendia — 6 operation(s) for shippingplatform.
  name: Asendia Shipping Platform API
  phrasing_intents:
  - id: postApiA1V10ShippingPlatformPackage
    intent: Create a shipping package
    question: How do I create a new package to ship?
  - id: getApiA1V10ShippingPlatformPackage
    intent: Get a package label
    question: Can I get a shipping label for a package by its ID?
  - id: deleteApiA1V10ShippingPlatformPackage
    intent: Void a package
    question: Can I cancel a package I already sent?
  - id: postApiA1V10ShippingPlatformCloseDispatch
    intent: Close a dispatch
    question: How do I close a dispatch so it stops being processed?
  - id: getApiA1V10ShippingPlatformShippingRate
    intent: Get a shipping rate for a package
    question: What will it cost to ship a package to a given postal code?
  - id: postApiA1V10ShippingPlatformPreAlertDispatch
    intent: Pre-alert a dispatch
    question: How do I tell the carrier a dispatch is coming before it ships?
  - id: postApiA1V10ShippingPlatformPreAlertDispatchWithReceptacle
    intent: Pre-alert dispatch for a master airway bill
    question: How do I pre-alert dispatch a master airway bill after closing receptacle tracking numbers?
  - id: postApiA1V10ShippingPlatformCloseDirectShipmentDispatch
    intent: Close a direct shipment dispatch
    question: How do I close a direct air shipment dispatch?
  phrasing_ops: 8
  slug: asendia-shippingplatform-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The ShippingPlatformBulk API from Asendia — 1 operation(s) for shippingplatformbulk.
  name: Asendia Shipping Platform Bulk API
  phrasing_intents:
  - id: postApiA1V10ShippingPlatformBulkPackage
    intent: Create a shipping package and label
    question: How do I create a package with a shipping label for an Asendia order?
  phrasing_ops: 1
  slug: asendia-shippingplatformbulk-api
- baseURL: https://a1api.asendiausa.com
  baseurl_source: declared
  description: The Tracking API from Asendia — 4 operation(s) for tracking.
  name: Asendia Tracking API
  phrasing_intents:
  - id: getApiA1V10TrackingDetail
    intent: Get tracking details for a package
    question: How do I see the full tracking history for a package?
  - id: getApiA1V10TrackingMilestone
    intent: Get tracking milestones for a package
    question: What milestones has a package passed through?
  - id: getApiA1V20TrackingDetail
    intent: Get tracking details for a package
    question: What is the status of my tracking number?
  - id: getApiA1V20TrackingMilestone
    intent: Get v2.0 milestones for tracking numbers
    question: Where has my parcel been so far, according to the v2.0 milestone tracking?
  phrasing_ops: 4
  slug: asendia-tracking-api
artifact_total: 70
common:
- group: other
  href: https://artifacts.apis.io/asendia/capabilities/asendia-capability-edges.yml
  title: Asendia Business Capability Map
  type: CapabilityMap
  url: capabilities/asendia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asendia/agentic-access/asendia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asendia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/asendia/rules/asendia-rules.yml
  title: ''
  type: Spectral
  url: rules/asendia-rules.yml
- group: design
  href: https://artifacts.apis.io/asendia/json-ld/asendia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asendia-context.jsonld
- group: design
  href: https://artifacts.apis.io/asendia/vocabulary/asendia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asendia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/asendia/data-model/asendia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asendia-data-model.yml
- group: design
  href: https://artifacts.apis.io/asendia/conformance/asendia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asendia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asendia/llms/asendia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asendia-llms.txt
- group: other
  href: https://artifacts.apis.io/asendia/hosts/asendia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asendia-hosts.yml
- group: other
  href: https://artifacts.apis.io/asendia/vendors/asendia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asendia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asendia/security/asendia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asendia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asendia.com
- group: docs
  title: ''
  type: Documentation
  url: https://a1api.asendiausa.com/swagger/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asendia.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asendia.com/legal-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.asendia.com/media
- group: company
  title: ''
  type: Website
  url: https://www.asendiausa.com/
- group: other
  href: https://artifacts.apis.io/asendia/privacy/asendia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asendia-privacy-policy.yml
created: '2026-10-13'
description: Asendia is a global cross-border e-commerce shipping and international mail carrier, a joint venture between La Poste and Swiss Post. Its US arm, Asendia USA, publishes the A1 Web Services as public OpenAPI 3.0 documents (parcel, shipping platform, tracking, PUDO locator, fulfillment and more) at a1api.asendiausa.com; the Asendia Sync shipping platform (asendia-sync.com) exposes an API whose Swagger documentation requires authentication.
image: https://www.asendia.com/hubfs/Website%20Optimization%20Project/Consumer%20images/Asendia%20e-paq%20services%20view.jpg
json_schemas:
- name: BarcodeScan
  property_count: 4
  slug: asendia-barcode-scan
- name: BooleanApiResponse
  property_count: 2
  slug: asendia-boolean-api-response
- name: CloseBagRequest
  property_count: 4
  slug: asendia-close-bag-request
- name: closeShipmentRequest
  property_count: 1
  slug: asendia-close-shipment-request
- name: ConsolidationOrdersRequest
  property_count: 4
  slug: asendia-consolidation-orders-request
- name: ConsolidationOrdersResponseApiResponse
  property_count: 2
  slug: asendia-consolidation-orders-response-api-response
- name: CreateReceptacleResponse
  property_count: 2
  slug: asendia-create-receptacle-response
- name: CustomerAccountListApiResponse
  property_count: 2
  slug: asendia-customer-account-list-api-response
- name: CustomerContactListApiResponse
  property_count: 2
  slug: asendia-customer-contact-list-api-response
- name: deleteParcelRequest
  property_count: 3
  slug: asendia-delete-parcel-request
- name: ExternalInvoice
  property_count: 7
  slug: asendia-external-invoice
- name: FinishRunRequest
  property_count: 3
  slug: asendia-finish-run-request
- name: GenericPreProcessParcelRequest
  property_count: 9
  slug: asendia-generic-pre-process-parcel-request
- name: GenericPreProcessParcelResponseApiResponse
  property_count: 2
  slug: asendia-generic-pre-process-parcel-response-api-response
- name: getBinNumberResponseApiResponse
  property_count: 2
  slug: asendia-get-bin-number-response-api-response
- name: GetReceptacleResponse
  property_count: 2
  slug: asendia-get-receptacle-response
- name: getTrackingDetailResponse
  property_count: 2
  slug: asendia-get-tracking-detail-response
- name: getTrackingMilestoneResponse
  property_count: 2
  slug: asendia-get-tracking-milestone-response
- name: InsertProcessingEntryRequest
  property_count: 17
  slug: asendia-insert-processing-entry-request
- name: Int32ApiResponse
  property_count: 2
  slug: asendia-int32-api-response
- name: InventoryAdjustmentResponseListApiResponse
  property_count: 2
  slug: asendia-inventory-adjustment-response-list-api-response
- name: ItemReceiptApiResponse
  property_count: 2
  slug: asendia-item-receipt-api-response
- name: postCloseDAShipmentResponse
  property_count: 2
  slug: asendia-post-close-dashipment-response
- name: postCloseDirectShipmentDispatchRequest
  property_count: 10
  slug: asendia-post-close-direct-shipment-dispatch-request
- name: postCloseDispatchRequest
  property_count: 3
  slug: asendia-post-close-dispatch-request
- name: postCloseShipmentResponse
  property_count: 2
  slug: asendia-post-close-shipment-response
- name: postPackageBulkRequest
  property_count: 67
  slug: asendia-post-package-bulk-request
- name: postPackageRequest
  property_count: 66
  slug: asendia-post-package-request
- name: postPackageResponse
  property_count: 3
  slug: asendia-post-package-response
- name: postParcelResponse
  property_count: 9
  slug: asendia-post-parcel-response
- name: postPreAlertRequest
  property_count: 6
  slug: asendia-post-pre-alert-request
- name: postPreAlertRequestWithReceptacle
  property_count: 6
  slug: asendia-post-pre-alert-request-with-receptacle
- name: PostReceptacleApiModel
  property_count: 8
  slug: asendia-post-receptacle-api-model
- name: PreProcessParcelRequest
  property_count: 8
  slug: asendia-pre-process-parcel-request
- name: PudoLocatorResponseApiResponse
  property_count: 2
  slug: asendia-pudo-locator-response-api-response
- name: PurchaseOrder
  property_count: 5
  slug: asendia-purchase-order
- name: putBinCloseRequest
  property_count: 2
  slug: asendia-put-bin-close-request
- name: putPackageToBinRequest
  property_count: 5
  slug: asendia-put-package-to-bin-request
- name: ResponseSalesOrderApiResponse
  property_count: 2
  slug: asendia-response-sales-order-api-response
- name: responseStatus
  property_count: 2
  slug: asendia-response-status
- name: SalesOrder
  property_count: 14
  slug: asendia-sales-order
- name: StringApiResponse
  property_count: 2
  slug: asendia-string-api-response
- name: trackingDetailListApiResponse
  property_count: 2
  slug: asendia-tracking-detail-list-api-response
- name: trackingMilestoneListApiResponse
  property_count: 2
  slug: asendia-tracking-milestone-list-api-response
- name: TTEventsRequest
  property_count: 28
  slug: asendia-ttevents-request
- name: TTEventsResponseApiResponse
  property_count: 2
  slug: asendia-ttevents-response-api-response
- name: VitronicDataItemListApiResponse
  property_count: 2
  slug: asendia-vitronic-data-item-list-api-response
- name: VoidSalesOrder
  property_count: 3
  slug: asendia-void-sales-order
- name: VolumizerPreProcessParcelRequest
  property_count: 13
  slug: asendia-volumizer-pre-process-parcel-request
- name: VolumizerPreProcessParcelResponseApiResponse
  property_count: 2
  slug: asendia-volumizer-pre-process-parcel-response-api-response
jsonld:
- class_count: 120
  name: Asendia Context
  property_count: 457
  slug: asendia-context
layout: provider
modified: '2026-10-13'
name: Asendia
nav: Providers
network: true
overview: 'Asendia publishes 16 API contracts indexed on the [APIs.io](https://apis.io/) network, including Close Shipment API, Consolidation API, DPD Tracking API, and 13 more. Tagged areas include Company, Shipping, Logistics, Parcel, and Cross-border eCommerce.


  The Asendia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Asendia''s developer surface includes documentation and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Asendia API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: asendia-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 19.7
    contract_quality: 55.1
    developer_ergonomics: 9.3
    discoverability: 80.4
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 6.3
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/asendia/asendia-2026-11-03T121150.png
security:
- kind: domain-security
  name: Asendia Domain Security
  slug: asendia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asendia
tags:
- Company
- Shipping
- Logistics
- Parcel
- Cross-border eCommerce
- Tracking
- Postal
website: https://www.asendia.com
---
