---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - x-api-posture
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: FedEx Agentic Access
  operation_count: 65
  slug: fedex-agentic-access
  summary_line: 65 operations · 49 acting · 1 human-in-the-loop
api_count: 29
apis:
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: Leverage the FedEx OAuth 2.0 token authentication method to authorize the application and authenticate API requests.
  name: FedEx API Authorization
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for Track
    question: How do I get a bearer token to call the Track API?
  phrasing_ops: 1
  slug: fedex-api-authorization
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: 'Request pre-ship rating information to determine costs. Note: FedEx Integrator Providers who would like to offer rating capabilities are required to select the Comprehensive Rates and Transit Times AP'
  name: FedEx Rates and Transit Times API
  phrasing_intents:
  - id: FreightRateQuote
    intent: Get freight LTL rate quotes
    question: How much will it cost to ship a freight shipment by LTL?
  - id: RateAndTransitTimes
    intent: Get ground and express rates with transit times
    question: What are the FedEx Ground and Express rates and transit times for my package?
  phrasing_ops: 2
  slug: fedex-rates-and-transit-times-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: Process and submit shipping requests to produce a shipping label.
  name: FedEx Ship API
  phrasing_intents:
  - id: groundPerformEndOfDayClose
    intent: Close the FedEx Ground end-of-day shipments
    question: How do I close the FedEx Ground shipments for the day and generate the reports?
  - id: performEndOfDayClose
    intent: Reprint the closed ground shipments reports
    question: Can I reprint the reports for ground shipments I already closed?
  - id: ModifyConsolidation
    intent: Modify the preliminary details of a consolidation request
    question: Can I change the shipper or recipient on a consolidation before confirming it?
  - id: CreateConsolidation
    intent: Start a consolidation request with preliminary details
    question: How do I create a consolidation request for several shipments?
  - id: CreateConsolidationShipment
    intent: Add a shipment to a consolidation
    question: Can I add a shipment to a consolidation I already started?
  - id: ConsolidationShipmentResults
    intent: Check whether consolidation shipments were processed
    question: Has the async processing of my consolidation shipments finished yet?
  - id: ConfirmConsolidations
    intent: Confirm a consolidation request
    question: How do I confirm a consolidation request so FedEx can proceed?
  - id: ConfirmConsolidationResults
    intent: Check the result of a consolidation confirmation
    question: Did my consolidation confirmation go through?
  phrasing_ops: 28
  slug: fedex-ship-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: Manage everything related to courier shipment pickups.
  name: FedEx Pickup Request API
  phrasing_intents:
  - id: CheckFreightPickupAvailability
    intent: Check freight pickup availability
    question: Is a freight pickup available for my shipment?
  - id: CreateFreightPickup
    intent: Request a freight pickup
    question: How do I schedule a freight pickup for a shipment?
  - id: CancelFreightPickup
    intent: Cancel a freight pickup
    question: Can I cancel a freight pickup that is already scheduled?
  - id: CreatePickup
    intent: Request a standard pickup
    question: How do I request a pickup for a package?
  - id: CheckPickupAvailability
    intent: Check standard pickup availability
    question: Is a standard pickup available for my package?
  - id: CancelPickup
    intent: Cancel a scheduled FedEx pickup
    question: Can I cancel a scheduled FedEx pickup after the courier is dispatched?
  phrasing_ops: 6
  slug: fedex-pickup-request-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: Use FedEx ® Tracking options to obtain timely and accurate tracking information.
  name: FedEx Basic Integrated Visibility
  phrasing_intents:
  - id: postTrackV1Trackingnumbers
    intent: Track packages by tracking number
    question: How do I get the latest scan events for a package by its tracking number?
  - id: postTrackV1Referencenumbers
    intent: Track shipments by reference number
    question: Can I look up a shipment using a purchase order or bill of lading reference?
  - id: postTrackV1Tcn
    intent: Track a shipment by Transportation Control Number
    question: Can U.S. government users track a shipment by TCN?
  - id: postTrackV1Associatedshipments
    intent: Track all pieces of a multi-piece shipment
    question: How do I see every piece of a multi-piece shipment?
  - id: postTrackV1Trackingdocuments
    intent: Request shipment documents
    question: Can I download the signature proof of delivery for a shipment?
  - id: postTrackV1Notifications
    intent: Request shipment event notifications
    question: How do I get email notifications when a shipment is in transit or delivered?
  phrasing_ops: 6
  slug: fedex-basic-integrated-visibility
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: Submit per-product regulatory compliance data ahead of shipping.
  name: FedEx Regulatory API
  phrasing_intents:
  - id: RegulatoryProfile
    intent: Submit regulatory compliance information
    question: How do I submit CPSC or EU de minimis regulatory information?
  phrasing_ops: 1
  slug: fedex-regulatory-api
