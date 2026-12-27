---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Bharti Airtel Agentic Access
  operation_count: 68
  slug: bharti-airtel-agentic-access
  summary_line: 68 operations · 35 acting
api_count: 5
apis:
- description: Airtel's original partner developer programme, launched in 2017 and now an unmaintained legacy portal (the site still carries a 2017 copyright). Its public documentation still describes real OAuth 2.0
  name: Airtel Smart API (legacy)
  slug: airtel-smart-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs shall allow user to generate Access Token and refresh Access Token to perform any action on CMP via the API gateway.
  name: Bharti Airtel Account Authorization API
  phrasing_intents:
  - id: generateAccessTokenUsingPOST
    intent: Generate an access token
    question: How do I get an access token to call the Airtel IoT APIs?
  - id: refreshAccessTokenUsingPOST
    intent: Refresh an access token
    question: How do I renew my access token before it expires?
  phrasing_ops: 2
  slug: bharti-airtel-account-authorization-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs fetch various details about a Billable Customer Account including Customer Profile, Plan details, User details and so on.
  name: Bharti Airtel Account Details API
  phrasing_intents:
  - id: fetchCustomerProfileUsingGET
    intent: Get a customer's onboarding profile
    question: What profile details were recorded when my IoT account was onboarded?
  - id: fetchCustomerStatsUsingGET
    intent: Get SIM inventory statistics
    question: How many SIMs are in my account, and what states are they in?
  - id: fetchCustomerPlansUsingGET_1
    intent: List plans on the customer account
    question: Which data plans are associated with my IoT account?
  phrasing_ops: 3
  slug: bharti-airtel-account-details-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: <strong>Call Detail Record (CDR)</strong> is the detailed record of the call, which contains various call details such as Time, Date, Duration, Caller_ID, Destination_Number, Status, recording URL, et
  name: Bharti Airtel IQ Sample CDR(Call Data Record) API
  phrasing_intents:
  - id: postSampleCdrUsingPOST
    intent: Post a sample call data record
    question: Can I send a sample CDR to test my inbound call integration with Airtel IQ?
  phrasing_ops: 1
  slug: bharti-airtel-airtel-iq-sample-cdr-call-data-record-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This API will help you to generate token from the client credentials shared upon subscription to location services. In case you have not yet subscribed to location service, email us to locate.support@
  name: Bharti Airtel Authorization API
  phrasing_intents:
  - id: getOrCreateOauthTokenUsingPOST_2
    intent: Get an access token for Airtel Locate
    question: How do I get an access token to call the Airtel Locate APIs?
  phrasing_ops: 1
  slug: bharti-airtel-authorization-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: These APIs can be used to send Bulk SMS in different ways as documented below
  name: Bharti Airtel Bulk SMS APIs API
  phrasing_intents:
  - id: sendSmsUsingPOST
    intent: Send multiple SMS requests at once
    question: How do I send many SMS messages in one request?
  - id: sendSmsViaCsvUsingPOST
    intent: Send SMS to many numbers without DLT details
    question: Can I send SMS to a long list of numbers without DLT template details?
  - id: sendSmsViaCsvUsingPOST_1
    intent: Send SMS from a CSV file
    question: How do I send SMS to a list of numbers uploaded in a CSV file?
  phrasing_ops: 3
  slug: bharti-airtel-bulk-sms-apis-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: To data usage on a specific SIM, this API will allow user to get total data allocation, available data, used data, device information & session information for the SIM.
  name: Bharti Airtel Device & Session Information API
  phrasing_intents:
  - id: fetchDeviceInfoUsingGET
    intent: Get device parameters for a SIM
    question: What IMEI and device model is a SIM currently reporting?
  - id: fetchDataUsageUsingGET
    intent: Get data usage for a SIM
    question: How much data has a specific SIM used and how much is left?
  - id: deviceDiagnoseRadiusUsingGET
    intent: Get AAA session attributes for a SIM
    question: Can I pull AAA session attributes for a SIM over a date range?
  - id: downloadDataUsagesUsingPOST
    intent: Download a bulk data usage file for a basket
    question: How do I download a bulk data usage file for a basket?
  phrasing_ops: 4
  slug: bharti-airtel-device-session-information-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: These APIs can be used to send a single SMS in a single request as documented below
  name: Bharti Airtel Individual SMS APIs API
  phrasing_intents:
  - id: sendSmsUsingGET
    intent: Send an SMS using a GET request
    question: How do I send a single SMS with a GET request?
  - id: sendSmsUsingPOST_2
    intent: Send an SMS using a POST request
    question: How do I send a single SMS with a POST request?
  phrasing_ops: 2
  slug: bharti-airtel-individual-sms-apis-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs fetch various details about Sim details, Basket details and so on in the account.
  name: Bharti Airtel Inventory Management API
  phrasing_intents:
  - id: fetchDownloadHistoryUsingGET
    intent: List files ready to download
    question: Which files have been processed for download on the SIM inventory portal?
  - id: downloadTemplateFileUsingGET
    intent: Download a processed SIM inventory file
    question: How do I download a SIM inventory file that is ready?
  - id: downloadSimInventoryOrderUsingGET
    intent: Download the SIM inventory file
    question: Can I export the SIM inventory for my billable account as an Excel file?
  - id: fetchCustomerBasketsUsingGET
    intent: List SIM baskets on a customer account
    question: Which SIM baskets exist on my customer account?
  - id: fetchCustomerSimsUsingGET
    intent: List SIMs in a basket
    question: What SIMs are in a particular basket?
  phrasing_ops: 5
  slug: bharti-airtel-inventory-management-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This API will allow user to fetch Job details for any operations being performed in that Billable account.
  name: Bharti Airtel Job Status API
  phrasing_intents:
  - id: fetchJobsUsingGET
    intent: List jobs initiated on CMP
    question: Which jobs have been initiated on my CMP account?
  - id: fetchOrdersUsingGET
    intent: List orders in a job
    question: What order IDs were created in a particular job?
  phrasing_ops: 2
  slug: bharti-airtel-job-status-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs to manage SIM KYC details.
  name: Bharti Airtel KYC Manager API
  phrasing_intents:
  - id: fetchSimKycDetailsListUsingGET
    intent: List SIM KYC compliance status
    question: Which of my SIMs are non-compliant with KYC?
  - id: updateSimKycDetailsUsingPOST
    intent: Update SIM KYC details
    question: How do I register a device and its custodian with Airtel for IoT SIM KYC?
  phrasing_ops: 2
  slug: bharti-airtel-kyc-manager-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This API will return location of MSISDN including Latitude and Longitude.
  name: Bharti Airtel Location API
  phrasing_intents:
  - id: getLocationUsingGET_3
    intent: Get a registered device's location
    question: How do I get the location of a device I registered with Airtel Locate?
  phrasing_ops: 1
  slug: bharti-airtel-location-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: These set of APIs allow lifecycle management of the Messaging Centre functionality
  name: Bharti Airtel Messaging Centre API
  phrasing_intents:
  - id: fetchSMSQuotaDetailsUsingGET
    intent: Check the SMS quota balance
    question: How many SMS messages are left on my IoT account?
  - id: fetchPurchaseHistoryUsingGET
    intent: List plan subscription history
    question: When did I subscribe to or unsubscribe from a plan?
  - id: fetchTemplatesUsingGET
    intent: List SMS templates
    question: Which SMS templates have I created for sending messages?
  - id: sendSMSUsingPOST
    intent: Send an SMS to M2M SIMs
    question: How do I send a text message to my IoT devices?
  - id: sendCustomSMSUsingPOST
    intent: Send a custom text or binary SMS
    question: Can I send a custom text message to my SIMs instead of using a template?
  - id: downloadBulkSMSTemplateUsingPOST
    intent: Download the batch SMS template
    question: Where do I get the Excel template to send a large number of SMS?
  - id: sendBatchSMSUsingPOST
    intent: Send an SMS to many SIMs in a batch
    question: How do I send an SMS to thousands of SIMs at once?
  - id: fetchMessageHistoryUsingGET
    intent: List incoming and outgoing SMS messages
    question: What messages have been sent to or received from my SIMs?
  phrasing_ops: 10
  slug: bharti-airtel-messaging-centre-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs allow customer initiate consent, fetch consent details, delete resource, fetch list of msisdn for consent was initiated and various other API to handle consumer msisdn's and their con
  name: Bharti Airtel Resource Consent API
  phrasing_intents:
  - id: findAllUsingGET_2
    intent: List MSISDNs registered for location tracking
    question: Which mobile numbers has my customer registered for location tracking?
  - id: initiateConsentUsingPOST_3
    intent: Initiate location consent for a number
    question: How do I get a customer's consent to track their mobile location?
  - id: searchUsingGET_2
    intent: Get tracking details for one MSISDN
    question: Is a particular number still being tracked and what is its consent status?
  - id: deleteResourceUsingDELETE_3
    intent: Remove a number from location tracking
    question: How do I stop tracking a mobile number?
  - id: patchResourceUsingPATCH_3
    intent: Rename or pause tracking for a number
    question: Can I change the alias name shown for a tracked number?
  - id: getConsentUsingGET_2
    intent: Get consent status and events for a number
    question: Has a customer consented to location tracking yet?
  phrasing_ops: 6
  slug: bharti-airtel-resource-consent-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This API shall allow user to change the state of SIMs.
  name: Bharti Airtel SIM LifeCycle API
  phrasing_intents:
  - id: activateTestSimsUsingPOST
    intent: Activate SIMs in test mode
    question: How do I put new SIMs into test mode before full activation?
  - id: activateSimFromTestUsingPOST
    intent: Activate test SIMs on a commercial plan
    question: How do I move a SIM from test mode onto the commercial plan?
  - id: changePlanUsingPOST
    intent: Change a SIM's bill plan
    question: How do I switch a SIM to a different bill plan?
  - id: activateSimsUsingPOST
    intent: Activate SIMs with the account plan
    question: How do I activate SIMs on the account's default plan?
  - id: swapSimUsingPOST
    intent: Swap a SIM card on a number
    question: How do I replace a faulty SIM card on a mobile number?
  - id: safeCustodyUsingPOST
    intent: Put SIMs in safe custody
    question: How do I voluntarily suspend SIMs for a while?
  - id: outOfSafeCustodyUsingPOST
    intent: Bring SIMs out of safe custody
    question: How do I reactivate SIMs that are in safe custody?
  - id: tempDisconnectionUsingPOST
    intent: Temporarily disconnect SIMs
    question: How do I temporarily disconnect SIMs for a few days?
  phrasing_ops: 9
  slug: bharti-airtel-sim-lifecycle-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This API shall allow user to change the state of SIMs.
  name: Bharti Airtel SIM LifeCycle Bulk API
  phrasing_intents:
  - id: downloadBulkOrderTemplateUsingPOST
    intent: Download a bulk SIM order template
    question: Where do I get the Excel template for bulk SIM operations?
  - id: bulkUploadUsingPOST
    intent: Upload a bulk SIM operations file
    question: How do I upload a bulk SIM operations file?
  phrasing_ops: 2
  slug: bharti-airtel-sim-lifecycle-bulk-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: These set of Tenant APIs allow customer to initiate consent, fetch consent details, delete consent, fetch list of msisdn for consent was initiated and various other API to handle tenant msisdn's and t
  name: Bharti Airtel Tenant API
  phrasing_intents:
  - id: getCustomerTenantsUsingGET_1
    intent: List tenants registered by a customer
    question: Which tenants has my customer registered for location tracking?
  - id: getAllConsentPurposeUsingGET_1
    intent: List consent purposes for location tracking
    question: What consent purposes can I use when asking a user for location tracking?
  - id: findAllUsingGET_3
    intent: List MSISDNs registered for location tracking
    question: Which mobile numbers have I registered for location tracking?
  - id: initiateConsentUsingPOST_4
    intent: Initiate location consent for a number
    question: How do I ask a user to allow location tracking for their number?
  - id: searchUsingGET_3
    intent: Look up a registered MSISDN
    question: What consent and tracking status does a specific number have?
  - id: deleteResourceUsingDELETE_4
    intent: Remove a number from location tracking
    question: How do I stop tracking a number I registered?
  - id: patchResourceUsingPATCH_4
    intent: Rename or pause tracking for a number
    question: Can I rename a tracked number or pause its tracking?
  - id: getConsentUsingGET_3
    intent: Get consent details for a number
    question: Has a user allowed location tracking on their number?
  phrasing_ops: 10
  slug: bharti-airtel-tenant-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: These set of APIs allow customer to validate a physical address against network fetched live location. To get access to these API's please email to locate.support@airtel.com
  name: Bharti Airtel Validation API
  phrasing_intents:
  - id: addressValidationUsingPOST_1
    intent: Check how far a device is from a given address
    question: How far is a device from a given address?
  phrasing_ops: 1
  slug: bharti-airtel-validation-api-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: This set of APIs to manage whitelisting numbers on Airtel IoT portal in Batch
  name: Bharti Airtel Whitelisting API
  phrasing_intents:
  - id: fetchSMSWhitelistedNumbersUsingGET
    intent: List SMS whitelisted numbers
    question: Which MSISDNs are on my SMS whitelist?
  - id: smsWhitelistedNumbersBatchUsingPOST
    intent: Whitelist SMS numbers in bulk
    question: How do I add several numbers to my SMS whitelist at once?
  - id: fetchVoiceWhitelistedNumbersUsingGET
    intent: List voice whitelisted numbers
    question: Which numbers are on my voice whitelist?
  phrasing_ops: 3
  slug: bharti-airtel-whitelisting-api
