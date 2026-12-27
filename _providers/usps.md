---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: United States Postal Service Agentic Access
  operation_count: 12
  slug: united-states-postal-service-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 41
apis:
- baseURL: https://apis.usps.com
  baseurl_source: declared
  description: Address validation and standardization operations
  name: United States Postal Service Addresses API
  phrasing_intents:
  - id: validateAddress
    intent: Standardize and validate a US address
    question: How do I fix a US address so it meets USPS standards?
  - id: getCityState
    intent: Look up the city and state for a ZIP Code
    question: Which city and state does a ZIP Code belong to?
  - id: getZIPCode
    intent: Find the ZIP Code for an address
    question: What ZIP Code and ZIP+4 match an address?
  phrasing_ops: 3
  slug: usps-addresses-api
- baseURL: https://apis.usps.com
  baseurl_source: declared
  description: Schedule and manage USPS carrier pickup requests
  name: United States Postal Service Carrier Pickup API
  phrasing_intents:
  - id: scheduleCarrierPickup
    intent: Schedule a free carrier pickup
    question: How do I schedule a free carrier pickup at my business address?
  - id: getCarrierPickup
    intent: Look up a carrier pickup request
    question: What date and time is my carrier pickup scheduled for?
  - id: updateCarrierPickup
    intent: Change a scheduled carrier pickup
    question: Can I add more packages to a pickup I already scheduled?
  - id: cancelCarrierPickup
    intent: Cancel a scheduled carrier pickup
    question: Can I cancel a carrier pickup I scheduled by mistake?
  phrasing_ops: 4
  slug: usps-carrier-pickup-api
- baseURL: https://apis.usps.com
  baseurl_source: declared
  description: Domestic postage pricing and rate calculation operations
  name: United States Postal Service Domestic Prices API
  phrasing_intents:
  - id: searchBaseRates
    intent: Get base postage rates for a domestic shipment
    question: What is the base postage rate for a package from one ZIP code to another?
  - id: searchExtraServiceRates
    intent: Get rates for extra services like insurance or signature
    question: How much does certified mail or signature confirmation cost?
  - id: searchTotalRates
    intent: Get the total postage price including extra services
    question: What is the total price to ship a package including extra services?
  phrasing_ops: 3
  slug: usps-domestic-prices-api
- baseURL: https://apis.usps.com/locations/v3
  baseurl_source: declared
  description: The Files API from United States Postal Service — 2 operation(s) for files.
  name: United States Postal Service Files API
  phrasing_intents:
  - id: getLocationFiles
    intent: List location files for download
    question: Which location files are available to download from the Locations API?
  - id: generateLocationSignedURL
    intent: Generate a download URL for a location file
    question: How do I get a temporary link to download a location file?
  phrasing_ops: 2
  slug: usps-files-api
- baseURL: https://apis.usps.com/subscriptions-adjustments/v3
  baseurl_source: declared
  description: The Listener URL Specification API from United States Postal Service — 1 operation(s) for listener url specification.
  name: United States Postal Service Listener URL Specification API
  phrasing_intents:
  - id: post-notification
    intent: Implement a notification endpoint for adjustment events
    question: How do I receive adjustment event data from USPS subscriptions?
  phrasing_ops: 1
  slug: usps-listener-url-specification-api
