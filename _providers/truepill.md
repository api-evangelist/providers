---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.truepill.com'', ''status'': 301, ''note'': ''declared website redirects to https://rx.fuzehealth.com/ — a different registrable domain (truepill.com -> fuzehealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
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
    operation_distinctiveness: false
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Truepill Agentic Access
  operation_count: 158
  slug: truepill-agentic-access
  summary_line: 158 operations · 69 acting
api_count: 1
apis:
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: Telehealth consult creation, retrieval, media attachment and status simulation. Published at v0 under /consults/v0 — pre-1.0 by the provider's own numbering, with no stability statement.
  name: Truepill Consults API
  phrasing_intents:
  - id: getConsultsV0
    intent: List patient video consults
    question: Which video consults has a patient scheduled?
  - id: getConsultsV0ConsultConsult_id
    intent: Get a video consult
    question: What questions did the patient answer in a video consult?
  - id: deleteConsultsV0ConsultConsult_id
    intent: Delete a video consult
    question: How do I cancel a patient's video consult?
  - id: postConsultsV0Consult
    intent: Start a video consult
    question: How do I start a video consult for a patient?
  - id: patchConsultsV0ConsultConsult_idMedia
    intent: Add or replace media for a consult
    question: How do I upload a selfie to a video consult?
  - id: patchConsultsV0ConsultConsult_idSimulate
    intent: Simulate a consult status change
    question: Can I test what happens when a consult is approved or rejected?
  phrasing_ops: 6
  slug: truepill-consults-api
- baseURL: https://rxapi.fuzehealth.com/diagnostics/v0
  baseurl_source: declared
  description: At-home diagnostics — test catalogue, kit serial validation, order creation and registration, rejection detail and results retrieval. Published at v0, with a v2 results endpoint alongside it.
  name: Truepill Diagnostics API
  phrasing_intents:
  - id: getDiagnosticsV0Kits
    intent: List available diagnostic kits
    question: Which diagnostic kits are available to order?
  - id: getDiagnosticsV0Orders
    intent: List diagnostic orders
    question: Which diagnostic orders have been placed?
  - id: postDiagnosticsV0Orders
    intent: Order a new kit for a patient
    question: How do I ship a new kit to a patient for a test?
  - id: getDiagnosticsV0Tests
    intent: List available diagnostic tests
    question: What tests can I order through diagnostics?
  - id: getDiagnosticsV0OrdersOrder_id
    intent: Get a diagnostic order
    question: What are the details of one diagnostic order?
  - id: getDiagnosticsV0OrdersOrder_idRejection
    intent: Get rejections for a diagnostic order
    question: Why was a diagnostic order rejected?
  - id: getDiagnosticsV0OrdersOrder_idResults
    intent: Get test results for a diagnostic order
    question: How do I read the test results for a lab order?
  - id: getDiagnosticsV2OrdersOrder_idResults
    intent: Get results for a diagnostic order
    question: Where do I get the results of a diagnostic order?
  phrasing_ops: 10
  slug: truepill-diagnostics-api
- baseURL: https://rxapi.fuzehealth.com/v1
  baseurl_source: declared
  description: The scheduled-actions API from Truepill — 1 operation(s) for scheduled-actions.
  name: Truepill Scheduled Actions API
  phrasing_intents:
  - id: getScheduledactions
    intent: List scheduled actions
    question: What actions are scheduled for my account?
  phrasing_ops: 1
  slug: truepill-scheduled-actions-api