- baseURL: https://iqsms.airtel.in/api/v1
  baseurl_source: declared
  description: The Whitelisting APIs API from Bharti Airtel — 1 operation(s) for whitelisting apis.
  name: Bharti Airtel Whitelisting APIs API
  phrasing_intents:
  - id: updateVoiceWhitelistNumberUsingPOST
    intent: Update the voice whitelist numbers
    question: How do I add a number to the voice whitelist?
  phrasing_ops: 1
  slug: bharti-airtel-whitelisting-apis-api
artifact_total: 83
asyncapis:
- description: ''
  name: Bharti Airtel Webhooks
  slug: bharti-airtel-webhooks
collections:
- collection_type: open
  name: Airtel IoT
  slug: open-bharti-airtel-iot
- collection_type: open
  name: Airtel IQ API Documentation
  slug: open-bharti-airtel-iq-reporting
- collection_type: open
  name: Airtel IQ SMS Core APIs
  slug: open-bharti-airtel-iq-sms
- collection_type: open
  name: Locate API Catalog
  slug: open-bharti-airtel-locate
common:
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/llms/bharti-airtel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bharti-airtel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bharti-airtel/finops/bharti-airtel-finops.yml
  title: ''
  type: FinOps
  url: finops/bharti-airtel-finops.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/rules/bharti-airtel-rules.yml
  title: ''
  type: Spectral
  url: rules/bharti-airtel-rules.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/json-ld/bharti-airtel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bharti-airtel-context.jsonld