- baseURL: https://apis.usps.com/addresses/v3
  baseurl_source: declared
  description: The Resources API from United States Postal Service — 66 operation(s) for resources.
  name: United States Postal Service Resources API
  phrasing_intents:
  - id: get-address
    intent: Standardize a street address
    question: How do I get the ZIP Code and ZIP+4 for a street address?
  - id: get-city-state
    intent: Look up city and state for a ZIP Code
    question: Which city and state does a given ZIP Code belong to?
  - id: get-ZIPCode
    intent: Find the ZIP code for a US address
    question: What ZIP code does a US address belong to?
  - id: get-adjustments
    intent: Get adjustments for a tracking number
    question: What adjustments have been made to a package's tracking number?
  - id: post-fast-appointment
    intent: Create a FAST appointment
    question: How do I schedule a FAST appointment for a trailer?
  - id: put-fast-appointment
    intent: Update a FAST appointment
    question: How do I change the date or time of an appointment I already made?
  - id: delete-fast-appointment
    intent: Cancel a FAST appointment
    question: How do I cancel a FAST appointment I made?
  - id: get-appointment-availability
    intent: Check appointment slots at a facility
    question: When are appointment slots available at a facility?
  phrasing_ops: 84
  slug: usps-resources-api
- baseURL: https://apis.usps.com
  baseurl_source: declared
  description: Package tracking status and event operations
  name: United States Postal Service Tracking API
  phrasing_intents:
  - id: getTracking
    intent: Get a package's tracking status
    question: Has my package been delivered yet?
  - id: getMultipleTracking
    intent: Track several packages in one request
    question: Can I check the delivery status of up to ten packages at once?
  phrasing_ops: 2
  slug: usps-tracking-api
artifact_total: 214
collections:
- collection_type: open
  name: USPS Addresses API
  slug: open-united-states-postal-service-addresses-api
- collection_type: open
  name: USPS Addresses API
  slug: open-united-states-postal-service-addresses
- collection_type: open
  name: USPS Addresses Carrier Pickup API
  slug: open-united-states-postal-service-carrier-pickup-api
- collection_type: open
  name: USPS Carrier Pickup API
  slug: open-united-states-postal-service-carrier-pickup
- collection_type: open
  name: USPS Addresses Domestic Prices API
  slug: open-united-states-postal-service-domestic-prices-api
- collection_type: open
  name: USPS Domestic Prices API
  slug: open-united-states-postal-service-domestic-prices
- collection_type: open
  name: USPS Addresses Tracking API
  slug: open-united-states-postal-service-tracking-api
- collection_type: open
  name: USPS Tracking API
  slug: open-united-states-postal-service-tracking
common:
- group: other
  href: https://artifacts.apis.io/usps/capabilities/usps-capability-edges.yml
  title: United States Postal Service Business Capability Map
  type: CapabilityMap
  url: capabilities/usps-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/usps/rate-limits/usps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usps/plans/usps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usps-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usps/rules/usps-rules.yml
  title: ''
  type: Spectral
  url: rules/usps-rules.yml
- group: design
  href: https://artifacts.apis.io/usps/rules/united-states-postal-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/united-states-postal-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/usps/rules/united-states-postal-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/united-states-postal-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/usps/json-ld/usps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usps-context.jsonld
- group: design
  href: https://artifacts.apis.io/usps/vocabulary/usps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usps/data-model/usps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usps-data-model.yml
- group: operate
  href: https://artifacts.apis.io/usps/changelog/usps-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usps-changelog.yml
- group: design
  href: https://artifacts.apis.io/usps/conventions/usps-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usps-conventions.yml
- group: design
  href: https://artifacts.apis.io/usps/conventions/usps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usps-conventions.yml
- group: start
  href: https://artifacts.apis.io/usps/sandbox/usps-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/usps-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://postalpro.usps.com/mnt/glusterfs/2026-11/USPS%20APIs%202026%20November%20Release%20Notes.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.usps.com/status
- group: design
  href: https://artifacts.apis.io/usps/lifecycle/usps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usps/errors/usps-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/usps-error-codes.yml
- group: design
  href: https://artifacts.apis.io/usps/errors/usps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usps/conformance/usps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usps-conformance.yml
- group: other
  href: https://artifacts.apis.io/usps/overlays/usps-addresses-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usps-addresses-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/usps/well-known/usps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usps-well-known.yml
- group: other
  href: https://artifacts.apis.io/usps/hosts/usps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usps-hosts.yml