- description: FedEx Advanced Integrated Visibility delivers near real-time tracking push notifications directly to your servers via webhook technology, for shipments on registered account numbers or registered trac
  name: FedEx Shipment Visibility Webhook
  slug: fedex-shipment-visibility-webhook
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Address API from FedEx — 1 operation(s) for address.
  name: FedEx Address API
  phrasing_intents:
  - id: ValidateAddress
    intent: Resolve and validate an address
    question: Is this address valid according to FedEx reference data?
  phrasing_ops: 1
  slug: fedex-address-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Availability API from FedEx — 3 operation(s) for availability.
  name: FedEx Availability API
  phrasing_intents:
  - id: RetrieveServicesAndTransitTimes
    intent: Estimate transit times for a shipment
    question: How long will a package take to ship from my origin to a destination?
  - id: GetPackageAndServiceOptions
    intent: List available services and packaging options
    question: Which FedEx Express or Ground services and packaging types are available between two addresses?
  - id: GetSpecialServiceOptions
    intent: List special service options and return types
    question: What special services like signature confirmation or return shipment types are available for a route?
  phrasing_ops: 3
  slug: fedex-availability-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Commodity API from FedEx — 1 operation(s) for commodity.
  name: FedEx Commodity API
  phrasing_intents:
  - id: HSCodeSearchV2
    intent: Search Harmonized System codes by description
    question: Which HS code applies to a product description shipped from a given country?
  phrasing_ops: 1
  slug: fedex-commodity-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Country API from FedEx — 1 operation(s) for country.
  name: FedEx Country API
  phrasing_intents:
  - id: ValidatePostal
    intent: Validate a postal code
    question: Is a given postal code valid for a country?
  phrasing_ops: 1
  slug: fedex-country-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Documents API from FedEx — 5 operation(s) for documents.
  name: FedEx Documents API
  phrasing_intents:
  - id: UploadETDFiles
    intent: Upload pre- or post-shipment trade documents
    question: How do I upload trade documents before a shipment is created?
  - id: ImageUploadServiceInfo
    intent: Upload company letterhead or digital signature images
    question: How do I upload my company letterhead for paperwork?
  - id: ImageEncodedUploadServiceInfo
    intent: Upload base64-encoded letterhead or signature images
    question: Can I upload a letterhead image as base64?
  - id: UploadMultiETDfiles
    intent: Upload several trade documents at once
    question: How do I upload many trade documents in one request?
  - id: UploadMultiEncodedETDfiles
    intent: Upload several base64-encoded trade documents
    question: Can I upload a batch of trade documents as base64?
  phrasing_ops: 5
  slug: fedex-documents-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Dutytax API from FedEx — 1 operation(s) for dutytax.
  name: FedEx Dutytax API
  phrasing_intents:
  - id: DutiesTaxesEstimates
    intent: Estimate duties and taxes for a shipment
    question: How much duty and tax will a package to a recipient pay?
  phrasing_ops: 1
  slug: fedex-dutytax-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Globaltrade API from FedEx — 1 operation(s) for globaltrade.
  name: FedEx Globaltrade API
  phrasing_intents:
  - id: shipmentRegulatoryDetails
    intent: Get regulatory details for a shipment
    question: What customs documents and advisories apply to a shipment?
  phrasing_ops: 1
  slug: fedex-globaltrade-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Irc API from FedEx — 1 operation(s) for irc.
  name: FedEx Irc API
  phrasing_intents:
  - id: CreateCustomerKey
    intent: Generate a customer key and secret for OAuth
    question: How do I get a customer key and secret for my customer's account?
  phrasing_ops: 1
  slug: fedex-irc-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Location API from FedEx — 1 operation(s) for location.
  name: FedEx Location API
  phrasing_intents:
  - id: FindLocation
    intent: Find FedEx locations by address or phone
    question: What FedEx locations are near an address?
  phrasing_ops: 1
  slug: fedex-location-api