- group: design
  href: https://artifacts.apis.io/bharti-airtel/vocabulary/bharti-airtel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bharti-airtel-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/hosts/bharti-airtel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bharti-airtel-hosts.yml
- group: build
  href: https://artifacts.apis.io/bharti-airtel/integrations/bharti-airtel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bharti-airtel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/vendors/bharti-airtel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bharti-airtel-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bharti-airtel/plans/bharti-airtel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bharti-airtel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/capabilities/bharti-airtel-capability-edges.yml
  title: Bharti Airtel Business Capability Map
  type: CapabilityMap
  url: capabilities/bharti-airtel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/overlays/bharti-airtel-iq-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bharti-airtel-iq-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/overlays/bharti-airtel-iq-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bharti-airtel-iq-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/overlays/bharti-airtel-iot-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bharti-airtel-iot-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/overlays/bharti-airtel-locate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bharti-airtel-locate-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/agentic-access/bharti-airtel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bharti-airtel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bharti-airtel/security/bharti-airtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bharti-airtel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bharti-airtel/authentication/bharti-airtel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bharti-airtel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bharti-airtel/scopes/bharti-airtel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bharti-airtel-scopes.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/conventions/bharti-airtel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bharti-airtel-conventions.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/errors/bharti-airtel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bharti-airtel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/lifecycle/bharti-airtel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bharti-airtel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/conformance/bharti-airtel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bharti-airtel-conformance.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/data-model/bharti-airtel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bharti-airtel-data-model.yml