- group: build
  href: https://artifacts.apis.io/usps/integrations/usps-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/usps-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usps/vendors/usps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usps-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://about.usps.com/who/leadership
- group: auth
  href: https://artifacts.apis.io/usps/authentication/usps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usps/scopes/usps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usps-scopes.yml
- group: auth
  href: https://artifacts.apis.io/usps/security/usps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usps-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/usps/plans/united-states-postal-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-postal-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usps/rate-limits/united-states-postal-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-postal-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usps/finops/united-states-postal-service-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-postal-service-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.usps.com/
- group: agent
  href: https://artifacts.apis.io/usps/agentic-access/united-states-postal-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-postal-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usps/security/united-states-postal-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-postal-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usps/authentication/united-states-postal-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-states-postal-service-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usps
- group: start
  title: ''
  type: Portal
  url: https://developers.usps.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.usps.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.usps.com/apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.usps.com/terms-and-conditions
- group: operate
  title: ''
  type: FAQ
  url: https://developers.usps.com/faq
- group: operate
  title: ''
  type: Support
  url: https://emailus.usps.com/s/web-tools-inquiry
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USPS
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/USPS/api-examples
- group: company
  title: ''
  type: Blog
  url: https://about.usps.com/news/latestnews.rss
- group: design
  href: https://artifacts.apis.io/usps/rules/united-states-postal-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/united-states-postal-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/usps/vocabulary/united-states-postal-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/united-states-postal-service-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/usps/terms/usps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usps-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usps/eligibility/usps-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usps-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usps/ai-preferences/usps-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usps-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usps/data-license/usps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usps-data-license.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.usps.com/who/legal/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://cop.usps.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://developers.usps.com/contact-us
- group: company
  title: ''
  type: Newsroom
  url: https://about.usps.com/newsroom
- group: company
  title: ''
  type: Twitter
  url: https://x.com/USPS
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/usps
created: '2024-01-01'
description: The United States Postal Service (USPS) provides a modern REST API platform at developers.usps.com that gives ecommerce websites, shipping software, and logistics systems access to postal data and services. APIs cover address validation, package tracking, domestic and international shipping labels, pricing, carrier pickup scheduling, location finding, and Informed Delivery campaign management. The legacy Web Tools platform was retired January 25, 2026, with all functionality migrated to the new OAuth 2.0-secured API platform.
examples:
- key_count: 16
  name: Addresses Address Example
  slug: addresses-address-example
- key_count: 3
  name: Addresses City State Example
  slug: addresses-city-state-example
- key_count: 5
  name: Addresses Zip Code Result Example
  slug: addresses-zip-code-result-example
- key_count: 5
  name: Carrier Pickup Pickup Address Example
  slug: carrier-pickup-pickup-address-example
- key_count: 2
  name: Carrier Pickup Pickup Package Example
  slug: carrier-pickup-pickup-package-example
- key_count: 6
  name: Carrier Pickup Pickup Request Example
  slug: carrier-pickup-pickup-request-example
- key_count: 4
  name: Carrier Pickup Pickup Response Example
  slug: carrier-pickup-pickup-response-example
- key_count: 4
  name: Carrier Pickup Pickup Update Request Example
  slug: carrier-pickup-pickup-update-request-example
- key_count: 10
  name: Domestic Prices Base Rate Request Example
  slug: domestic-prices-base-rate-request-example
- key_count: 5
  name: Domestic Prices Extra Service Rate Request Example
  slug: domestic-prices-extra-service-rate-request-example
- key_count: 1
  name: Domestic Prices Extra Service Rate Response Example
  slug: domestic-prices-extra-service-rate-response-example
- key_count: 1
  name: Domestic Prices Rate Response Example
  slug: domestic-prices-rate-response-example
- key_count: 8
  name: Domestic Prices Total Rate Request Example
  slug: domestic-prices-total-rate-request-example
