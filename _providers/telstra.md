---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Telstra Agentic Access
  operation_count: 64
  slug: telstra-agentic-access
  summary_line: 64 operations · 34 acting
api_count: 13
apis:
- description: Send large scale mobile push notification campaigns to Android and iOS devices.
  name: Telstra Mobile Push Notifications API
  slug: telstra-mobile-push-notifications
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: contract
  description: Request for access token to make the API request
  name: Telstra Access Token Request API
  phrasing_intents:
  - id: authToken
    intent: Request an OAuth2 access token
    question: How do I get an access token for the Telstra Developer API?
  phrasing_ops: 1
  slug: telstra-access-token-request-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: Validate if the SIM of the end-user has been installed in a different device during a past period
  name: Telstra Check Device Swap API
  phrasing_intents:
  - id: checkDeviceSwap
    intent: Check when a phone number last changed devices
    question: When did the device swap last happen for a phone number?
  phrasing_ops: 1
  slug: telstra-check-device-swap-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/mobility/products-api/kyc/kyc-tenure/v0.2
  baseurl_source: contract
  description: The Check Subscriber Tenure API from Telstra — 1 operation(s) for check subscriber tenure.
  name: Telstra Check Subscriber Tenure API
  phrasing_intents:
  - id: checkTenure
    intent: Check a subscriber's tenure
    question: Has this mobile number been a Telstra customer since a given date?
  phrasing_ops: 1
  slug: telstra-check-subscriber-tenure-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/field-workforce-partners/v0
  baseurl_source: contract
  description: The Field Workforce Partners API Operations API from Telstra — 10 operation(s) for field workforce partners api operations.
  name: Telstra Field Workforce Partners API Operations API
  phrasing_intents:
  - id: Partner-Create
    intent: Create a partner record
    question: How do I create a new partner record in the WFM Partner Gateway?
  - id: Partner-Update
    intent: Update my partner record
    question: How do I update my partner record?
  - id: Partner-Retrieve
    intent: Get my partner record
    question: How do I look up my own partner record in the WFM Partner Gateway?
  - id: TaskList-Retrieve
    intent: List tasks assigned to me
    question: What tasks have been assigned to my partner?
  - id: ReferenceData-Retrieve
    intent: Get reference data for tasks
    question: What service offering codes can I choose from when updating a task?
  - id: Task-Update
    intent: Accept or complete a task
    question: How do I accept a task assigned to my partner?
  - id: Task-Retrieve
    intent: Get a task's details
    question: What customer and site details come with a task?
  - id: Appointment-QueryAvailableSlots
    intent: Find available appointment slots
    question: When are technicians available to visit a site?
  phrasing_ops: 14
  slug: telstra-field-workforce-partners-api-operations-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The free trial numbers API from Telstra — 1 operation(s) for free trial numbers.
  name: Telstra free trial numbers API
  phrasing_intents:
  - id: createTrialNumbers
    intent: Register free trial numbers
    question: How do I add more mobile numbers to my free trial?
  - id: getTrialNumbers
    intent: List my assigned free trial numbers
    question: Which mobile numbers can I message during my Telstra free trial?
  phrasing_ops: 2
  slug: telstra-free-trial-numbers-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The health check API from Telstra — 1 operation(s) for health check.
  name: Telstra health check API
  phrasing_intents:
  - id: healthCheck
    intent: Check the messaging service status
    question: Is the messaging service up right now?
  phrasing_ops: 1
  slug: telstra-health-check-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/mobility/products-api/kyc/kyc-match/v0.2
  baseurl_source: contract
  description: Operations to match a customer identity against the account data bound to their phone number.
  name: Telstra Match API
  phrasing_intents:
  - id: KYC_Match
    intent: Match a customer's identity against their phone number
    question: How do I verify a customer's identity against the phone number they gave me?
  phrasing_ops: 1
  slug: telstra-match-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The messages API from Telstra — 2 operation(s) for messages.
  name: Telstra Messages API
  phrasing_intents:
  - id: sendMessages
    intent: Send an SMS or MMS
    question: How do I send a text message to a mobile number?
  - id: getMessages
    intent: List sent and received messages
    question: Which SMS and MMS messages have been sent or received on my account in the last 30 days?
  - id: getMessageById
    intent: Get one sent or received message
    question: What is the content of a specific message I sent or received?
  - id: updateMessageById
    intent: Reschedule or edit a scheduled message
    question: Can I change the recipient or content of a message that is still scheduled to send?
  - id: deleteMessageById
    intent: Delete a scheduled message
    question: Can I cancel a message that hasn't been sent yet?
  - id: updateMessageTags
    intent: Update tags on a message
    question: Can I change the tags on a message after it has been delivered?
  phrasing_ops: 6
  slug: telstra-messages-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: contract
  description: Bandwidth/plan modification operations
  name: Telstra Modify API
  phrasing_intents:
  - id: modifyBandwidth
    intent: Change the bandwidth of an Internet Direct service
    question: How do I increase the bandwidth on my Internet Direct service?
  - id: modifyAdaptivefibreBandwidth
    intent: Change the bandwidth of an Adaptive Fibre service
    question: Can I upgrade my Adaptive Fibre service to 4 Gbps?
  - id: modifyAdaptiveBroadbandPlan
    intent: Change the plan of an Adaptive Broadband service
    question: How do I move my Adaptive Broadband service to a higher plan?
  phrasing_ops: 3
  slug: telstra-modify-api
