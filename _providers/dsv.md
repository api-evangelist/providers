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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: DSV Agentic Access
  operation_count: 98
  slug: dsv-agentic-access
  summary_line: 98 operations · 53 acting
api_count: 29
apis:
- baseURL: https://api.dsv.com/connect-demo/booking/v1
  baseurl_source: contract
  description: The BookingWebService API from DSV — 1 operation(s) for bookingwebservice.
  name: DSV Booking Web Service API
  slug: dsv-bookingwebservice-api
- baseURL: https://api.dsv.com/om/neom/v2
  baseurl_source: contract
  description: The BPO Inbound API from DSV — 3 operation(s) for bpo inbound.
  name: DSV BPO Inbound API
  slug: dsv-bpo-inbound-api
- baseURL: https://api.dsv.com/csai-demo/v2
  baseurl_source: contract
  description: The Declarations API from DSV — 2 operation(s) for declarations.
  name: DSV Declarations API
  slug: dsv-declarations-api
- baseURL: https://api.dsv.com/cl-demo/delivery/v1
  baseurl_source: contract
  description: The Delivery API from DSV — 1 operation(s) for delivery.
  name: DSV Delivery API
  slug: dsv-delivery-api
- baseURL: https://api.dsv.com/my-demo/booking/v2
  baseurl_source: contract
  description: The Draft API from DSV — 4 operation(s) for draft.
  name: DSV Draft API
  slug: dsv-draft-api
- baseURL: https://api.dsv.com/om/events/v2
  baseurl_source: contract
  description: The Events API from DSV — 2 operation(s) for events.
  name: DSV Events API
  slug: dsv-events-api
- baseURL: https://api.dsv.com/cl-demo/inbound/v1
  baseurl_source: contract
  description: The Inbound API from DSV — 1 operation(s) for inbound.
  name: DSV Inbound API
  slug: dsv-inbound-api
- baseURL: https://api.dsv.com/cl-demo/inventory/v1
  baseurl_source: contract
  description: The Inventory API from DSV — 2 operation(s) for inventory.
  name: DSV Inventory API
  slug: dsv-inventory-api
- baseURL: https://api.dsv.com/my-demo/invoice/v1
  baseurl_source: contract
  description: The Invoices API from DSV — 5 operation(s) for invoices.
  name: DSV Invoices API
  slug: dsv-invoices-api
- baseURL: https://api.dsv.com/my-demo/printing/v1
  baseurl_source: contract
  description: Printing API
  name: DSV Label API
  slug: dsv-label-api
- baseURL: https://api.dsv.com/om/loadplans/v2
  baseurl_source: contract
  description: The LoadPlans API from DSV — 7 operation(s) for loadplans.
  name: DSV Load Plans API
  slug: dsv-loadplans-api
- baseURL: https://api.dsv.com/om/v2
  baseurl_source: contract
  description: The Orders API from DSV — 6 operation(s) for orders.
  name: DSV Orders API
  slug: dsv-orders-api
- baseURL: https://api.dsv.com/om/v2
  baseurl_source: contract
  description: The OrdersAsync API from DSV — 1 operation(s) for ordersasync.
  name: DSV Orders Async API
  slug: dsv-ordersasync-api
- baseURL: https://api.dsv.com/qs-demo/quote/v1
  baseurl_source: contract
  description: The Public API from DSV — 5 operation(s) for public.
  name: DSV Public API
  slug: dsv-public-api
- baseURL: https://api.dsv.com/xp/comparator/v2
  baseurl_source: contract
  description: The Quote API from DSV — 1 operation(s) for quote.
  name: DSV Quote API
  slug: dsv-quote-api
- baseURL: https://api.dsv.com/xp/tracking/v2
  baseurl_source: contract
  description: The Shipment API from DSV — 1 operation(s) for shipment.
  name: DSV Shipment API
  slug: dsv-shipment-api
- baseURL: https://api.dsv.com/my-demo/download/v1
  baseurl_source: contract
  description: The Shipment document API from DSV — 1 operation(s) for shipment document.
  name: DSV Shipment document API
  slug: dsv-shipment-document-api
- baseURL: https://api.dsv.com/my-demo/download/v1
  baseurl_source: contract
  description: The Shipment documents API from DSV — 3 operation(s) for shipment documents.
  name: DSV Shipment documents API
  slug: dsv-shipment-documents-api
- baseURL: https://api.dsv.com/my-demo/tracking/v2
  baseurl_source: contract
  description: The Shipment list API from DSV — 1 operation(s) for shipment list.
  name: DSV Shipment list API
  slug: dsv-shipment-list-api