- key_count: 1
  name: Domestic Prices Total Rate Response Example
  slug: domestic-prices-total-rate-response-example
- key_count: 1
  name: Tracking Multiple Tracking Request Example
  slug: tracking-multiple-tracking-request-example
- key_count: 1
  name: Tracking Multiple Tracking Result Example
  slug: tracking-multiple-tracking-result-example
- key_count: 11
  name: Tracking Tracking Event Example
  slug: tracking-tracking-event-example
- key_count: 2
  name: Tracking Tracking Result Example
  slug: tracking-tracking-result-example
features:
- description: Secure API access using industry-standard OAuth 2.0 Client Credentials flow with Bearer Token authentication.
  name: OAuth 2.0 Authentication
- description: All APIs follow RESTful conventions with JSON request and response bodies.
  name: RESTful Architecture
- description: Testing Environment for Mailers (TEM) at apis-tem.usps.com for safe API testing before going to production.
  name: Sandbox Testing Environment
- description: USPS Coding Accuracy Support System (CASS) compliant address validation and standardization.
  name: Address Standardization
- description: DPV confirmation codes ensure packages can be delivered to the validated address.
  name: Delivery Point Validation
- description: Live package tracking with scan events, timestamps, and location details from USPS systems.
  name: Real-Time Tracking
- description: Event-driven subscription APIs for tracking events, adjustments, and disputes delivered via webhooks.
  name: Webhook Subscriptions
- description: Support for bulk operations including multiple tracking lookups and SCAN Form generation.
  name: Batch Processing
finops:
- has_sources: true
  method: generated
  name: United States Postal Service Finops
  primary_unit: ''
  service_category: Postal / Shipping
  slug: united-states-postal-service-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-postal-service.png
integrations:
- description: USPS shipping integration available through Shopify Shipping for label generation and rate calculation.
  name: Shopify
- description: WooCommerce shipping plugins integrate USPS APIs for rate calculation and label printing.
  name: WooCommerce
- description: Adobe Commerce and Magento integrate USPS for shipping rate display and fulfillment.
  name: Magento
- description: ShipStation multi-carrier shipping platform integrates USPS APIs for ecommerce fulfillment.
  name: ShipStation
- description: EasyPost shipping API aggregator provides access to USPS services alongside other carriers.
  name: EasyPost
- description: Stamps.com and Pitney Bowes shipping platforms integrate USPS APIs for postage and label printing.
  name: Stamps.com
json_schemas:
- name: Address
  property_count: 16
  slug: addresses-address
- name: CityState
  property_count: 3
  slug: addresses-city-state
- name: ZIPCodeResult
  property_count: 5
  slug: addresses-zip-code-result
- name: PickupAddress
  property_count: 5
  slug: carrier-pickup-pickup-address
- name: PickupPackage
  property_count: 2
  slug: carrier-pickup-pickup-package
- name: PickupRequest
  property_count: 6
  slug: carrier-pickup-pickup-request
- name: PickupResponse
  property_count: 4
  slug: carrier-pickup-pickup-response
- name: PickupUpdateRequest
  property_count: 4
  slug: carrier-pickup-pickup-update-request
- name: BaseRateRequest
  property_count: 10
  slug: domestic-prices-base-rate-request
- name: ExtraServiceRateRequest
  property_count: 5
  slug: domestic-prices-extra-service-rate-request
- name: ExtraServiceRateResponse
  property_count: 1
  slug: domestic-prices-extra-service-rate-response
- name: RateResponse
  property_count: 1
  slug: domestic-prices-rate-response
- name: TotalRateRequest
  property_count: 8
  slug: domestic-prices-total-rate-request
- name: TotalRateResponse
  property_count: 1
  slug: domestic-prices-total-rate-response
- name: MultipleTrackingRequest
  property_count: 1
  slug: tracking-multiple-tracking-request
- name: MultipleTrackingResult
  property_count: 1
  slug: tracking-multiple-tracking-result