- group: start
  href: https://artifacts.apis.io/bharti-airtel/sandbox/bharti-airtel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bharti-airtel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bharti-airtel/asyncapi/bharti-airtel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bharti-airtel-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/mcp/bharti-airtel-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bharti-airtel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/well-known/bharti-airtel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bharti-airtel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/llms/bharti-airtel-apis-llms.txt
  title: API-surface llms.txt (generated companion)
  type: LLMsTxt
  url: llms/bharti-airtel-apis-llms.txt
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-send-compliant-sms.md
  title: Send a DLT-compliant SMS with Airtel IQ
  type: AgentSkill
  url: skills/bharti-airtel-send-compliant-sms.md
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-locate-device-with-consent.md
  title: Locate a device with subscriber consent using Airtel Locate
  type: AgentSkill
  url: skills/bharti-airtel-locate-device-with-consent.md
- group: agent
  href: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-manage-iot-sim-lifecycle.md
  title: Manage the Airtel IoT SIM lifecycle
  type: AgentSkill
  url: skills/bharti-airtel-manage-iot-sim-lifecycle.md
- group: docs
  title: ''
  type: Documentation
  url: https://www.airtel.in/business/b2b/airtel-iq/api-docs/sms/overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.airtel.in/business/b2b/airtel-iq/api-docs/sms/sms-utility
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airtel.in/business/b2b/airtel-iq/api-docs/voice/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.airtel.in/
- group: start
  title: ''
  type: SignUp
  url: https://www.airtel.in/business/b2b/airtel-ccp/dashboard/#/signup