- baseURL: https://apis.fedex.com
  baseurl_source: declared
  description: The Webhook API from FedEx — 5 operation(s) for webhook.
  name: FedEx Webhook API
  phrasing_intents:
  - id: RetrieveSubscription
    intent: Get a webhook subscription
    question: How do I look up one webhook subscription by its ID?
  - id: UpdateSubscription
    intent: Update a webhook subscription
    question: Can I change the details of an existing webhook subscription?
  - id: NSMCWebhookAccountReport
    intent: Get a tracking number job report
    question: How do I download the results of a tracking number job?
  - id: NSMCWebhookJobStatus
    intent: Check tracking number job status
    question: Has my tracking number job finished?
  - id: TrackingNumberAssociation
    intent: Add or remove tracking numbers from a webhook
    question: How do I add tracking numbers to a webhook subscription?
  - id: TrackingNumberSynchronousAssociation
    intent: Add or remove tracking numbers synchronously
    question: Can I add or remove tracking numbers from a webhook in a synchronous request?
  phrasing_ops: 6
  slug: fedex-webhook-api
artifact_total: 115
asyncapis:
- description: ''
  name: Fedex Advanced Integrated Visibility Webhooks
  slug: fedex-advanced-integrated-visibility-webhooks
collections:
- collection_type: open
  name: FedEx Track Authorization API
  slug: open-fedex-authorization-api
- collection_type: open
  name: FedEx Authorization Track API
  slug: open-fedex-track-api
- collection_type: open
  name: FedEx Track API
  slug: open-fedex
common:
- group: design
  href: https://artifacts.apis.io/fedex/rules/fedex-rules.yml
  title: ''
  type: Spectral
  url: rules/fedex-rules.yml
- group: design
  href: https://artifacts.apis.io/fedex/json-ld/fedex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fedex-context.jsonld
- group: design
  href: https://artifacts.apis.io/fedex/vocabulary/fedex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fedex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fedex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fedex/asyncapi/fedex-advanced-integrated-visibility-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fedex-advanced-integrated-visibility-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fedex/data-model/fedex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fedex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fedex/changelog/fedex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fedex-changelog.yml
- group: design
  href: https://artifacts.apis.io/fedex/conventions/fedex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fedex-conventions.yml
- group: start
  href: https://artifacts.apis.io/fedex/sandbox/fedex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fedex-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fedex/security/fedex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fedex-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.fedex.com/api/en-us/guides/versioning.html
- group: design
  href: https://artifacts.apis.io/fedex/lifecycle/fedex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fedex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fedex/errors/fedex-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fedex-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fedex/errors/fedex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fedex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fedex/conformance/fedex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fedex-conformance.yml
- group: other
  href: https://artifacts.apis.io/fedex/overlays/fedex-account-number-subscription-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fedex-account-number-subscription-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fedex/hosts/fedex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fedex-hosts.yml