- name: TrackingEvent
  property_count: 11
  slug: tracking-tracking-event
- name: TrackingResult
  property_count: 2
  slug: tracking-tracking-result
- name: Address Subscription Event
  property_count: 5
  slug: usps-address-notification-event
- name: Subscription
  property_count: 10
  slug: usps-address-subscription
- name: Subscription Event
  property_count: 5
  slug: usps-adjustment-notification
- name: Subscription
  property_count: 11
  slug: usps-adjustment-subscription
- name: Adjustments
  property_count: 0
  slug: usps-adjustments
- name: Appointment
  property_count: 20
  slug: usps-appointment-full
- name: Authorization Code Credentials Token Request
  property_count: 6
  slug: usps-authorization-code-credentials
- name: International Base Rates Query
  property_count: 15
  slug: usps-base-rates-query
- name: CampaignDetailsResponse
  property_count: 2
  slug: usps-campaign-details-response
- name: CampaignEditResponse
  property_count: 35
  slug: usps-campaign-edit-response
- name: CampaignEdit
  property_count: 17
  slug: usps-campaign-edit
- name: Campaign
  property_count: 35
  slug: usps-campaign
- name: Cancel Label Response
  property_count: 3
  slug: usps-cancel-response
- name: Cancellation Request
  property_count: 7
  slug: usps-cancellation-request
- name: Cancellation Response
  property_count: 8
  slug: usps-cancellation-response
- name: Change Of Address Search Request
  property_count: 7
  slug: usps-change-of-address-search-request
- name: Client Application Token Response
  property_count: 11
  slug: usps-client-application-token-response
- name: Client Credentials Token Request
  property_count: 4
  slug: usps-client-credentials
- name: CloseODContainerRequest
  property_count: 3
  slug: usps-close-odcontainer-request
- name: Change of Address Subscription Event
  property_count: 6
  slug: usps-coa-notification-event
- name: Subscription
  property_count: 10
  slug: usps-coa-subscription
- name: ContainerIDPackagesBody
  property_count: 2
  slug: usps-container-idpackages-body
- name: Container
  property_count: 16
  slug: usps-container
- name: Create OD Container Request
  property_count: 16
  slug: usps-create-odcontainer-request
- name: Create OD Container Response for `multipart/form-data`.
  property_count: 5
  slug: usps-create-odcontainer-response
- name: DetailSuccessResponse
  property_count: 2
  slug: usps-detail-success-response
- name: Subscription Event
  property_count: 5
  slug: usps-dispute-notification
- name: Subscription
  property_count: 11
  slug: usps-dispute-subscription
- name: Parcel Drop Shipment Facility Location
  property_count: 12
  slug: usps-drop-shipment-location
- name: EditPackageCampaignResponse
  property_count: 25
  slug: usps-edit-package-campaign-response
- name: EditPackageCampaign
  property_count: 11
  slug: usps-edit-package-campaign
- name: Enrollment Request
  property_count: 1
  slug: usps-enrollment-request
- name: Enrollment Statuses
  property_count: 1
  slug: usps-enrollment-statuses
- name: Estimates
  property_count: 0
  slug: usps-estimates
- name: International Extra Service Rate Query
  property_count: 11
  slug: usps-extra-service-rate-query
- name: Indicia IMB Response
  property_count: 3
  slug: usps-indicia-imb-response
- name: Indicia Request
  property_count: 2
  slug: usps-indicia-request
- name: Indicia Response
  property_count: 3
  slug: usps-indicia-response
- name: International Package Request
  property_count: 6
  slug: usps-international-label-request
- name: International Package Response
  property_count: 4
  slug: usps-international-label-response
- name: International Package Response for `application/vnd.usps.labels+json` and `application/vnd.usps.labels+xml`.
  property_count: 16
  slug: usps-international-label-vendor-response
- name: International Letter Rates Query
  property_count: 10
  slug: usps-international-letter-rates-query