- baseURL: https://api.dsv.com/om/shipments/v2
  baseurl_source: contract
  description: The Shipments API from DSV — 1 operation(s) for shipments.
  name: DSV Shipments API
  slug: dsv-shipments-api
- baseURL: https://api.dsv.com/my-demo/oauth/v1
  baseurl_source: declared
  description: The Token API from DSV — 1 operation(s) for token.
  name: DSV Token API
  slug: dsv-token-api
- baseURL: https://api.dsv.com/xp/tracking/v2
  baseurl_source: contract
  description: The Tracking API from DSV — 3 operation(s) for tracking.
  name: DSV Tracking API
  slug: dsv-tracking-api
- baseURL: https://api.dsv.com/connect-demo/tracking/v1
  baseurl_source: contract
  description: The TrackingWebServiceV3 API from DSV — 1 operation(s) for trackingwebservicev3.
  name: DSV Tracking Web Service V3 API
  slug: dsv-trackingwebservicev3-api
- baseURL: https://api.dsv.com/my-demo/upload/v1
  baseurl_source: contract
  description: The Upload attachment using Booking ID API from DSV — 1 operation(s) for upload attachment using booking id.
  name: DSV Upload attachment using Booking ID API
  slug: dsv-upload-attachment-using-booking-id-api
- baseURL: https://api.dsv.com/my-demo/upload/v1
  baseurl_source: contract
  description: The Upload attachment using Shipment Id API from DSV — 1 operation(s) for upload attachment using shipment id.
  name: DSV Upload attachment using Shipment Id API
  slug: dsv-upload-attachment-using-shipment-id-api
- baseURL: https://api.dsv.com/my-demo/webhook/v1
  baseurl_source: contract
  description: The Webhook API from DSV — 3 operation(s) for webhook.
  name: DSV Webhook API
  slug: dsv-webhook-api
- baseURL: https://api.dsv.com/om/edocs/v2
  baseurl_source: contract
  description: The EDocs API from DSV — 5 operation(s) for edocs.
  name: DSV E Docs API
  slug: dsv-edocs-api
- baseURL: https://api.dsv.com/my-demo/booking/v2
  baseurl_source: declared
  description: Booking Api Service
  name: DSV Booking API
  slug: dsv-booking-api
- baseURL: https://api.dsv.com/om/bookings/v2
  baseurl_source: declared
  description: The Bookings API from DSV — 8 operation(s) for bookings.
  name: DSV Bookings API
  slug: dsv-bookings-api
- baseURL: https://api.dsv.com/cl-demo/productdata/v1
  baseurl_source: declared
  description: The Product Data API from DSV — 1 operation(s) for product data.
  name: DSV Product Data API
  slug: dsv-product-data-api
- baseURL: https://api.dsv.com/my-demo/tracking/v2
  baseurl_source: declared
  description: The Shipment details API from DSV — 4 operation(s) for shipment details.
  name: DSV Shipment details API
  slug: dsv-shipment-details-api
- baseURL: https://api.dsv.com/my-demo/webhook/v1
  baseurl_source: declared
  description: The Status API from DSV — 2 operation(s) for status.
  name: DSV Status API
  slug: dsv-status-api
artifact_total: 119
collections:
- collection_type: open
  name: Access Token (DEMO)
  slug: open-dsv-access-token-demo-v1
- collection_type: open
  name: Connect Booking API (DEMO)
  slug: open-dsv-connect-api-booking-demo-v1
- collection_type: open
  name: Connect Tracking API (DEMO)
  slug: open-dsv-connect-api-tracking-demo-v1
- collection_type: open
  name: Customs (DEMO)
  slug: open-dsv-customs-ai-demo-v2
- collection_type: open
  name: Booking - SCM
  slug: open-dsv-edc-booking-api-v2
- collection_type: open
  name: eDOCS - SCM
  slug: open-dsv-edc-edocs-api-v2
- collection_type: open
  name: Events - SCM
  slug: open-dsv-edc-events-api-v2
- collection_type: open
  name: Loadplan - SCM
  slug: open-dsv-edc-loadplan-api-v2
- collection_type: open
  name: Neom - eDC
  slug: open-dsv-edc-neom-api-v2
- collection_type: open
  name: Orders - SCM
  slug: open-dsv-edc-public-api-v2
- collection_type: open
  name: Shipments - SCM
  slug: open-dsv-edc-shipments-api-v2
- collection_type: open
  name: QUOTE API DEMO
  slug: open-dsv-es-quote-demo-v1