- group: start
  title: ''
  type: Console
  url: https://www.airtel.in/business/b2b/airtel-ccp/dashboard/
- group: operate
  title: ''
  type: Support
  url: https://www.airtel.in/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.airtel.in/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airtel.in/business/b2b/cpaas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airtel.in/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airtel.in/mobile/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airtel-business/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/airtelindia/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC62RQR1TkP_945zTN6Jwecg
- group: other
  title: ''
  type: Email
  url: mailto:iqsalessupport@airtel.com
- group: commercial
  href: https://artifacts.apis.io/bharti-airtel/terms/bharti-airtel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bharti-airtel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/privacy/bharti-airtel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bharti-airtel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bharti-airtel/eligibility/bharti-airtel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bharti-airtel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bharti-airtel/ai-preferences/bharti-airtel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bharti-airtel-ai-preferences.yml
- group: company
  title: ''
  type: Website
  url: https://www.airtel.in/
created: '2026-07-25'
description: 'Bharti Airtel Limited is an Indian multinational telecommunications operator headquartered in New Delhi, and one of the two dominant mobile network operators in its home market of India alongside Reliance Jio. It runs mobile (2G/4G/5G), fixed broadband, DTH television, enterprise connectivity, data centre (Nxtra) and payments-bank businesses across India, South Asia and — through the separately listed Airtel Africa — fourteen African countries. In the telecom value chain Airtel is an access-network owner: it holds the spectrum, the SIM estate, the subscriber identity and the network signalling that the rest of the industry resells. Its API posture is split in two, and the split is the whole story. The connectivity-product side is genuinely API-native and publicly documented: Airtel IQ, the operator''s CPaaS suite, publishes open Swagger for its SMS and CDR reporting APIs and offers a self-serve trial account, while the Airtel IoT and Airtel Locate developer portals publish
  complete OpenAPI 3.0 catalogues (43 and 19 operations) as Redoc pages that need no login. The network-API side — the CAMARA and GSMA Open Gateway surface that defines this sector — is the opposite: Airtel is a GSMA Open Gateway signatory, a founding operator shareholder in Aduna (the Ericsson-led network-API joint venture), and has commercially launched a CAMARA SIM Swap API to Indian banks through a federated Jio/Vi/Airtel channel, yet it publishes no CAMARA endpoint, no CAMARA specification, no CIBA authorization surface and no network-API developer portal of its own. Developers reach Airtel''s network capabilities only through aggregators — Aduna, and Nokia''s Network as Code platform — never directly. Its own "Airtel API Marketplace" at developers.airtel.in is a login wall, and its original 2017 Smart API partner programme at openapi.airtel.in/smartapi survives as an unmaintained legacy portal.'