- group: build
  href: https://artifacts.apis.io/fedex/integrations/fedex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fedex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fedex/vendors/fedex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fedex-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/fedex/plans/fedex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fedex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fedex/rate-limits/fedex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fedex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fedex/finops/fedex-finops.yml
  title: ''
  type: FinOps
  url: finops/fedex-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://digital-blog.fedex.com/index.rss
- group: company
  title: FedEx Digital Solutions Blog
  type: Blog
  url: https://digital-blog.fedex.com/
- group: other
  href: https://artifacts.apis.io/fedex/capabilities/fedex-capability-edges.yml
  title: FedEx Business Capability Map
  type: CapabilityMap
  url: capabilities/fedex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fedex/agentic-access/fedex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fedex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fedex/security/fedex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fedex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fedex/authentication/fedex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fedex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fedex
- group: company
  title: ''
  type: Website
  url: https://www.fedex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fedex.com/api/en-us/home.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fedex.com/api/en-us/get-started.html
- group: other
  title: ''
  type: Catalog
  url: https://developer.fedex.com/api/en-us/catalog.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fedex.com/api/en-us/home.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fedex.com/api/en-us/catalog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.fedex.com/api/en-us/guides/pricing-guide.html
- group: operate
  title: ''
  type: Support
  url: https://developer.fedex.com/api/en-us/support.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.fedex.com/api/en-us/announcements.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fedex.com/en-us/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fedex.com/en-us/trust-center/global-privacy-policy.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.fedex.com/en-us/trust-center.html
- group: auth
  title: ''
  type: Security
  url: https://www.fedex.com/en-us/trust-center/vulnerability-disclosure-program.html
- group: commercial
  title: ''
  type: License
  url: https://developer.fedex.com/api/en-us/legal/fdpla.html
- group: commercial
  href: https://artifacts.apis.io/fedex/terms/fedex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fedex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fedex/privacy/fedex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fedex-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/fedex/deprecation/fedex-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/fedex-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/fedex/eligibility/fedex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fedex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fedex/ai-preferences/fedex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fedex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fedex/data-license/fedex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fedex-data-license.yml
created: '2025-03-01'
description: FedEx is a logistics company that provides shipping and delivery services worldwide. They offer a range of solutions for individuals and businesses, including express shipping, freight services, and e-commerce fulfillment. FedEx publishes a suite of REST APIs covering tracking, shipping, rating, address validation, pickup, locator, trade documents, and post-shipment visibility through their developer portal.
finops:
- has_sources: true
  method: derived
  name: FedEx Finops
  primary_unit: subscription
  service_category: ''
  slug: fedex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fedex.png
json_schemas:
- name: AdvcResponseVO
  property_count: 3
  slug: fedex-advc-response-vo
- name: AvailabilitycxsResponseVO
  property_count: 3
  slug: fedex-availabilitycxs-response-vo
- name: body_1
  property_count: 0
  slug: fedex-body-1
- name: body_2
  property_count: 0
  slug: fedex-body-2
- name: body
  property_count: 0
  slug: fedex-body
- name: body_specialserviceoptions
  property_count: 0
  slug: fedex-body-specialserviceoptions
- name: CmdcResponseVO
  property_count: 3
  slug: fedex-cmdc-response-vo
- name: ConfirmConsolidationResultsResponse
  property_count: 3
  slug: fedex-confirm-consolidation-results-response
- name: ConsolidationShipmentResultsResponse
  property_count: 3
  slug: fedex-consolidation-shipment-results-response
- name: CountryCXSResponseVO
  property_count: 3
  slug: fedex-country-cxsresponse-vo
- name: CreateConsolidationResponse
  property_count: 3
  slug: fedex-create-consolidation-response
- name: CreateConsolidationShipmentResponse
  property_count: 3
  slug: fedex-create-consolidation-shipment-response
- name: CustomerKeyInputVO
  property_count: 3
  slug: fedex-customer-key-input-vo