- name: International Rate List Query
  property_count: 12
  slug: usps-international-rate-list-query
- name: Label Metadata
  property_count: 23
  slug: usps-label-metadata
- name: Label Package Response for `multipart/form-data`.
  property_count: 7
  slug: usps-label-multi-part-response
- name: Domestic Package Request
  property_count: 7
  slug: usps-label-request
- name: Label Package Response for `application/vnd.usps.labels+json` and `application/vnd.usps.labels+xml`.
  property_count: 27
  slug: usps-label-vendor-response
- name: Hypermedia Links
  property_count: 0
  slug: usps-links
- name: Mailer Response
  property_count: 1
  slug: usps-mailer-response
- name: Manifest
  property_count: 2
  slug: usps-manifest
- name: NoQRCodeResponse
  property_count: 3
  slug: usps-no-qrcode-response
- name: OptionsRequest
  property_count: 0
  slug: usps-options-request
- name: OptionsResponse
  property_count: 0
  slug: usps-options-response
- name: PackageCampaign
  property_count: 25
  slug: usps-package-campaign
- name: Subscription Event
  property_count: 5
  slug: usps-package-transaction-details-notification
- name: Subscription
  property_count: 11
  slug: usps-package-transaction-details-subscription
- name: Pagination Metadata
  property_count: 6
  slug: usps-pagination-metadata
- name: Parcel Locker Location
  property_count: 0
  slug: usps-parcel-locker-location
- name: Interested parties identity information
  property_count: 2
  slug: usps-parties
- name: Payment Account
  property_count: 6
  slug: usps-payment-account
- name: Post Office Location
  property_count: 15
  slug: usps-post-office-location
- name: QRCodeRequest
  property_count: 2
  slug: usps-qrcode-request
- name: QRCodeResponse
  property_count: 11
  slug: usps-qrcode-response
- name: QueryString
  property_count: 2
  slug: usps-query-string
- name: ReconciliationAdjustments
  property_count: 0
  slug: usps-reconciliation-adjustments
- name: Records Response
  property_count: 8
  slug: usps-records-response
- name: Refresh Token Credentials Request
  property_count: 5
  slug: usps-refresh-token-credentials
- name: Resource Owner/User Claims
  property_count: 4
  slug: usps-resource-owner-claims
- name: Resource Owner Token Response
  property_count: 16
  slug: usps-resource-owner-token-response
- name: Returns Package Request
  property_count: 7
  slug: usps-return-label-request
- name: Scan Event Extract Subscription Event
  property_count: 5
  slug: usps-scan-event-extract-tracking-notification
- name: SCAN Form
  property_count: 11
  slug: usps-scanform-request
- name: SCAN Form
  property_count: 2
  slug: usps-scanform
- name: SCAN Form Vendor Response
  property_count: 13
  slug: usps-scanform-vendor-response
- name: ServiceStandardsResponse
  property_count: 8
  slug: usps-service-standards-response
- name: Shipment Tracking Event
  property_count: 12
  slug: usps-shipment-tracking
- name: Signed URL Response
  property_count: 4
  slug: usps-signed-urlresponse
- name: SinglePackageCampaignResponse
  property_count: 25
  slug: usps-single-package-campaign-response
- name: Slot Availability
  property_count: 26
  slug: usps-slot-availability
- name: Slots
  property_count: 1
  slug: usps-slots
- name: Standards
  property_count: 0
  slug: usps-standards
- name: Subscription List
  property_count: 0
  slug: usps-subscriptions
- name: SummarySuccessResponse
  property_count: 5
  slug: usps-summary-success-response
- name: Token Revocation Request
  property_count: 2
  slug: usps-token-revoke-request
- name: Total Rate Details
  property_count: 1
  slug: usps-total-rates-query-result
- name: Total Rates Query
  property_count: 18
  slug: usps-total-rates-query