finops:
- has_sources: true
  method: derived
  name: Bharti Airtel Finops
  primary_unit: ''
  service_category: ''
  slug: bharti-airtel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessTokenRequest
  property_count: 3
  slug: bharti-airtel-access-token-request
- name: AddressValidationResponseDto
  property_count: 7
  slug: bharti-airtel-address-validation-response-dto
- name: AsyncCorrelationId
  property_count: 1
  slug: bharti-airtel-async-correlation-id
- name: BasketDO
  property_count: 1
  slug: bharti-airtel-basket-do
- name: Baskets
  property_count: 10
  slug: bharti-airtel-baskets
- name: BulkSms
  property_count: 12
  slug: bharti-airtel-bulk-sms
- name: CMRequest
  property_count: 7
  slug: bharti-airtel-cmrequest
- name: ConsentRequest
  property_count: 3
  slug: bharti-airtel-consent-request
- name: ConsentResponse
  property_count: 7
  slug: bharti-airtel-consent-response
- name: CustomerDetailsVO
  property_count: 76
  slug: bharti-airtel-customer-details-vo
- name: CustomerPlanResponseVO
  property_count: 2
  slug: bharti-airtel-customer-plan-response-vo
- name: CustomerStats
  property_count: 11
  slug: bharti-airtel-customer-stats
- name: CustomerTenantResponseDto
  property_count: 7
  slug: bharti-airtel-customer-tenant-response-dto
- name: DataUsageResponseVO
  property_count: 13
  slug: bharti-airtel-data-usage-response-vo
- name: DeviceIMEIResponseVO
  property_count: 12
  slug: bharti-airtel-device-imeiresponse-vo
- name: DeviceRadiusResponseVO
  property_count: 4
  slug: bharti-airtel-device-radius-response-vo
- name: DownloadHistoriesVo
  property_count: 2
  slug: bharti-airtel-download-histories-vo
- name: DownloadHistoryVO
  property_count: 9
  slug: bharti-airtel-download-history-vo
- name: DownloadSmsTemplateVO
  property_count: 9
  slug: bharti-airtel-download-sms-template-vo
- name: DownloadTemplate
  property_count: 2
  slug: bharti-airtel-download-template
- name: GenerateOrder
  property_count: 1
  slug: bharti-airtel-generate-order
- name: GenerateOrderWithPlan
  property_count: 1
  slug: bharti-airtel-generate-order-with-plan
- name: GeneratedTempDisconnectOrder
  property_count: 2
  slug: bharti-airtel-generated-temp-disconnect-order
- name: JobVO
  property_count: 15
  slug: bharti-airtel-job-vo
- name: Jobs
  property_count: 2
  slug: bharti-airtel-jobs
- name: LocationResponse
  property_count: 4
  slug: bharti-airtel-location-response
- name: OauthAccessToken
  property_count: 3
  slug: bharti-airtel-oauth-access-token
- name: Orders
  property_count: 2
  slug: bharti-airtel-orders
- name: PlanDetailsVO
  property_count: 4
  slug: bharti-airtel-plan-details-vo
- name: ResourceResponseDto
  property_count: 7
  slug: bharti-airtel-resource-response-dto