- baseURL: https://rxapi.fuzehealth.com/v1
  baseurl_source: declared
  description: The scheduled-fill-requests API from Truepill — 2 operation(s) for scheduled-fill-requests.
  name: Truepill Scheduled Fill Requests API
  phrasing_intents:
  - id: getScheduledfillrequests
    intent: Look up a scheduled fill request
    question: How do I see the details of a scheduled fill request?
  - id: postScheduledfillrequests
    intent: Reschedule a fill request submitted too soon
    question: How do I push back a fill request that was submitted too early?
  - id: putScheduledfillrequestsId
    intent: Update a scheduled fill request
    question: Can I change the details of a scheduled fill request?
  - id: deleteScheduledfillrequestsId
    intent: Delete a scheduled fill request
    question: How do I cancel a scheduled fill request?
  phrasing_ops: 4
  slug: truepill-scheduled-fill-requests-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Auto Refill API from Truepill — 10 operation(s) for auto refill.
  name: Truepill Auto Refill API
  phrasing_intents:
  - id: getV1Autorefill
    intent: List prescriptions on auto-refill (v1)
    question: Which prescriptions are on auto-refill through the v1 endpoint?
  - id: getApiV1Autorefill
    intent: List prescriptions on auto-refill (api v1)
    question: What auto-refill subscriptions exist on the /api/v1 path?
  - id: getV1AutorefillPrescription_token
    intent: Get an auto-refill subscription (v1)
    question: How do I check the status of one auto-refill subscription on v1?
  - id: postV1AutorefillPrescription_token
    intent: Subscribe a prescription to auto-refill (v1)
    question: How do I set up auto-refill for a prescription on the v1 path?
  - id: deleteV1AutorefillPrescription_token
    intent: Cancel an auto-refill subscription (v1)
    question: How do I stop auto-refill for a prescription on the v1 path?
  - id: getApiV1AutorefillPrescription_token
    intent: Get an auto-refill subscription
    question: Is my auto-refill subscription still active?
  - id: postApiV1AutorefillPrescription_token
    intent: Start an auto-refill subscription
    question: How do I set up automatic refills for my prescription?
  - id: deleteApiV1AutorefillPrescription_token
    intent: Cancel an auto-refill subscription
    question: How do I stop auto-refills for a prescription?
  phrasing_ops: 14
  slug: truepill-auto-refill-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Availability API from Truepill — 2 operation(s) for availability.
  name: Truepill Availability API
  phrasing_intents:
  - id: getV1Availability
    intent: Get NDC availability (v1)
    question: Is a drug with a given NDC number in stock?
  - id: getApiV1Availability
    intent: Get NDC availability (api/v1)
    question: Can I look up NDC availability through the api/v1 path?
  phrasing_ops: 2
  slug: truepill-availability-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Cancel Request API from Truepill — 2 operation(s) for cancel request.
  name: Truepill Cancel Request API
  phrasing_intents:
  - id: postV1Cancel_request
    intent: Cancel a fill request (v1)
    question: How do I cancel a fill request with the v1 endpoint?
  - id: postApiV1Cancel_request
    intent: Cancel a fill request (legacy)
    question: Can I cancel a fill request with the legacy /api/v1 endpoint?
  phrasing_ops: 2
  slug: truepill-cancel-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Copay Request API from Truepill — 6 operation(s) for copay request.
  name: Truepill Copay Request API
  phrasing_intents:
  - id: getV1Copay_requestRequest_id
    intent: Get a copay request (v1)
    question: What does a copay request look like on the v1 endpoint?
  - id: getApiV1Copay_requestRequest_id
    intent: Get a copay request (api)
    question: Can I fetch a copay request using the /api/v1 path?
  - id: postV1Copay_request
    intent: Request copay info for prescriptions (v1)
    question: How do I get copay costs for a patient's prescriptions?
  - id: postApiV1Copay_request
    intent: Request copay info for prescriptions (api)
    question: Can I send a copay request through the /api/v1 path?
  - id: postV1Copay_requestCancel
    intent: Cancel a copay request (v1)
    question: Can I cancel a copay request that is still pending?
  - id: postApiV1Copay_requestCancel
    intent: Cancel a copay request (api)
    question: Is it possible to cancel a copay request through the /api/v1 path?
  phrasing_ops: 6
  slug: truepill-copay-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Coverage Request API from Truepill — 2 operation(s) for coverage request.
  name: Truepill Coverage Request API
  phrasing_intents:
  - id: postV1Coverage_request
    intent: Request a patient's insurance coverage
    question: Can Truepill check whether a patient has any valid insurance plans?
  - id: postApiV1Coverage_request
    intent: Request a patient's insurance coverage (legacy endpoint)
    question: Is there an older API endpoint for checking a patient's insurance coverage?
  phrasing_ops: 2
  slug: truepill-coverage-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Direct Transfer API from Truepill — 8 operation(s) for direct transfer.
  name: Truepill Direct Transfer API
  phrasing_intents:
  - id: getV1Direct_transferDirect_transfer_token
    intent: Get a v1 direct transfer by token
    question: How do I look up a v1 direct transfer using its token?
  - id: getApiV1Direct_transferDirect_transfer_token
    intent: Look up a direct pharmacy transfer
    question: How do I check the status of a direct transfer I started?
  - id: getV1Direct_transferDirect_transfer_tokenWebhook_events
    intent: List v1 direct transfer webhook events
    question: What webhook events have been sent for a v1 direct transfer?
  - id: getApiV1Direct_transferDirect_transfer_tokenWebhook_events
    intent: List webhook events for a direct transfer
    question: Did Truepill receive the prescription I sent through a direct transfer?
  - id: postV1Direct_transfer
    intent: Create a v1 direct transfer
    question: How do I send a prescription via direct transfer using the v1 endpoint?
  - id: postV2Direct_transfer
    intent: Create a v2 direct transfer
    question: Is there a v2 endpoint for direct pharmacy-to-pharmacy transfers?
  - id: postApiV1Direct_transfer
    intent: Create an API v1 direct transfer
    question: Can I create a direct transfer through the API v1 endpoint?
  - id: postApiV2Direct_transfer
    intent: Start a direct pharmacy-to-pharmacy transfer
    question: How do I transfer a prescription from our pharmacy to a Truepill pharmacy programmatically?
  phrasing_ops: 8
  slug: truepill-direct-transfer-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The External Location Matches API from Truepill — 2 operation(s) for external location matches.
  name: Truepill External Location Matches API
  phrasing_intents:
  - id: getV1External_location_matches
    intent: Search external locations by address (v1)
    question: Can I look up a pharmacy location by its address using the v1 endpoint?
  - id: postV1External_location_matches
    intent: Match multiple addresses to external locations (v1)
    question: How do I match a batch of addresses to external pharmacy locations with the v1 endpoint?
  - id: getApiV1External_location_matches
    intent: Search external location matches by address
    question: Which external location matches a given address?
  - id: postApiV1External_location_matches
    intent: Match multiple addresses against external locations
    question: Can I submit a batch of addresses to find their external location matches?
  phrasing_ops: 4
  slug: truepill-external-location-matches-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The External Locations API from Truepill — 4 operation(s) for external locations.
  name: Truepill External Locations API
  phrasing_intents:
  - id: getV1External_locations
    intent: Search external locations by zip code
    question: Which external locations are near a given zip code?
  - id: getApiV1External_locations
    intent: Search external locations by zip code (legacy)
    question: Is there an older API version for searching external locations by zip code?
  - id: getV1External_locationsId
    intent: Get an external location by id
    question: How do I look up one external location by its id?
  - id: getApiV1External_locationsId
    intent: Get an external location by id (legacy)
    question: Is there a legacy endpoint for fetching one external location by id?
  phrasing_ops: 4
  slug: truepill-external-locations-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The External Transfers API from Truepill — 2 operation(s) for external transfers.
  name: Truepill External Transfers API
  phrasing_intents:
  - id: getV1External_transfersId
    intent: Get an external transfer (v1)
    question: What are the details of an external transfer?
  - id: getApiV1External_transfersId
    intent: Get an external transfer (api v1)
    question: Can I fetch an external transfer through the api v1 path?
  phrasing_ops: 2
  slug: truepill-external-transfers-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Fill Request API from Truepill — 8 operation(s) for fill request.
  name: Truepill Fill Request API
  phrasing_intents:
  - id: getV1Fill_requestUrl_token
    intent: Look up a fill request by URL token
    question: How do I see the original fill request payload submitted for a URL token?
  - id: getApiV1Fill_requestUrl_token
    intent: Look up a fill request by URL token (legacy path)
    question: Is there an older /api/v1 path for looking up a fill request by URL token?
  - id: getV1Fill_requestUrl_tokenWebhook_events
    intent: List webhook events for a fill request
    question: What webhook events have been sent for a fill request?
  - id: getApiV1Fill_requestUrl_tokenWebhook_events
    intent: List webhook events for a fill request (legacy path)
    question: Is there an older /api/v1 path for listing a fill request's webhook events?
  - id: postV1Fill_request
    intent: Submit a fill or refill request
    question: How do I fill or refill a patient's prescriptions and order OTC products?
  - id: postApiV1Fill_request
    intent: Submit a fill or refill request (legacy path)
    question: Is there an older /api/v1 path for submitting a fill request?
  - id: putV1Fill_requestUrl_tokenStripe_payment
    intent: Update a fill request's Stripe payment
    question: How do I change the Stripe payment on a fill request?
  - id: putApiV1Fill_requestUrl_tokenStripe_payment
    intent: Update a fill request's Stripe payment (legacy path)
    question: Is there an older /api/v1 path for updating a fill request's Stripe payment?
  phrasing_ops: 8
  slug: truepill-fill-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Fill Requests API from Truepill — 2 operation(s) for fill requests.
  name: Truepill Fill Requests API
  phrasing_intents:
  - id: getV1Fill_requests
    intent: List fill requests (v1)
    question: Which prescription fill requests exist in the v1 API?
  - id: getApiV1Fill_requests
    intent: List fill requests (legacy /api)
    question: What fill requests does the legacy /api endpoint return?
  phrasing_ops: 2
  slug: truepill-fill-requests-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Fuzion Test API from Truepill — 2 operation(s) for fuzion test.
  name: Truepill Fuzion Test API
  phrasing_intents:
  - id: postV1Fuzion_test
    intent: Test the Fuzion endpoint at /v1
    question: Can I hit the Fuzion test endpoint at /v1?
  - id: postApiV1Fuzion_test
    intent: Test a fuzion endpoint
    question: How do I send a test request to the fuzion endpoint?
  phrasing_ops: 2
  slug: truepill-fuzion-test-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Insurance API from Truepill — 6 operation(s) for insurance.
  name: Truepill Insurance API
  phrasing_intents:
  - id: getV1InsuranceInsurance_token
    intent: Get insurance details (v1)
    question: How do I look up a patient's insurance details with the v1 endpoint?
  - id: getApiV1InsuranceInsurance_token
    intent: Get insurance details by token
    question: How do I look up a patient's insurance details?
  - id: postV1Insurance
    intent: Associate an insurance with a patient (v1)
    question: How do I link an insurance to a patient using the v1 endpoint?
  - id: postApiV1Insurance
    intent: Associate an insurance with a patient (api v1)
    question: Can I attach an insurance to a patient through the api v1 endpoint?
  - id: postV1InsuranceEligibilitycheck
    intent: Check insurance eligibility (v1)
    question: How do I check a patient's insurance eligibility with the v1 endpoint?
  - id: postApiV1InsuranceEligibilitycheck
    intent: Check insurance eligibility (api v1)
    question: Can I check insurance eligibility through the api v1 endpoint?
  phrasing_ops: 6
  slug: truepill-insurance-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Media API from Truepill — 12 operation(s) for media.
  name: Truepill Media API
  phrasing_intents:
  - id: getV1MediaId
    intent: Get a media record by ID
    question: How do I look up a media record by its ID in the v1 API?
  - id: getV2MediaId
    intent: Get a media record by ID (v2)
    question: Can I fetch a media record by ID using the v2 API?
  - id: getApiV1MediaId
    intent: Get a media record by ID (API v1)
    question: How do I fetch a media record by ID through the API v1 path?
  - id: getApiV2MediaId
    intent: Get a signed read link for a media file
    question: Can I get a signed URL to read a media file from Google Storage?
  - id: getV1MediaIdSignedurlRead
    intent: Get a signed read URL for a media file
    question: How do I get a signed URL to read a media file from Google Storage?
  - id: getV1MediaIdSignedurlWrite
    intent: Get a signed write URL for a media file
    question: How do I get a signed URL to upload a media file to Google Storage?
  - id: getApiV1MediaIdSignedurlWrite
    intent: Get a signed write URL for a media file (API v1)
    question: Can I generate a signed write URL for a media file through the API v1 path?
  - id: getApiV1MediaIdSignedurlRead
    intent: Get a signed read URL for a media file via v1
    question: Is there a v1 endpoint that returns a temporary Google Storage link for reading a stored file?
  phrasing_ops: 12
  slug: truepill-media-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Nearby Same Day Pickup Locations API from Truepill — 2 operation(s) for nearby same day pickup locations.
  name: Truepill Nearby Same Day Pickup Locations API
  phrasing_intents:
  - id: getV1Nearby_same_day_pickup_locations
    intent: Find nearby same-day pickup pharmacies
    question: Which pharmacies can fill my prescription within the same day?
  - id: getApiV1Nearby_same_day_pickup_locations
    intent: Find nearby same-day pickup pharmacies (legacy)
    question: Is there an older endpoint for same-day pickup pharmacies?
  phrasing_ops: 2
  slug: truepill-nearby-same-day-pickup-locations-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Open Api API from Truepill — 2 operation(s) for open api.
  name: Truepill Open API
  phrasing_intents:
  - id: getV1OpenapiApiyml
    intent: Get the v1 OpenAPI spec
    question: Where is the v1 OpenAPI spec for Truepill APIs?
  - id: getApiV1OpenapiApiyml
    intent: Get the /api/v1 OpenAPI spec
    question: Is there an /api/v1 OpenAPI spec for the Truepill APIs?
  phrasing_ops: 2
  slug: truepill-open-api-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Order API from Truepill — 4 operation(s) for order.
  name: Truepill Order API
  phrasing_intents:
  - id: getV1OrderToken
    intent: Get an order by its v1 token
    question: How do I look up an order using the v1 order token?
  - id: getApiV1OrderToken
    intent: Get an order by its token
    question: How do I look up the details of an order when I only have its token?
  - id: postV1Order
    intent: Place an order via the v1 endpoint
    question: How do I submit a prescription refill order through the v1 endpoint?
  - id: postApiV1Order
    intent: Create an order to fill prescriptions
    question: How do I refill a patient's prescriptions in one order?
  phrasing_ops: 4
  slug: truepill-order-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Patient API from Truepill — 8 operation(s) for patient.
  name: Truepill Patient API
  phrasing_intents:
  - id: getV1Patient
    intent: Find a patient by name, DOB and gender
    question: Can I find a patient's record by first name, last name, date of birth and gender?
  - id: putV1Patient
    intent: Create a patient record
    question: How do I create a patient record and get a patient token?
  - id: getApiV1Patient
    intent: Find a patient by name, DOB and gender (legacy path)
    question: Can I find a patient by name, DOB and gender using the older /api/v1 path?
  - id: putApiV1Patient
    intent: Create a patient record (legacy path)
    question: How do I create a patient record using the older /api/v1 path?
  - id: getV1PatientPatient_token
    intent: Get a patient record by patient token
    question: How do I retrieve a patient's record when I have their patient token?
  - id: postV1PatientPatient_token
    intent: Update a patient's contact details
    question: How do I update a patient's phone number or email address?
  - id: getApiV1PatientPatient_token
    intent: Get a patient record by patient token (legacy path)
    question: How do I retrieve a patient's record using the older /api/v1 path?
  - id: postApiV1PatientPatient_token
    intent: Update a patient's contact details (legacy path)
    question: How do I update a patient's phone number or email address using the older /api/v1 path?
  phrasing_ops: 12
  slug: truepill-patient-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Pharmacy Coverage API from Truepill — 2 operation(s) for pharmacy coverage.
  name: Truepill Pharmacy Coverage API
  phrasing_intents:
  - id: getV1Pharmacycoverage
    intent: Find the best pharmacy for a patient
    question: Which pharmacy is best for a patient in a given state?
  - id: getApiV1Pharmacycoverage
    intent: Find the best pharmacy location for coverage
    question: Which pharmacy location is the best match for a patient's insurance plan?
  phrasing_ops: 2
  slug: truepill-pharmacy-coverage-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Prescriber API from Truepill — 4 operation(s) for prescriber.
  name: Truepill Prescriber API
  phrasing_intents:
  - id: getV1PrescriberPrescriber_token
    intent: Get a prescriber by its v1 token
    question: How do I look up a prescriber using the v1 prescriber token?
  - id: getApiV1PrescriberPrescriber_token
    intent: Get a prescriber by its API v1 token
    question: Can I fetch a prescriber using the API v1 token?
  - id: postV1Prescriber
    intent: Create a prescriber (v1)
    question: How do I add a new prescriber to the Truepill system?
  - id: postApiV1Prescriber
    intent: Create a prescriber (API v1)
    question: Can I create a prescriber through the API v1 endpoint?
  phrasing_ops: 4
  slug: truepill-prescriber-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Prescription API from Truepill — 12 operation(s) for prescription.
  name: Truepill Prescription API
  phrasing_intents:
  - id: getV1PrescriptionToken
    intent: Get a prescription by token (v1)
    question: How do I look up a prescription's details in the v1 API using its token?
  - id: getApiV1PrescriptionToken
    intent: Get a prescription by token (api v1)
    question: Can I fetch a prescription by token through the /api/v1 path?
  - id: getV1PrescriptionPrescription_tokenEscript
    intent: Get eScript data for a prescription
    question: How do I get the eScript data for a prescription from its token?
  - id: getApiV1PrescriptionPrescription_tokenEscript
    intent: Get eScript data for a prescription (api v1)
    question: Can I pull eScript data for a prescription through the /api/v1 path?
  - id: getV1PrescriptionPrescription_tokenFillFill_numberClaims
    intent: Get claim info for a fill (v1)
    question: How do I see the claim rejection and reversal history for a fill in the v1 API?
  - id: getApiV1PrescriptionPrescription_tokenFillFill_numberClaims
    intent: Get claim info for a fill (api v1)
    question: Can I pull claim history for a fill through the /api/v1 path?
  - id: postV1PrescriptionDiscontinuePrescription_token
    intent: Discontinue a prescription (v1)
    question: How do I discontinue a prescription in the v1 API?
  - id: postV1PrescriptionPrescription_tokenTransfer_out
    intent: Transfer out a prescription (v1)
    question: How do I transfer a prescription out of the v1 API?
  phrasing_ops: 12
  slug: truepill-prescription-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Prescriptions API from Truepill — 2 operation(s) for prescriptions.
  name: Truepill Prescriptions API
  phrasing_intents:
  - id: postV1PrescriptionsPrescription_tokenExternal_transfer
    intent: Request an external transfer for a prescription (v1)
    question: How do I move a prescription to another pharmacy?
  - id: postApiV1PrescriptionsPrescription_tokenExternal_transfer
    intent: Request an external transfer for a prescription (legacy)
    question: How do I transfer a prescription using the legacy API endpoint?
  phrasing_ops: 2
  slug: truepill-prescriptions-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Prior Authorization API from Truepill — 2 operation(s) for prior authorization.
  name: Truepill Prior Authorization API
  phrasing_intents:
  - id: postV1Prior_authorization
    intent: Request prior authorization for a drug
    question: How do I get prior authorization for a medication before it's filled?
  - id: postApiV1Prior_authorization
    intent: Request prior authorization via the legacy endpoint
    question: Is there an older /api/v1 endpoint for prior authorization requests?
  phrasing_ops: 2
  slug: truepill-prior-authorization-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Same Day Delivery API from Truepill — 4 operation(s) for same day delivery.
  name: Truepill Same Day Delivery API
  phrasing_intents:
  - id: getV1Same_day_delivery
    intent: List same day delivery orders
    question: Which same day delivery orders have I placed?
  - id: postV1Same_day_delivery
    intent: Place a same day delivery order
    question: How do I get a prescription delivered the same day?
  - id: getApiV1Same_day_delivery
    intent: List same day delivery orders via the /api endpoint
    question: Can I list same day delivery orders using the /api/v1 path?
  - id: postApiV1Same_day_delivery
    intent: Place a same day delivery order via the /api endpoint
    question: Can I place a same day delivery order using the /api/v1 path?
  - id: getV1Same_day_deliveryId
    intent: Get a same day delivery order
    question: How do I look up one same day delivery order by ID?
  - id: getApiV1Same_day_deliveryId
    intent: Get a same day delivery order via the /api endpoint
    question: Can I fetch one same day delivery order using the /api/v1 path?
  phrasing_ops: 6
  slug: truepill-same-day-delivery-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Schedule API from Truepill — 1 operation(s) for schedule.
  name: Truepill Schedule API
  phrasing_intents:
  - id: getV0Schedule
    intent: Get provider appointment slots
    question: Which appointment slots are open for a provider in a state?
  phrasing_ops: 1
  slug: truepill-schedule-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Specialty Pharmacies API from Truepill — 2 operation(s) for specialty pharmacies.
  name: Truepill Specialty Pharmacies API
  phrasing_intents:
  - id: getV1Specialty_pharmacies
    intent: Find specialty pharmacies for a prescriber
    question: Which specialty pharmacies can fill a prescription for a prescriber's NPI?
  - id: getApiV1Specialty_pharmacies
    intent: Find specialty pharmacies via the /api/v1 path
    question: Is there an /api/v1 endpoint for specialty pharmacies?
  phrasing_ops: 2
  slug: truepill-specialty-pharmacies-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Transfer Request API from Truepill — 4 operation(s) for transfer request.
  name: Truepill Transfer Request API
  phrasing_intents:
  - id: getV1Transfer_request
    intent: List transfer requests (v1)
    question: Which transfer requests have I made to Truepill?
  - id: postV1Transfer_request
    intent: Request a prescription transfer (v1)
    question: How do I transfer a prescription from a third-party pharmacy to Truepill?
  - id: getApiV1Transfer_request
    intent: List transfer requests
    question: Which transfers have I requested to the Truepill ecosystem?
  - id: postApiV1Transfer_request
    intent: Request a prescription transfer (API v1)
    question: Can I request a prescription transfer through the API v1 path?
  - id: getV1Transfer_requestToken
    intent: Get a transfer by token (v1)
    question: How do I look up a transfer using its token on v1?
  - id: getApiV1Transfer_requestToken
    intent: Get one transfer request
    question: What is in a specific transfer I requested?
  phrasing_ops: 6
  slug: truepill-transfer-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Update Request API from Truepill — 2 operation(s) for update request.
  name: Truepill Update Request API
  phrasing_intents:
  - id: postV1Update_request
    intent: Update a fill request (v1)
    question: How do I correct a patient's shipping address on a fill request?
  - id: postApiV1Update_request
    intent: Update a fill request (legacy)
    question: Can I still update a fill request through the older /api/v1 path?
  phrasing_ops: 2
  slug: truepill-update-request-api