- name: Tracking Information Fields
  property_count: 55
  slug: usps-tracking-details
- name: Tracking Notification Acknowledgment
  property_count: 2
  slug: usps-tracking-notification-acknowledgement
- name: Tracking Notification Request
  property_count: 8
  slug: usps-tracking-notification-request
- name: Subscription Event
  property_count: 5
  slug: usps-tracking-notification
- name: TrackingNumberPartialSuccessResponse
  property_count: 1
  slug: usps-tracking-number-partial-success-response
- name: Proof of delivery request
  property_count: 17
  slug: usps-tracking-proof-of-delivery-request
- name: Proof of Delivery Response
  property_count: 2
  slug: usps-tracking-proof-of-delivery-response
- name: Subscription
  property_count: 11
  slug: usps-tracking-subscription
- name: Summary Tracking Information
  property_count: 6
  slug: usps-tracking-summary
- name: Subscription Event
  property_count: 5
  slug: usps-unpaid-packages-notification
- name: Subscription
  property_count: 11
  slug: usps-unpaid-packages-subscription
- name: URI String
  property_count: 0
  slug: usps-uristring
- name: Zip5CodesResponse
  property_count: 2
  slug: usps-zip5-codes-response
json_structures:
- name: Addresses Address Structure
  property_count: 16
  slug: addresses-address-structure
- name: Addresses City State Structure
  property_count: 3
  slug: addresses-city-state-structure
- name: Addresses Zip Code Result Structure
  property_count: 5
  slug: addresses-zip-code-result-structure
- name: Carrier Pickup Pickup Address Structure
  property_count: 5
  slug: carrier-pickup-pickup-address-structure
- name: Carrier Pickup Pickup Package Structure
  property_count: 2
  slug: carrier-pickup-pickup-package-structure
- name: Carrier Pickup Pickup Request Structure
  property_count: 6
  slug: carrier-pickup-pickup-request-structure
- name: Carrier Pickup Pickup Response Structure
  property_count: 4
  slug: carrier-pickup-pickup-response-structure
- name: Carrier Pickup Pickup Update Request Structure
  property_count: 4
  slug: carrier-pickup-pickup-update-request-structure
- name: Domestic Prices Base Rate Request Structure
  property_count: 10
  slug: domestic-prices-base-rate-request-structure
- name: Domestic Prices Extra Service Rate Request Structure
  property_count: 5
  slug: domestic-prices-extra-service-rate-request-structure
- name: Domestic Prices Extra Service Rate Response Structure
  property_count: 1
  slug: domestic-prices-extra-service-rate-response-structure
- name: Domestic Prices Rate Response Structure
  property_count: 1
  slug: domestic-prices-rate-response-structure
- name: Domestic Prices Total Rate Request Structure
  property_count: 8
  slug: domestic-prices-total-rate-request-structure
- name: Domestic Prices Total Rate Response Structure
  property_count: 1
  slug: domestic-prices-total-rate-response-structure
- name: Tracking Multiple Tracking Request Structure
  property_count: 1
  slug: tracking-multiple-tracking-request-structure
- name: Tracking Multiple Tracking Result Structure
  property_count: 1
  slug: tracking-multiple-tracking-result-structure
- name: Tracking Tracking Event Structure
  property_count: 11
  slug: tracking-tracking-event-structure
- name: Tracking Tracking Result Structure
  property_count: 2
  slug: tracking-tracking-result-structure
jsonld:
- class_count: 3
  name: United States Postal Service Addresses Context
  property_count: 16
  slug: united-states-postal-service-addresses-context
- class_count: 5
  name: United States Postal Service Carrier Context
  property_count: 17
  slug: united-states-postal-service-carrier-context
- class_count: 8
  name: United States Postal Service Domestic Context
  property_count: 19
  slug: united-states-postal-service-domestic-context
- class_count: 4
  name: United States Postal Service Tracking Context
  property_count: 18
  slug: united-states-postal-service-tracking-context