- name: deleteConsolidationResponse
  property_count: 3
  slug: fedex-delete-consolidation-response
- name: DocumentResponseOutputVO
  property_count: 2
  slug: fedex-document-response-output-vo
- name: Domestic_Ground_Shipment
  property_count: 0
  slug: fedex-domestic-ground-shipment
- name: EdtDetailsRequestVO
  property_count: 7
  slug: fedex-edt-details-request-vo
- name: EdtDetailsResponseVO
  property_count: 3
  slug: fedex-edt-details-response-vo
- name: Electronic_Trade_Documents_Requested_Document_Copies
  property_count: 0
  slug: fedex-electronic-trade-documents-requested-document-copies
- name: Express_OneLabelATATime_Child_Shipment
  property_count: 0
  slug: fedex-express-one-label-atatime-child-shipment
- name: FreightShipment_BillTo_Freight_Account
  property_count: 0
  slug: fedex-freight-shipment-bill-to-freight-account
- name: FreightShipment_International_SingleShot_MPS_ShipTo_Freight_Account
  property_count: 0
  slug: fedex-freight-shipment-international-single-shot-mps-ship-to-freight-account
- name: FreightShipment_OneLabelAtATime_MPS_Child_ShipTo_Freight_Account
  property_count: 0
  slug: fedex-freight-shipment-one-label-at-atime-mps-child-ship-to-freight-account
- name: FreightShipment_OneLabelAtATime_MPS_Master_ShipTo_Freight_Account
  property_count: 0
  slug: fedex-freight-shipment-one-label-at-atime-mps-master-ship-to-freight-account
- name: FreightShipment_ShipTo_Freight_Account
  property_count: 0
  slug: fedex-freight-shipment-ship-to-freight-account
- name: FullSchema-confirmOpenShipment
  property_count: 8
  slug: fedex-full-schema-confirm-open-shipment
- name: FullSchema-CreatePickup
  property_count: 11
  slug: fedex-full-schema-create-pickup
- name: Full_Schema_Find_Location
  property_count: 24
  slug: fedex-full-schema-find-location
- name: FullSchema-getOpenShipmentResults
  property_count: 4
  slug: fedex-full-schema-get-open-shipment-results
- name: FullSchema-ImageUploadServiceInputVO
  property_count: 3
  slug: fedex-full-schema-image-upload-service-input-vo
- name: FullSchema-modifyPackageInOpenShipment
  property_count: 6
  slug: fedex-full-schema-modify-package-in-open-shipment
- name: Full_Schema_Multiple_Piece_Shipment
  property_count: 4
  slug: fedex-full-schema-multiple-piece-shipment
- name: Full_Schema_Notification
  property_count: 6
  slug: fedex-full-schema-notification
- name: FullSchema
  property_count: 5
  slug: fedex-full-schema
- name: Full_Schema_SPOD
  property_count: 2
  slug: fedex-full-schema-spod
- name: Full_Schema_Tracking_References
  property_count: 2
  slug: fedex-full-schema-tracking-references
- name: FullSchema-ValidatePostal
  property_count: 9
  slug: fedex-full-schema-validate-postal
- name: Ground_OneLabelATATime_Child_Shipment
  property_count: 0
  slug: fedex-ground-one-label-atatime-child-shipment
- name: Ground_OneLabelATATime_Master_Shipment
  property_count: 0
  slug: fedex-ground-one-label-atatime-master-shipment
- name: GticResponseVO
  property_count: 3
  slug: fedex-gtic-response-vo
- name: HarmonizedCodeSearchRequestVO
  property_count: 1
  slug: fedex-harmonized-code-search-request-vo
- name: HarmonizedCodeSearchResponseVO
  property_count: 3
  slug: fedex-harmonized-code-search-response-vo
- name: ImageUploadServiceOutputVO_1
  property_count: 3
  slug: fedex-image-upload-service-output-vo-1