- collection_type: open
  name: Webhook (DEMO) - Air, Sea, Road(EU), Rail
  slug: open-dsv-es-webhook-demo-v1
- collection_type: open
  name: Webhook API (INT)
  slug: open-dsv-es-webhook-int-v1
- collection_type: open
  name: BOOKING (DEMO) - Air, Sea, Road (EU), Rail
  slug: open-dsv-generic-booking-demo-v2
- collection_type: open
  name: DOWNLOAD (DEMO) - Air, Sea, Road (EU), Rail
  slug: open-dsv-generic-download-demo-v1
- collection_type: open
  name: Invoice (DEMO) - Air, Sea, Rail
  slug: open-dsv-generic-invoice-demo-v1
- collection_type: open
  name: Labels (DEMO) - Air, Sea, Road(EU), Rail
  slug: open-dsv-generic-labels-demo-v1
- collection_type: open
  name: TRACKING (DEMO)- Air, Sea, Road (EU), Rail
  slug: open-dsv-generic-tracking-demo-v2
- collection_type: open
  name: UPLOAD - Air, Sea, Road (EU), Rail (DEMO)
  slug: open-dsv-generic-upload-demo-v1
- collection_type: open
  name: Visibility (DEMO) - Air, Sea, Rail, XPress
  slug: open-dsv-generic-visibilitydemo-v1
- collection_type: open
  name: WMS Delivery Notification (DEMO)
  slug: open-dsv-warehousing-despatch-demo-v1
- collection_type: open
  name: WMS Inventory (DEMO)
  slug: open-dsv-warehousing-inventory-demo-v1
- collection_type: open
  name: WMS Inbound Notification (DEMO)
  slug: open-dsv-warehousing-preadvice-demo-v1
- collection_type: open
  name: WMS Product Data (DEMO)
  slug: open-dsv-warehousing-productdata-demo-v1
- collection_type: open
  name: WMS Order Status (DEMO)
  slug: open-dsv-warehousing-status-demo-v1
- collection_type: open
  name: Booking - XPress
  slug: open-dsv-xpress-booking-v2
- collection_type: open
  name: Quote - XPress
  slug: open-dsv-xpress-comparator-v2
- collection_type: open
  name: Tracking - XPress
  slug: open-dsv-xpress-tracking-v2
common:
- group: agent
  href: https://artifacts.apis.io/dsv/agentic-access/dsv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dsv-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dsv/rules/dsv-rules.yml
  title: ''
  type: Spectral
  url: rules/dsv-rules.yml
- group: design
  href: https://artifacts.apis.io/dsv/json-ld/dsv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dsv-context.jsonld
- group: design
  href: https://artifacts.apis.io/dsv/vocabulary/dsv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dsv-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dsv/data-model/dsv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dsv-data-model.yml
- group: design
  href: https://artifacts.apis.io/dsv/errors/dsv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dsv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dsv/conformance/dsv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dsv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dsv/well-known/dsv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dsv-well-known.yml
- group: other
  href: https://artifacts.apis.io/dsv/hosts/dsv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dsv-hosts.yml
- group: build
  href: https://artifacts.apis.io/dsv/integrations/dsv-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dsv-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dsv/vendors/dsv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dsv-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dsv.com/en/about-dsv/press
- group: other
  title: ''
  type: Leadership
  url: https://www.dsv.com/en/about-dsv/management
- group: start
  href: https://artifacts.apis.io/dsv/getting-started-with-edi
  title: ''
  type: GettingStarted
  url: /getting-started-with-edi
- group: auth
  href: https://artifacts.apis.io/dsv/authentication/dsv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dsv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dsv/security/dsv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dsv-domain-security.yml
- group: other
  href: https://artifacts.apis.io/dsv/capabilities/dsv-capability-edges.yml
  title: DSV Business Capability Map
  type: CapabilityMap
  url: capabilities/dsv-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.dsv.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.dsv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dsv.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dsv.com/apicatalogue
- group: start
  title: ''
  type: Signup
  url: https://developer.dsv.com/signup
- group: other
  title: ''
  type: SignIn
  url: https://developer.dsv.com/signin
- group: auth
  title: ''
  type: Authentication
  url: https://developer.dsv.com/oauth-guide
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.dsv.com/release-notes
- group: design
  title: ''
  type: Webhooks
  url: https://developer.dsv.com/webhook-guide
- group: other
  title: ''
  type: EDI
  url: https://developer.dsv.com/getting-started-with-edi
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dsv.com/editransport
- group: auth
  title: ''
  type: Security
  url: https://developer.dsv.com/edi-certificates