- baseURL: https://rxapi.fuzehealth.com/consults/v0
  baseurl_source: declared
  description: The Webhook Events API from Truepill — 4 operation(s) for webhook events.
  name: Truepill Webhook Events API
  phrasing_intents:
  - id: getV1Webhook_events
    intent: List all webhook events
    question: Which webhook events has Truepill sent?
  - id: getApiV1Webhook_events
    intent: List all webhook events (legacy path)
    question: Is there an older /api/v1 path for webhook events?
  - id: getV1Webhook_eventsWebhook_type
    intent: List NotifyRx webhook events (v1 path)
    question: How do I list NotifyRx webhook events using the /v1 path?
  - id: getApiV1Webhook_eventsWebhook_type
    intent: List webhook events by type for reprocessing
    question: Which NotifyRx events can I pull back to reprocess, filtered by webhook type?
  phrasing_ops: 4
  slug: truepill-webhook-events-api
artifact_total: 52
asyncapis:
- description: ''
  name: Truepill Webhooks
  slug: truepill-webhooks
collections:
- collection_type: open
  name: Truepill (FuzeRx) Insurance API
  slug: open-truepill-insurance-api
- collection_type: open
  name: Truepill (FuzeRx) Insurance Patients API
  slug: open-truepill-patients-api
- collection_type: open
  name: Truepill (FuzeRx) Insurance Prescriptions API
  slug: open-truepill-prescriptions-api