- baseURL: https://www.telstra.com.au/business-enterprise/solutions/cloud-services/cloud-management/telstra-cloud-sight
  baseurl_source: contract
  description: The Our website API from Telstra — 1 operation(s) for our website.
  name: Telstra Our website API
  phrasing_intents:
  - id: getRoot
    intent: Visit the Cloud Sight website
    question: Where can I find demo videos and further information about Cloud Sight?
  phrasing_ops: 1
  slug: telstra-our-website-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/mobility/products-api
  baseurl_source: contract
  description: Retrieve the outage status for a specific subu`rb and state
  name: Telstra Outage Service API
  phrasing_intents:
  - id: getOutageV0Status
    intent: Check an outage for a suburb
    question: Is there a power outage in my suburb?
  phrasing_ops: 1
  slug: telstra-outage-service-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: API operation to verify a phone number received as input. It can be received either in plain text or hashed format.
  name: Telstra Phone Number Verify API
  phrasing_intents:
  - id: phoneNumberVerify
    intent: Verify a phone number matches the device
    question: Is the phone number on my device the same as the one I entered?
  phrasing_ops: 1
  slug: telstra-phone-number-verify-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: contract
  description: The Pricing API from Telstra — 1 operation(s) for pricing.
  name: Telstra Pricing API
  phrasing_intents:
  - id: listPricing
    intent: List product prices
    question: What does a particular product cost?
  phrasing_ops: 1
  slug: telstra-pricing-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The reports API from Telstra — 3 operation(s) for reports.
  name: Telstra Reports API
  phrasing_intents:
  - id: getReports
    intent: List recent reports
    question: Which reports has my account generated recently?
  - id: getReport
    intent: Get a report's download link
    question: Where do I download a report I requested?
  - id: messagesReport
    intent: Request a messages report
    question: How do I get a CSV of all my messages sent and received?
  phrasing_ops: 3
  slug: telstra-reports-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: Receive the last date in which the device of the end-user was swapped
  name: Telstra Retrieve Device Swap Date API
  phrasing_intents:
  - id: retrieveDeviceSwapDate
    intent: Get the last device swap date for a number
    question: When was the SIM last moved to a different phone for a number?
  phrasing_ops: 1
  slug: telstra-retrieve-device-swap-date-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The sender names API from Telstra — 1 operation(s) for sender names.
  name: Telstra sender names API
  phrasing_intents:
  - id: getSenderNames
    intent: List approved sender names
    question: Which sender names are approved for my account?
  phrasing_ops: 1
  slug: telstra-sender-names-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: contract
  description: Fetch status of requests
  name: Telstra Status API
  phrasing_intents:
  - id: fetchRequestStatus
    intent: Check the status of a submitted request
    question: Has my bandwidth modification request been accepted yet?
  phrasing_ops: 1
  slug: telstra-status-api
- baseURL: https://products.api.telstra.com/messaging/v3
  baseurl_source: declared
  description: The virtual numbers API from Telstra — 3 operation(s) for virtual numbers.
  name: Telstra virtual numbers API
  phrasing_intents:
  - id: assignNumber
    intent: Assign a virtual number
    question: How do I get a virtual number to send SMS from?
  - id: getNumbers
    intent: List my virtual numbers
    question: Which virtual numbers are assigned to my account?
  - id: getVirtualNumber
    intent: Get a virtual number's details
    question: What tags and callback URL are set on a virtual number?
  - id: updateNumber
    intent: Update a virtual number's tags or callback
    question: Can I change the reply callback URL on a virtual number?
  - id: deleteNumber
    intent: Remove a virtual number
    question: How do I stop using a virtual number I no longer need?
  - id: getRecipientOptouts
    intent: List numbers that opted out of a virtual number
    question: Which recipients have opted out of messages from my virtual number?
  phrasing_ops: 6
  slug: telstra-virtual-numbers-api
- baseURL: https://tapi.telstra.com/v2
  baseurl_source: declared
  description: Send, retrieve, and check status of MMS messages.
  name: Telstra MMS API
  phrasing_intents:
  - id: sendMms
    intent: Send an MMS with media
    question: How do I send a photo or video to a customer by MMS?
  - id: getMmsReplies
    intent: Read inbound MMS replies
    question: What MMS replies are waiting for my virtual number?
  - id: getMmsStatus
    intent: Check an MMS delivery status
    question: Has my MMS been delivered yet?
  phrasing_ops: 3
  slug: telstra-mms-api
- baseURL: https://tapi.telstra.com/v2
  baseurl_source: declared
  description: Create, retrieve, and delete dedicated number subscriptions.
  name: Telstra Provisioning API
  phrasing_intents:
  - id: createSubscription
    intent: Provision a virtual number subscription
    question: How do I get a dedicated virtual number for inbound replies?
  - id: getSubscription
    intent: Get my virtual number subscription
    question: Which dedicated virtual number is my application subscribed to?
  - id: deleteSubscription
    intent: Release my virtual number subscription
    question: How do I release my dedicated virtual number subscription?
  phrasing_ops: 3
  slug: telstra-provisioning-api
- baseURL: https://tapi.telstra.com/v2
  baseurl_source: declared
  description: Send, retrieve, and check status of SMS messages.
  name: Telstra SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send an SMS
    question: How do I send an SMS to a customer's phone number?
  - id: getSmsReplies
    intent: Read inbound SMS replies
    question: What inbound SMS replies are waiting for my virtual number?
  - id: getSmsStatus
    intent: Check an SMS delivery status
    question: Has the SMS I sent been delivered yet?
  phrasing_ops: 3
  slug: telstra-sms-api
- baseURL: https://tapi.telstra.com/v1
  baseurl_source: declared
  description: Mobile number verification operations.
  name: Telstra Verification API
  phrasing_intents:
  - id: verifyMobileNumber
    intent: Verify a Telstra mobile number
    question: How do I check that a user's phone number is on the Telstra network?
  phrasing_ops: 1
  slug: telstra-verification-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: declared
  description: The Authentication API from Telstra, for authentication.
  name: Telstra Authentication API
  phrasing_intents:
  - id: authToken
    intent: Get an OAuth2 token for the v2 API
    question: How do I get an OAuth2 access token for the v2 API?
  - id: generateToken
    intent: Get an OAuth2 token for the free-trial API
    question: How do I get an OAuth2 token for the free-trial API?
  phrasing_ops: 2
  slug: telstra-authentication-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: declared
  description: Request for access token to make the API request
  name: Telstra OIDC Access Token Request API
  phrasing_intents:
  - id: authToken
    intent: Request an OAuth2 access token
    question: How do I exchange an authorization code for an OAuth2 access token?
  phrasing_ops: 1
  slug: telstra-oidc-access-token-request-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: declared
  description: Request authorisation grant
  name: Telstra OIDC Authentication Request API
  phrasing_intents:
  - id: authCode
    intent: Get an authorization code for my app
    question: How do I get an OAuth authorization code for my application?
  - id: authReqId
    intent: Start a push-based login for an end user
    question: How do I start a push login for a customer on my app?
  phrasing_ops: 2
  slug: telstra-oidc-authentication-request-api
- baseURL: https://prod.okapi.ogw.evolve.okapi.telstra.com/connectivity/v0
  baseurl_source: declared
  description: Retrieve services
  name: Telstra Services API
  phrasing_intents:
  - id: listCustomerServices
    intent: List a customer's services
    question: Which services belong to a customer's account?
  - id: getServices
    intent: List services by device or account
    question: How do I find the service for a specific SIM by IMSI?
  - id: getService
    intent: Get one service by IMSI
    question: What plan and data allocation does a particular SIM have?
  phrasing_ops: 3
  slug: telstra-services-api
artifact_total: 107
collections:
- collection_type: postman
  name: Telstra Messaging Authentication API
  slug: postman-telstra-authentication-api
- collection_type: postman
  name: Telstra Messaging Authentication HealthCheck API
  slug: postman-telstra-healthcheck-api
- collection_type: postman
  name: Telstra Messaging Authentication MMS API
  slug: postman-telstra-mms-api
- collection_type: postman
  name: Telstra Messaging Authentication Provisioning API
  slug: postman-telstra-provisioning-api
- collection_type: postman
  name: Telstra Messaging Authentication SMS API
  slug: postman-telstra-sms-api
- collection_type: postman
  name: Telstra Messaging Authentication Verification API
  slug: postman-telstra-verification-api
- collection_type: open
  name: Telstra Messaging Authentication API
  slug: open-telstra-authentication-api
- collection_type: open
  name: Telstra Messaging Authentication HealthCheck API
  slug: open-telstra-healthcheck-api
- collection_type: open
  name: Telstra Messaging API
  slug: open-telstra-messaging-api
- collection_type: open
  name: Telstra Messaging Authentication MMS API
  slug: open-telstra-mms-api
- collection_type: open
  name: Telstra Mobile Number Verification API
  slug: open-telstra-mobile-number-verification-api
- collection_type: open
  name: Telstra Messaging Authentication Provisioning API
  slug: open-telstra-provisioning-api
- collection_type: open
  name: Telstra Messaging Authentication SMS API
  slug: open-telstra-sms-api
- collection_type: open
  name: Telstra Messaging Authentication Verification API
  slug: open-telstra-verification-api
common:
- group: auth
  href: https://artifacts.apis.io/telstra/well-known/telstra-tdev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telstra-tdev-security.txt
- group: other
  href: https://artifacts.apis.io/telstra/capabilities/telstra-capability-edges.yml
  title: Telstra Business Capability Map
  type: CapabilityMap
  url: capabilities/telstra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telstra/well-known/telstra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telstra-well-known.yml
- group: design
  href: https://artifacts.apis.io/telstra/rules/telstra-rules.yml
  title: ''
  type: Spectral
  url: rules/telstra-rules.yml
- group: design
  href: https://artifacts.apis.io/telstra/rules/telstra-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/telstra-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/telstra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telstra/data-model/telstra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telstra-data-model.yml
- group: design
  href: https://artifacts.apis.io/telstra/conventions/telstra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telstra-conventions.yml
- group: start
  href: https://artifacts.apis.io/telstra/sandbox/telstra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telstra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telstra/lifecycle/telstra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telstra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telstra/errors/telstra-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/telstra-error-codes.yml
- group: design
  href: https://artifacts.apis.io/telstra/errors/telstra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telstra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telstra/conformance/telstra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telstra-conformance.yml
- group: other
  href: https://artifacts.apis.io/telstra/overlays/telstra-bandwidth-and-plan-modification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telstra-bandwidth-and-plan-modification-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/telstra/hosts/telstra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telstra-hosts.yml
- group: build
  href: https://artifacts.apis.io/telstra/integrations/telstra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/telstra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/telstra/vendors/telstra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telstra-vendors.yml
- group: build
  href: https://artifacts.apis.io/telstra/packages/telstra-packages.yml
  title: ''
  type: Packages
  url: packages/telstra-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.telstra.com.au
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/telstra/overview
- group: agent
  href: https://artifacts.apis.io/telstra/agentic-access/telstra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telstra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telstra/security/telstra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telstra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telstra/authentication/telstra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telstra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telstra/scopes/telstra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telstra-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://dev.telstra.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.telstra.com/apis
- group: docs
  title: ''
  type: APIReference
  url: https://dev.telstra.com/apis/messaging-api/Endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.telstra.com/apis/messaging-api/Tutorials
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.telstra.com/apis/messaging-api/Pricing
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/20937769-0dca2b10-fdeb-4508-a655-843f8ad4de15?action=collection%2Fimport
- group: start
  title: ''
  type: Signup
  url: https://dev.telstra.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telstra
- group: operate
  title: ''
  type: StatusPage
  url: https://dev.telstra.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telstra.com.au/customer-terms/business-government
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telstra.com.au/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telstra
- group: company
  title: ''
  type: Blog
  url: https://dev.telstra.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.telstra.com.au/exchange/news
- group: operate
  title: ''
  type: Support
  url: https://dev.telstra.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.telstra.com.au/support
- group: build
  title: ''
  type: GitHub
  url: https://github.com/telstra
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/telstra/MessagingAPI-SDK-python
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/telstra/MessagingAPI-SDK-node
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/telstra/MessagingAPI-SDK-Java
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/telstra/MessagingAPI-SDK-dotnet
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/telstra/MessagingAPI-SDK-Go
- group: commercial
  title: Telstra Dev Documentation License
  type: License
  url: https://github.com/telstra/tdev-doc-license
- group: build
  title: Telstra Cat-1 Development Kit (Arduino)
  type: Tools
  url: https://github.com/telstra/Cat-1-Development-Kit
- group: build
  title: Telstra Cat-M1 Development Board (Arduino)
  type: Tools
  url: https://github.com/telstra/Cat-M1-Dev-Board
- group: commercial
  href: https://artifacts.apis.io/telstra/plans/telstra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telstra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/telstra/rate-limits/telstra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telstra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telstra/finops/telstra-finops.yml
  title: ''
  type: FinOps
  url: finops/telstra-finops.yml
- group: design
  href: https://artifacts.apis.io/telstra/rules/telstra-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/telstra-rules.yml
- group: design
  href: https://artifacts.apis.io/telstra/vocabulary/telstra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telstra-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/telstra/terms/telstra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telstra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telstra/privacy/telstra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telstra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telstra/eligibility/telstra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telstra-eligibility.yml
created: '2026-05-25T00:00:00.000Z'
description: Telstra is Australia's largest telecommunications and mobile network operator, providing fixed broadband, mobile voice and data, enterprise networking, and IoT connectivity across Australia and into Asia. Telstra exposes a developer programme at dev.telstra.com fronting carrier-grade Messaging (SMS / MMS) and Mobile Number Verification APIs, with official SDKs in Python, Node.js, Java, .NET, and Go, and Arduino libraries for the Telstra Cat-1 and Cat-M1 IoT development kits. The dev.telstra.com catalogue also lists SIM Swap, Device Swap, KYC Match, KYC Tenure, Mobile Push Notifications, Bandwidth and Plan Modification, IoT Connectivity Service and Telstra Cloud Sight APIs, with a public API status page. APIs are reached at tapi.telstra.com behind OAuth 2.0 client credentials with the NSMS or MNV scopes.
examples:
- key_count: 2
  name: Telstra Create Subscription Example
  slug: telstra-create-subscription-example
- key_count: 2
  name: Telstra Oauth Token Example
  slug: telstra-oauth-token-example
- key_count: 2
  name: Telstra Send Sms Example
  slug: telstra-send-sms-example
features:
- SMS messaging (single, multi-recipient) over the Telstra mobile network
- MMS messaging with multipart payloads (image, audio, video, SMIL, vCard)
- Inbound replies on Telstra-provisioned dedicated virtual numbers
- Delivery status notifications via push callbacks (notifyURL) and pull status endpoint
- Scheduled delivery and validity-period controls
- Priority message flag and per-message user reference
- OAuth 2.0 client credentials grant with NSMS scope (3599 second bearer tokens)
- Free Trial tier with Telstra-supplied trial numbers and whitelisted recipients
- Commercial Paid tier with negotiated per-message pricing and SLA
- International SMS reach beyond Australia
- Official SDKs in Python, Node.js, Java, .NET, and Go
- Service healthchecks for SMS and MMS surfaces
- Mobile Number Verification — silent MSISDN match on the Telstra data network (separate API)
- Arduino development kits for Cat-1 and Cat-M1 IoT modules on the Telstra network
finops:
- has_sources: true
  method: derived
  name: Telstra Finops
  primary_unit: ''
  service_category: ''
  slug: telstra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telstra.png
json_schemas:
- name: AFModifyBandwidthRequest
  property_count: 1
  slug: telstra-afmodify-bandwidth-request
- name: AppointmentSlotEnquiryRequest
  property_count: 2
  slug: telstra-appointment-slot-enquiry-request
- name: CheckDeviceSwapInfo
  property_count: 1
  slug: telstra-check-device-swap-info
- name: CheckSimSwapInfo
  property_count: 1
  slug: telstra-check-sim-swap-info
- name: CreateCheckDeviceSwap
  property_count: 2
  slug: telstra-create-check-device-swap
- name: CreateCheckSimSwap
  property_count: 2
  slug: telstra-create-check-sim-swap
- name: CreateDeviceSwapDate
  property_count: 1
  slug: telstra-create-device-swap-date
- name: CreateSimSwapDate
  property_count: 1
  slug: telstra-create-sim-swap-date
- name: DeviceSwapInfo
  property_count: 2
  slug: telstra-device-swap-info
- name: FetchStatusResponse
  property_count: 8
  slug: telstra-fetch-status-response
- name: GetPartnerSuccessResponse
  property_count: 6
  slug: telstra-get-partner-success-response
- name: GetServiceSimsResponse
  property_count: 2
  slug: telstra-get-service-sims-response
- name: KYC_MatchRequestBody
  property_count: 20
  slug: telstra-kyc-match-request-body
- name: KYC_MatchResponse
  property_count: 32
  slug: telstra-kyc-match-response
- name: ListPriceResponse
  property_count: 2
  slug: telstra-list-price-response
- name: Telstra Message
  property_count: 15
  slug: telstra-message
- name: ModifyBandwidthRequest
  property_count: 1
  slug: telstra-modify-bandwidth-request
- name: ModifyBandwidthResponse
  property_count: 7
  slug: telstra-modify-bandwidth-response
- name: NumberVerificationMatchResponse
  property_count: 1
  slug: telstra-number-verification-match-response
- name: NumberVerificationRequestBody
  property_count: 2
  slug: telstra-number-verification-request-body
- name: OAuthResponse
  property_count: 3
  slug: telstra-oauth-response
- name: OutageStatusResponse
  property_count: 7
  slug: telstra-outage-status-response
- name: RefernceDataSuccessResponse
  property_count: 9
  slug: telstra-refernce-data-success-response
- name: RetrieveTaskListSuccessResponse
  property_count: 9
  slug: telstra-retrieve-task-list-success-response
- name: ServiceSim
  property_count: 38
  slug: telstra-service-sim
- name: ServicesPage
  property_count: 6
  slug: telstra-services-page
- name: SimSwapInfo
  property_count: 1
  slug: telstra-sim-swap-info
- name: Telstra Subscription
  property_count: 5
  slug: telstra-subscription
- name: TaskRetrieveSuccessResponse
  property_count: 9
  slug: telstra-task-retrieve-success-response
- name: TenureInfo
  property_count: 2
  slug: telstra-tenure-info
- name: Tenure
  property_count: 2
  slug: telstra-tenure
- name: UpdateTaskInput
  property_count: 2
  slug: telstra-update-task-input
json_structures:
- name: Telstra Message Structure
  property_count: 0
  slug: telstra-message-structure
jsonld:
- class_count: 0
  name: Telstra Context
  property_count: 5
  slug: telstra-context
layout: provider
modified: '2026-10-20'
name: Telstra
nav: Providers
network: true
overview: 'Telstra publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Access Token Request API, Check Device Swap API, Check Subscriber Tenure API, and 24 more. Tagged areas include Telecommunications, Mobile, Messaging, SMS, and MMS.


  The Telstra catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Telstra''s developer surface includes sandbox, authentication, developer portal, documentation, API reference, getting-started guide, pricing, and 50 more developer resources.'
plans:
- name: Telstra Plans Pricing
  plan_count: 11
  slug: telstra-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Telstra Rate Limits
  slug: telstra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Telstra — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: telstra-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Telstra API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: telstra-rules
scopes:
- name: Telstra Scopes
  scope_count: 12
  slug: telstra-scopes
  summary_line: 12 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 20.4
      score: 40.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.18
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.0
    catalog_earned_first_party: 24.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 45.5
    contract_quality: 71.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.9
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 40.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/telstra/telstra-2026-06-20T195052.png
security:
- kind: authentication
  name: Telstra Authentication
  slug: telstra-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Telstra Domain Security
  slug: telstra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: book-a-field-appointment
  slug: telstra-book-a-field-appointment
  url: https://artifacts.apis.io/telstra/skills/telstra-book-a-field-appointment.md
- name: check-sim-and-device-swap-risk
  slug: telstra-check-sim-and-device-swap-risk
  url: https://artifacts.apis.io/telstra/skills/telstra-check-sim-and-device-swap-risk.md
- name: match-customer-identity
  slug: telstra-match-customer-identity
  url: https://artifacts.apis.io/telstra/skills/telstra-match-customer-identity.md
- name: modify-service-bandwidth
  slug: telstra-modify-service-bandwidth
  url: https://artifacts.apis.io/telstra/skills/telstra-modify-service-bandwidth.md
- name: send-an-sms-or-mms
  slug: telstra-send-an-sms-or-mms
  url: https://artifacts.apis.io/telstra/skills/telstra-send-an-sms-or-mms.md
- name: verify-a-mobile-number
  slug: telstra-verify-a-mobile-number
  url: https://artifacts.apis.io/telstra/skills/telstra-verify-a-mobile-number.md
slug: telstra
tags:
- Telecommunications
- Mobile
- Messaging
- SMS
- MMS
- Networks
- Australia
- Verification
website: https://www.telstra.com.au
---