- class_count: 120
  name: Usps Context
  property_count: 368
  slug: usps-context
layout: provider
modified: '2026-11-11'
name: United States Postal Service
nav: Providers
network: true
overview: 'United States Postal Service publishes 41 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Addresses API, Carrier Pickup API, Domestic Prices API, and 4 more. Tagged areas include Government, Postal Service, Shipping, Logistics, and Address Validation.


  The United States Postal Service catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  United States Postal Service''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, FAQ, and 51 more developer resources.'
plans:
- name: United States Postal Service Plans Pricing
  plan_count: 2
  slug: united-states-postal-service-plans-pricing
- name: United States Postal Service Plans Pricing
  plan_count: 2
  slug: usps-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: United States Postal Service Rate Limits
  slug: united-states-postal-service-rate-limits
- limit_count: 1
  name: United States Postal Service Rate Limits
  slug: usps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States Postal Service — united states postal service jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-postal-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: United States Postal Service — united states postal service rules
  rule_count: 39
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 23
  slug: united-states-postal-service-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: United States Postal Service API Rules
  rule_count: 72
  severity_counts:
    error: 39
    hint: 0
    info: 11
    warn: 22
  slug: usps-rules
scopes:
- name: United States Postal Service Scopes
  scope_count: 44
  slug: usps-scopes
  summary_line: 44 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 13.3
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.93
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 45.5
    contract_quality: 50.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 81.8
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usps/usps-2026-06-20T200718.png
security:
- kind: authentication
  name: United States Postal Service Authentication
  slug: united-states-postal-service-authentication
  summary_line: http · 1 scheme
- kind: authentication
  name: United States Postal Service Authentication
  slug: usps-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: United States Postal Service Domain Security
  slug: united-states-postal-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: United States Postal Service Domain Security
  slug: usps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: find-locations-and-delivery-estimates
  slug: usps-find-locations-and-delivery-estimates
  url: https://artifacts.apis.io/usps/skills/usps-find-locations-and-delivery-estimates.md
- name: price-and-label-a-domestic-shipment
  slug: usps-price-and-label-a-domestic-shipment
  url: https://artifacts.apis.io/usps/skills/usps-price-and-label-a-domestic-shipment.md
- name: schedule-a-carrier-pickup
  slug: usps-schedule-a-carrier-pickup
  url: https://artifacts.apis.io/usps/skills/usps-schedule-a-carrier-pickup.md
- name: track-a-package
  slug: usps-track-a-package
  url: https://artifacts.apis.io/usps/skills/usps-track-a-package.md
- name: validate-an-address
  slug: usps-validate-an-address
  url: https://artifacts.apis.io/usps/skills/usps-validate-an-address.md
slug: usps
tags:
- Government
- Postal Service
- Shipping
- Logistics
- Address Validation
- Package Tracking
use_cases:
- description: Calculate shipping rates, generate labels, and provide package tracking directly within e-commerce checkout flows.
  name: E-Commerce Shipping Integration
- description: Validate and standardize customer addresses during checkout to reduce failed deliveries and return rates.
  name: Address Verification at Checkout
- description: Programmatically create domestic and international USPS shipping labels with barcodes for fulfillment operations.
  name: Shipping Label Generation
- description: Schedule and manage USPS carrier pickups automatically based on order fulfillment triggers.
  name: Carrier Pickup Automation
- description: Compare USPS service options and pricing to select the most cost-effective shipping method.
  name: Logistics Rate Shopping
- description: Display accurate expected delivery dates to customers using USPS service standards data.
  name: Delivery Time Estimation
- description: Help customers locate the nearest USPS facility for drop-offs or in-person services.
  name: Post Office Finder
- description: Enhance customer engagement by adding digital content to mail pieces viewed through Informed Delivery.
  name: Informed Delivery Campaigns
website: https://www.usps.com/
---