- collection_type: open
  name: Truepill (FuzeRx) Insurance Transfers API
  slug: open-truepill-transfers-api
- collection_type: open
  name: Truepill (FuzeRx) Insurance Webhooks API
  slug: open-truepill-webhooks-api
- collection_type: open
  name: Truepill (FuzeRx) API
  slug: open-truepill
common:
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-insurance-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-insurance-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-patients-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-patients-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-prescriptions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-prescriptions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-transfers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-transfers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-webhooks-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-webhooks-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-fulfillment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-fulfillment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/overlays/truepill-media-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truepill-media-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/truepill/capabilities/truepill-capability-edges.yml
  title: Truepill Business Capability Map
  type: CapabilityMap
  url: capabilities/truepill-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/truepill/agentic-access/truepill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truepill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truepill/security/truepill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truepill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truepill/authentication/truepill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truepill-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truepill
- group: company
  title: ''
  type: Website
  url: https://www.truepill.com
- group: docs
  title: ''
  type: Documentation
  url: https://rxdocs.fuzehealth.com
- group: commercial
  href: https://artifacts.apis.io/truepill/plans/truepill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truepill-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truepill/rate-limits/truepill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truepill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truepill/finops/truepill-finops.yml
  title: ''
  type: FinOps
  url: finops/truepill-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rx.fuzehealth.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://rxdocs.fuzehealth.com