- group: company
  title: ''
  type: Partners
  url: https://developer.dsv.com/partner-integrations-and-plugins1
- group: build
  title: ''
  type: Plugins
  url: https://developer.dsv.com/ecommerce-shopify
- group: operate
  title: ''
  type: FAQ
  url: https://developer.dsv.com/api_faq
- group: operate
  title: ''
  type: Support
  url: https://developer.dsv.com/support-contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.dsv.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dsv.com/en/about-dsv/corporate-responsibility/policies/data-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dsv
- group: commercial
  href: https://artifacts.apis.io/dsv/terms/dsv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dsv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dsv/privacy/dsv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dsv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dsv/eligibility/dsv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dsv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dsv/ai-preferences/dsv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dsv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dsv/data-license/dsv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dsv-data-license.yml
created: '2026-07-30'
description: 'DSV A/S is a Danish transport and logistics group x-coverage: state: gated reason: auth-required detail: All demo APIs are gated behind myDSV customer credentials and an apply-to-go-live step. evidence: - url: https://developer.dsv.com/ status: 200 checked: 2026-12-08 headquartered in Hedehusene, Denmark, and one of the world''s largest freight forwarders — roughly 150,000 employees across more than 90 countries after its 2025 acquisition of Schenker from Deutsche Bahn. It sells air, sea, road, rail and parcel forwarding plus contract logistics and customs brokerage, sitting in the intermediation layer between shippers and the carriers, terminals and customs authorities it books capacity with. Its API posture is a real, publicly browsable Azure API Management developer portal at developer.dsv.com carrying 29 downloadable OpenAPI 3.0.1 contracts for booking, tracking, quoting, labels, documents, invoicing, customs, warehousing and webhooks — but every published product is a
  DEMO/test environment, production access is gated behind myDSV customer credentials and an ''apply to go live'' step, and for a large part of DSV''s customer base the real integration path is still EDIFACT D10B, ANSI X12 and DSV XML message packages moved over AS2, SFTP or HTTPS. The REST surface is entirely DSV-proprietary: no DCSA, IATA ONE Record, Cargo-XML or GS1 EPCIS conformance is claimed anywhere.'
json_schemas:
- name: BulkBookingRequest
  property_count: 2
  slug: dsv-bulk-booking-request
- name: BulkBookingResponse
  property_count: 4
  slug: dsv-bulk-booking-response
- name: CustomsDeclarationEnvelope
  property_count: 2
  slug: dsv-customs-declaration-envelope
- name: CustomsDeclarationRequest
  property_count: 2
  slug: dsv-customs-declaration-request
- name: DeliveryNotificationDto
  property_count: 1
  slug: dsv-delivery-notification-dto
- name: DeviceReadingFilterDto
  property_count: 4
  slug: dsv-device-reading-filter-dto
- name: DeviceReadingResultModelDto
  property_count: 6
  slug: dsv-device-reading-result-model-dto
- name: DocumentDto
  property_count: 9
  slug: dsv-document-dto
- name: eDC.Web.Api.v2.Controllers.ChangeStateRequest
  property_count: 4
  slug: dsv-e-dc-web-api-v2-controllers-change-state-request
- name: eDC.Web.Api.v2.Controllers.LoadPlanChangeStateRequest
  property_count: 4
  slug: dsv-e-dc-web-api-v2-controllers-load-plan-change-state-request
- name: eDC.Web.Api.v2.Controllers.ReduceStateRequest
  property_count: 2
  slug: dsv-e-dc-web-api-v2-controllers-reduce-state-request
- name: eDC.Web.Api.v2.Models.Entities.Booking
  property_count: 91
  slug: dsv-e-dc-web-api-v2-models-entities-booking
- name: eDC.Web.Api.v2.Models.Entities.LoadPlan
  property_count: 51
  slug: dsv-e-dc-web-api-v2-models-entities-load-plan
- name: eDC.Web.Api.v2.Models.Entities.Shipment
  property_count: 224
  slug: dsv-e-dc-web-api-v2-models-entities-shipment
- name: eDC.Web.Api.v2.Models.Entities.StorageDoc
  property_count: 18
  slug: dsv-e-dc-web-api-v2-models-entities-storage-doc
- name: eDC.Web.Api.v2.Models.EventRequest
  property_count: 24
  slug: dsv-e-dc-web-api-v2-models-event-request
- name: eDC.Web.Api.v2.Models.OrderDto
  property_count: 5
  slug: dsv-e-dc-web-api-v2-models-order-dto
- name: eDC.Web.Api.v2.Models.SearchRequest
  property_count: 2
  slug: dsv-e-dc-web-api-v2-models-search-request