- name: ImageUploadServiceOutputVO
  property_count: 2
  slug: fedex-image-upload-service-output-vo
- name: IrcpResponseVO
  property_count: 2
  slug: fedex-ircp-response-vo
- name: LoccResponseVO
  property_count: 3
  slug: fedex-locc-response-vo
- name: MinimumSamplePayload-CreateOpenshipmentAsynchronous
  property_count: 0
  slug: fedex-minimum-sample-payload-create-openshipment-asynchronous
- name: MinimumSamplePayload-CreateOpenshipment
  property_count: 0
  slug: fedex-minimum-sample-payload-create-openshipment
- name: MinimumSamplePayload-modifyOpenShipment
  property_count: 0
  slug: fedex-minimum-sample-payload-modify-open-shipment
- name: MinimumSamplePayload
  property_count: 0
  slug: fedex-minimum-sample-payload
- name: ModifyConsolidationResponse
  property_count: 3
  slug: fedex-modify-consolidation-response
- name: MultiBasePreResponse_1
  property_count: 3
  slug: fedex-multi-base-pre-response-1
- name: MultiBasePreResponse
  property_count: 3
  slug: fedex-multi-base-pre-response
- name: NSMCWebhookResponseVO_1
  property_count: 3
  slug: fedex-nsmcwebhook-response-vo-1
- name: NSMCWebhookResponseVO_2
  property_count: 3
  slug: fedex-nsmcwebhook-response-vo-2
- name: NSMCWebhookResponseVO_3
  property_count: 4
  slug: fedex-nsmcwebhook-response-vo-3
- name: NSMCWebhookResponseVO_4
  property_count: 2
  slug: fedex-nsmcwebhook-response-vo-4
- name: PudcResponseVO_CancelPickup
  property_count: 3
  slug: fedex-pudc-response-vo-cancel-pickup
- name: PudcResponseVO_CreatePickup
  property_count: 3
  slug: fedex-pudc-response-vo-create-pickup
- name: PudcResponseVO_PickupAvailability
  property_count: 3
  slug: fedex-pudc-response-vo-pickup-availability
- name: RatcResponseVO
  property_count: 3
  slug: fedex-ratc-response-vo
- name: RegulatoryProfileRequest
  property_count: 0
  slug: fedex-regulatory-profile-request
- name: RegulatoryProfileResponse
  property_count: 3
  slug: fedex-regulatory-profile-response
- name: regulatorydetails_retrieve_body
  property_count: 0
  slug: fedex-regulatorydetails-retrieve-body
- name: Response
  property_count: 4
  slug: fedex-response
- name: RetrieveSubscriptionOutputVO
  property_count: 3
  slug: fedex-retrieve-subscription-output-vo
- name: SamplePayload-InternationalShipmentMPS
  property_count: 0
  slug: fedex-sample-payload-international-shipment-mps
- name: Search_Location_by_Geographic_Coordinates
  property_count: 0
  slug: fedex-search-location-by-geographic-coordinates
- name: Search_Location_by_RETURNS_SERVICES
  property_count: 0
  slug: fedex-search-location-by-returns-services
- name: Search_Location_HOLD_AT_LOCATION
  property_count: 0
  slug: fedex-search-location-hold-at-location
- name: Search_Location_OFFICE_AND_ONSITE
  property_count: 0
  slug: fedex-search-location-office-and-onsite
- name: SHPCResponseVO
  property_count: 2
  slug: fedex-shpcresponse-vo
- name: trackingnumbers_association_body
  property_count: 0
  slug: fedex-trackingnumbers-association-body
- name: TransitTimeOutputVO
  property_count: 3
  slug: fedex-transit-time-output-vo
- name: TrkcResponseVO_ReferenceNumber
  property_count: 3
  slug: fedex-trkc-response-vo-reference-number