- group: start
  title: ''
  type: GettingStarted
  url: https://rx.fuzehealth.com/api-docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://rx.fuzehealth.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truepill
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rx.fuzehealth.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rx.fuzehealth.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rx.fuzehealth.com
- group: auth
  title: ''
  type: Compliance
  url: https://rxdocs.fuzehealth.com/#hipaa-amp-security
- group: design
  href: https://artifacts.apis.io/truepill/lifecycle/truepill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truepill-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truepill/conventions/truepill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truepill-conventions.yml
- group: design
  href: https://artifacts.apis.io/truepill/conformance/truepill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truepill-conformance.yml
- group: design
  href: https://artifacts.apis.io/truepill/data-model/truepill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truepill-data-model.yml
- group: build
  href: https://artifacts.apis.io/truepill/packages/truepill-packages.yml
  title: ''
  type: Packages
  url: packages/truepill-packages.yml
- group: start
  href: https://artifacts.apis.io/truepill/sandbox/truepill-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/truepill-sandbox.yml
- group: design
  href: https://artifacts.apis.io/truepill/asyncapi/truepill-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truepill-webhooks.yml
- group: design
  href: https://artifacts.apis.io/truepill/errors/truepill-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truepill-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truepill/errors/truepill-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/truepill-error-codes.yml