- name: SampleRequest
  property_count: 45
  slug: bharti-airtel-sample-request
- name: SampleResponse
  property_count: 2
  slug: bharti-airtel-sample-response
- name: SendSmsResponseVO
  property_count: 11
  slug: bharti-airtel-send-sms-response-vo
- name: SimKycDetailsWOPlan
  property_count: 2
  slug: bharti-airtel-sim-kyc-details-woplan
- name: SimKycDo
  property_count: 13
  slug: bharti-airtel-sim-kyc-do
- name: Sims
  property_count: 2
  slug: bharti-airtel-sims
- name: SingleSmsRequestVO
  property_count: 11
  slug: bharti-airtel-single-sms-request-vo
- name: SmsTemplateView
  property_count: 2
  slug: bharti-airtel-sms-template-view
- name: SmsWhitelistBatchDO
  property_count: 1
  slug: bharti-airtel-sms-whitelist-batch-do
- name: SMSQuotaVO
  property_count: 4
  slug: bharti-airtel-smsquota-vo
- name: SMSWTLResponse
  property_count: 2
  slug: bharti-airtel-smswtlresponse
- name: SwapSim
  property_count: 2
  slug: bharti-airtel-swap-sim
- name: TenantConsentRequest
  property_count: 4
  slug: bharti-airtel-tenant-consent-request
- name: UpdateSimKycResponseVo
  property_count: 1
  slug: bharti-airtel-update-sim-kyc-response-vo
- name: WhitelistNumberDO
  property_count: 9
  slug: bharti-airtel-whitelist-number-do
- name: WhitelistResponse
  property_count: 2
  slug: bharti-airtel-whitelist-response
jsonld:
- class_count: 91
  name: Bharti Airtel Context
  property_count: 483
  slug: bharti-airtel-context
layout: provider
modified: '2026-09-16'
name: Bharti Airtel
nav: Providers
network: true
overview: 'Bharti Airtel publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account Authorization API, Account Details API, IQ Sample CDR(Call Data Record) API, and 17 more. Tagged areas include Telecommunications, India, Mobile Network Operator, Network APIs, and CAMARA.


  The Bharti Airtel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bharti Airtel''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, signup flow, developer console, and 45 more developer resources.'
plans:
- name: Bharti Airtel Plans Pricing
  plan_count: 0
  slug: bharti-airtel-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Bharti Airtel API Rules
  rule_count: 53
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 11
  slug: bharti-airtel-rules
scopes:
- name: Bharti Airtel Scopes
  scope_count: 4
  slug: bharti-airtel-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode/implicit
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.78
  coverage:
    artifact_dirs: 44
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 59.8
    discoverability: 69.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bharti-airtel/bharti-airtel-2026-08-07T162406.png
security:
- kind: authentication
  name: Bharti Airtel Authentication
  slug: bharti-airtel-authentication
  summary_line: http-basic/oauth2 · 4 schemes
- kind: domain-security
  name: Bharti Airtel Domain Security
  slug: bharti-airtel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bharti Airtel Vulnerability Disclosure
  slug: bharti-airtel-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 3
skills:
- name: locate-a-device-with-subscriber-consent-using-airtel-locate
  slug: bharti-airtel-locate-device-with-consent
  url: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-locate-device-with-consent.md
- name: manage-the-airtel-iot-sim-lifecycle
  slug: bharti-airtel-manage-iot-sim-lifecycle
  url: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-manage-iot-sim-lifecycle.md
- name: send-a-dlt-compliant-sms-with-airtel-iq
  slug: bharti-airtel-send-compliant-sms
  url: https://artifacts.apis.io/bharti-airtel/skills/bharti-airtel-send-compliant-sms.md
slug: bharti-airtel
tags:
- Telecommunications
- India
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- SIM Swap
- CPaaS
- Messaging
- SMS
- RCS
- Voice
- IoT
- M2M
- Device Location
- Broadband
- 5G
- Identity Verification
- Carrier Billing
- Consent Management
- Machine-to-Machine
website: https://www.airtel.in/
---