- name: eDC.Web.Api.v2.Models.Search.SearchRequest
  property_count: 6
  slug: dsv-e-dc-web-api-v2-models-search-search-request
- name: InboundNotificationDto
  property_count: 1
  slug: dsv-inbound-notification-dto
- name: InventoryByProductDto
  property_count: 2
  slug: dsv-inventory-by-product-dto
- name: InvoiceDto
  property_count: 17
  slug: dsv-invoice-dto
- name: InvoiceFilterDto
  property_count: 8
  slug: dsv-invoice-filter-dto
- name: LabelsBookingIdGet200ApplicationPdf-jsonResponse
  property_count: 0
  slug: dsv-labels-booking-id-get200-application-pdf-json-response
- name: ListParamsDTO
  property_count: 9
  slug: dsv-list-params-dto
- name: NotificationStatusRequestDto
  property_count: 3
  slug: dsv-notification-status-request-dto
- name: NotificationStatusResponseDto
  property_count: 5
  slug: dsv-notification-status-response-dto
- name: Order
  property_count: 20
  slug: dsv-order
- name: OrderUpdates
  property_count: 2
  slug: dsv-order-updates
- name: PagedInvoicesDto
  property_count: 3
  slug: dsv-paged-invoices-dto
- name: PlaceBookingResponse
  property_count: 1
  slug: dsv-place-booking-response
- name: ProductDataDto
  property_count: 1
  slug: dsv-product-data-dto
- name: QuoteRequestFilter
  property_count: 9
  slug: dsv-quote-request-filter
- name: QuoteRequestResult
  property_count: 5
  slug: dsv-quote-request-result
- name: QuoteRequest
  property_count: 20
  slug: dsv-quote-request
- name: QuoteResponse
  property_count: 33
  slug: dsv-quote-response
- name: ServiceComparatorRequest
  property_count: 15
  slug: dsv-service-comparator-request
- name: ServiceComparatorResponse
  property_count: 3
  slug: dsv-service-comparator-response
- name: ShipmentDetailsAPI
  property_count: 26
  slug: dsv-shipment-details-api
- name: ShipmentLabelResponse
  property_count: 11
  slug: dsv-shipment-label-response
- name: ShipmentResponse
  property_count: 3
  slug: dsv-shipment-response
- name: ShipmentSummaryAPI
  property_count: 27
  slug: dsv-shipment-summary-api
- name: SoapEnvelopeRequest
  property_count: 2
  slug: dsv-soap-envelope-request
- name: SoapEnvelopeResponse
  property_count: 1
  slug: dsv-soap-envelope-response
- name: SoapRequest
  property_count: 1
  slug: dsv-soap-request
- name: SoapResponse
  property_count: 1
  slug: dsv-soap-response
- name: SubscriberDetailsDto
  property_count: 8
  slug: dsv-subscriber-details-dto
- name: SubscriberDto
  property_count: 5
  slug: dsv-subscriber-dto
- name: TokenResponse
  property_count: 6
  slug: dsv-token-response
- name: TrackingResponse
  property_count: 10
  slug: dsv-tracking-response
- name: UnsubscriberDto
  property_count: 2
  slug: dsv-unsubscriber-dto
- name: UploadDocumentResponse
  property_count: 3
  slug: dsv-upload-document-response
- name: UploadDocument
  property_count: 5
  slug: dsv-upload-document
jsonld:
- class_count: 120
  name: Dsv Context
  property_count: 798
  slug: dsv-context
layout: provider
modified: '2026-07-30'
name: DSV
nav: Providers
network: true
overview: 'DSV publishes 29 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Booking Web Service API, BPO Inbound API, Declarations API, and 29 more. Tagged areas include Logistics, Supply Chain, Denmark, Freight Forwarding, and Air Cargo.


  The DSV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DSV''s developer surface includes getting-started guide, authentication, developer portal, documentation, API reference, signup flow, changelog, and 34 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: DSV API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 8
  slug: dsv-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 58.1
    discoverability: 71.4
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/dsv/dsv-2026-08-07T164531.png
security:
- kind: authentication
  name: DSV Authentication
  slug: dsv-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DSV Domain Security
  slug: dsv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dsv
tags:
- Logistics
- Supply Chain
- Denmark
- Freight Forwarding
- Air Cargo
- Ocean Freight
- Road Freight
- Rail Freight
- Parcel
- Contract Logistics
- Warehousing
- Customs
- Trade Compliance
- Track and Trace
- EDI
- Freight
website: https://www.dsv.com/
---