- group: build
  href: https://artifacts.apis.io/truepill/errors/truepill-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/truepill-decline-codes.yml
- group: agent
  href: https://artifacts.apis.io/truepill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/truepill/llms/truepill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truepill-llms.txt
created: '2026-06-21'
description: Truepill is a pharmacy and healthcare-infrastructure company providing API-driven prescription fulfillment, pharmacy dispensing, insurance/copay adjudication, telehealth, and at-home diagnostics. Following LetsGetChecked's 2024 acquisition of Truepill, the combined company rebranded as Fuze Health in May 2025, and the developer platform now ships as FuzeRx. The REST API exposes JSON endpoints for patients, prescriptions, transfers, insurance/copay, and webhook events under https://rxapi.fuzehealth.com/v1.
finops:
- has_sources: true
  method: derived
  name: Truepill Finops
  primary_unit: ''
  service_category: ''
  slug: truepill-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truepill.png
layout: provider
modified: '2026-08-15'
name: Truepill
nav: Providers
network: true
overview: 'Truepill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Consults API, Diagnostics API, Scheduled Actions API, and 30 more. Tagged areas include Pharmacy, Healthcare, Prescription Fulfillment, Telehealth, and Diagnostics.


  The Truepill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Truepill''s developer surface includes authentication, documentation, API reference, getting-started guide, support, sandbox, and 32 more developer resources.'