- name: TrkcResponseVO_TrackingNumber
  property_count: 3
  slug: fedex-trkc-response-vo-tracking-number
- name: UpdateSubscriptionOutputVO
  property_count: 3
  slug: fedex-update-subscription-output-vo
- name: v1_endofday_body_1
  property_count: 0
  slug: fedex-v1-endofday-body-1
- name: v1_endofday_body
  property_count: 0
  slug: fedex-v1-endofday-body
- name: v3_subscriptions_body
  property_count: 0
  slug: fedex-v3-subscriptions-body
jsonld:
- class_count: 120
  name: Fedex Context
  property_count: 263
  slug: fedex-context
layout: provider
modified: '2026-11-11'
name: FedEx
nav: Providers
network: true
overview: 'FedEx publishes 29 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including API Authorization, Rates and Transit Times API, Ship API, and 14 more. Tagged areas include Address Validation, Freight, Logistics, Pickup, and Ratings.


  The FedEx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FedEx''s developer surface includes changelog, sandbox, engineering blog, authentication, documentation, getting-started guide, API reference, and 42 more developer resources.'
plans:
- name: FedEx Plans Pricing
  plan_count: 6
  slug: fedex-plans-pricing
press:
- date: ''
  title: FedEx to Offer Access to AI-Powered Post-Purchase ...
  url: https://newsroom.fedex.com/newsroom/global-english/fedex-to-offer-access-to-ai-powered-post-purchase-solutions-for-enterprises
- date: ''
  title: FedEx and Cisco Transform Business Through AI Workflows
  url: https://www.virtasant.com/ai-today/unlocking-potential-ai-workflows-at-fedex-cisco
- date: ''
  title: FedEx Freight Adds AI Tools to Boost Win Percentage - TT
  url: https://www.ttnews.com/articles/fedex-freight-ai-tools-2026
- date: ''
  title: Technology and Innovation Policy Perspectives
  url: https://www.fedex.com/en-us/about/policy/technology-innovation.html
- date: ''
  title: FedEx Announces Expansion of FedEx Fulfillment With ...
  url: https://newsroom.fedex.com/newsroom/global-english/fedex-announces-expansion-of-fedex-fulfillment-with-nimble-alliance
random_paper: 4
rate_limits:
- limit_count: 5
  name: FedEx Rate Limits
  slug: fedex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: FedEx API Rules
  rule_count: 61
  severity_counts:
    error: 39
    hint: 0
    info: 7
    warn: 15
  slug: fedex-rules
scopes:
- name: FedEx Scopes
  scope_count: 0
  slug: fedex-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.74
  coverage:
    artifact_dirs: 50
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 73.0
    developer_ergonomics: 65.7
    discoverability: 71.4
    operational_transparency: 71.4
  previous_composite: 71.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 29.4
      derived: 0
      marker_coverage: 58.8
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fedex/fedex-2026-06-20T181131.png
security:
- kind: authentication
  name: FedEx Authentication
  slug: fedex-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FedEx Domain Security
  slug: fedex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FedEx Vulnerability Disclosure
  slug: fedex-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: fedex-find-locations
  slug: fedex-find-locations
  url: https://artifacts.apis.io/fedex/skills/fedex-find-locations.md
- name: fedex-rate-and-ship
  slug: fedex-rate-and-ship
  url: https://artifacts.apis.io/fedex/skills/fedex-rate-and-ship.md
- name: fedex-schedule-pickup
  slug: fedex-schedule-pickup
  url: https://artifacts.apis.io/fedex/skills/fedex-schedule-pickup.md
- name: fedex-track-shipment
  slug: fedex-track-shipment
  url: https://artifacts.apis.io/fedex/skills/fedex-track-shipment.md
slug: fedex
tags:
- Address Validation
- Freight
- Logistics
- Pickup
- Ratings
- Shipping
- Tracking
- Webhook
- Fortune 100
website: https://www.fedex.com/
---