plans:
- name: Truepill Plans Pricing
  plan_count: 1
  slug: truepill-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Truepill Rate Limits
  slug: truepill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Truepill API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 10
  slug: truepill-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.72
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 31.8
    contract_quality: 57.3
    developer_ergonomics: 63.4
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truepill/truepill-2026-08-17T082448.png
security:
- kind: authentication
  name: Truepill Authentication
  slug: truepill-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Truepill Domain Security
  slug: truepill-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: Consume and reconcile FuzeRx webhook events
  slug: truepill-consume-webhook-events
  url: https://artifacts.apis.io/truepill/skills/truepill-consume-webhook-events.md
- name: Determine a patient's copay and coverage (FuzeRx)
  slug: truepill-copay-and-coverage
  url: https://artifacts.apis.io/truepill/skills/truepill-copay-and-coverage.md
- name: Create a patient and submit a fill request (FuzeRx)
  slug: truepill-create-patient-and-fill
  url: https://artifacts.apis.io/truepill/skills/truepill-create-patient-and-fill.md
- name: Run a FuzeRx integration end-to-end in the sandbox
  slug: truepill-sandbox-simulation
  url: https://artifacts.apis.io/truepill/skills/truepill-sandbox-simulation.md
- name: Transfer a prescription into FuzeRx from another pharmacy
  slug: truepill-transfer-prescription-in
  url: https://artifacts.apis.io/truepill/skills/truepill-transfer-prescription-in.md
slug: truepill
tags:
- Pharmacy
- Healthcare
- Prescription Fulfillment
- Telehealth
- Diagnostics
- Insurance
- Copay Adjudication
- Prior Authorization
- Electronic Prescribing
- Pharmacy Transfers
- Webhook
- HIPAA
website: https://www.truepill.com
---
