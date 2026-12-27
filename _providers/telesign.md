---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Telesign Agentic Access
  operation_count: 77
  slug: telesign-agentic-access
  summary_line: 77 operations · 49 acting
api_count: 28
apis:
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: Use this API to programmatically manage your Telesign accounts and their configurations.
  name: Telesign Accounts API
  phrasing_intents:
  - id: cloneAccount
    intent: Clone an account
    question: How do I create a new account by cloning an existing one?
  phrasing_ops: 1
  slug: accounts-api
- baseURL: https://deact-api.telesign.com
  baseurl_source: declared
  description: 'Encoding: Accepts only UTF-8 encoded unicode characters as inputs. The Deactivated Numbers API can be used to get lists of deactivated numbers. These can be used to ensure you don''t send SMS messages '
  name: Telesign Deactivated Numbers API
  phrasing_intents:
  - id: getDeactNumFileList
    intent: List deactivated number files
    question: Which files of deactivated phone numbers are available to download?
  - id: getDeactNumFile
    intent: Download a deactivated number file
    question: How do I download a file of deactivated phone numbers?
  phrasing_ops: 2
  slug: deactivated-numbers-api
- baseURL: https://detect.telesign.com
  baseurl_source: declared
  description: 'Email Intelligence API (1 operations): Email Intelligence - Submit an email address to evaluate.'
  name: Telesign Email Intelligence API
  phrasing_intents:
  - id: submitEmailAddressForEmailIntelligence
    intent: Score an email address for fraud risk
    question: Is this email address likely to be fraudulent?
  phrasing_ops: 1
  slug: email-intelligence-api
- baseURL: https://us-east-1.di-hub.telesign.com
  baseurl_source: declared
  description: The Flow Builder solution is designed to streamline the creation, execution, and management of transactional flows. By leveraging business rules and data from both internal and external sources, the F
  name: Telesign Flow Builder API
  phrasing_intents:
  - id: initializeTransactionalFlow
    intent: Start a transactional flow
    question: How do I kick off a transactional flow in Flow Builder?
  phrasing_ops: 1
  slug: flow-builder-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The API Keys API from Telesign — 2 operation(s) for api keys.
  name: Telesign API Keys API
  phrasing_intents:
  - id: listRestAPIKeys
    intent: List REST API keys
    question: Which REST API keys exist on my account?
  - id: post-accounts-account_id-keys-rest
    intent: Create a REST API key
    question: How do I generate a new REST API key for my account?
  - id: get-accounts-account_id-keys-rest-key_id
    intent: Get a REST API key
    question: What are the details of one REST API key?
  - id: delete-accounts-account_id-keys-rest-key_id
    intent: Remove a REST API key
    question: How do I revoke a REST API key immediately?
  - id: patch-accounts-account_id-keys-rest-key_id
    intent: Set or change a REST API key's expiration
    question: Can I change when an existing REST API key expires?
  phrasing_ops: 5
  slug: telesign-api-keys-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Bulk SMS API from Telesign — 1 operation(s) for bulk sms.
  name: Telesign Bulk SMS API
  phrasing_intents:
  - id: sendBulkSMS
    intent: Send the same SMS to many recipients
    question: How do I send the same text message to a list of phone numbers at once?
  phrasing_ops: 1
  slug: telesign-bulk-sms-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Bulk SMS Callbacks API from Telesign — 1 operation(s) for bulk sms callbacks.
  name: Telesign Bulk SMS Callbacks API
  phrasing_intents:
  - id: bulkSMSCallbacks
    intent: Receive bulk SMS delivery callbacks
    question: How does my server receive delivery receipts for bulk SMS?
  phrasing_ops: 1
  slug: telesign-bulk-sms-callbacks-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Calls API from Telesign — 1 operation(s) for calls.
  name: Telesign Calls API
  phrasing_intents:
  - id: sendVoiceVerifyCode
    intent: Send a one-time passcode by phone call
    question: How do I send a one-time passcode to a user's phone over a call?
  phrasing_ops: 1
  slug: telesign-calls-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Completions API from Telesign — 1 operation(s) for completions.
  name: Telesign Completions API
  phrasing_intents:
  - id: reportSMSVerifyCompletion
    intent: Report completion of an SMS verification
    question: How do I tell Telesign I've finished verifying a user with SMS Verify?
  phrasing_ops: 1
  slug: telesign-completions-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Delivery Reports API from Telesign — 2 operation(s) for delivery reports.
  name: Telesign Delivery Reports API
  phrasing_intents:
  - id: SMSVerifyCallbacks
    intent: Receive SMS Verify delivery reports
    question: How do I get delivery reports back from the SMS Verify API?
  - id: unifiedVerifyCallbacks
    intent: Receive Verify API delivery reports by POST
    question: Can I receive delivery reports for Verify API callbacks posted to my endpoint?
  phrasing_ops: 2
  slug: telesign-delivery-reports-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Email Intelligence Extended Response API from Telesign — 1 operation(s) for email intelligence extended response.
  name: Telesign Email Intelligence Extended Response API
  phrasing_intents:
  - id: submitEmailAddressForEmailIntelligenceExtendedResponse
    intent: Evaluate an email address for risk
    question: Is this email address likely to be a fraud risk?
  phrasing_ops: 1
  slug: telesign-email-intelligence-extended-response-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Finalize API from Telesign — 4 operation(s) for finalize.
  name: Telesign Finalize API
  phrasing_intents:
  - id: endAppVerifyCall
    intent: End an app verification call
    question: How do I end a silent verification call that never hung up on the handset?
  - id: reportAppVerifyCallerID
    intent: Report an unrecognized caller ID
    question: The silent verification call came in with a caller ID I don't recognize, how do I report it?
  - id: reportAppVerifyTimeout
    intent: Report a silent verification timeout
    question: The silent verification call never reached the handset, how do I report the timeout?
  - id: getSilentVerifyStatus
    intent: Get silent verification final status
    question: What is the final status of a silent verification after the carrier response?
  phrasing_ops: 4
  slug: telesign-finalize-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Initiate API from Telesign — 2 operation(s) for initiate.
  name: Telesign Initiate API
  phrasing_intents:
  - id: sendAppVerifyCode
    intent: Call a user's phone with a verification code
    question: How do I call a user's phone and play a verification code over the line?
  - id: createSilentVerifyRequest
    intent: Start silent phone number verification
    question: How do I silently verify a user's phone number without calling them?
  phrasing_ops: 2
  slug: telesign-initiate-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Intelligence API from Telesign — 2 operation(s) for intelligence.
  name: Telesign Intelligence API
  phrasing_intents:
  - id: submitPhoneNumberForIntelligence
    intent: Score a phone number for risk (deprecated)
    question: How do I get a risk score for a phone number with the deprecated on-prem Intelligence API?
  - id: submitPhoneNumberForIntelligenceCloud
    intent: Score a phone number for risk (Intelligence Cloud)
    question: How do I get a risk recommendation for a phone number with the Intelligence Cloud API?
  phrasing_ops: 2
  slug: telesign-intelligence-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Messages API from Telesign — 1 operation(s) for messages.
  name: Telesign Messages API
  phrasing_intents:
  - id: sendSMSVerifyCode
    intent: Send an SMS verification code
    question: How do I send a one-time code to a user's phone for login verification?
  phrasing_ops: 1
  slug: telesign-messages-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Messaging API from Telesign — 4 operation(s) for messaging.
  name: Telesign Messaging API
  phrasing_intents:
  - id: sendAdvancedMessage
    intent: Send a message with advanced features
    question: How do I send a one-time password to a user's phone with backup channels?
  - id: checkPhoneNumberChannelCapability
    intent: Check a phone number's channel capability
    question: Can a given phone number receive SMS messages?
  - id: checkPhoneNumberRBMCapability
    intent: Check if a number can receive RCS messages
    question: Can this phone number receive Rich Business Messages from my agent?
  - id: getMessagingStatus
    intent: Get the status of a messaging transaction
    question: Has my verification code been delivered?
  phrasing_ops: 4
  slug: telesign-messaging-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Messaging Callbacks API from Telesign — 6 operation(s) for messaging callbacks.
  name: Telesign Messaging Callbacks API
  phrasing_intents:
  - id: EmailCallbacks
    intent: Receive inbound email replies
    question: How do I capture replies from end users who sent an email to my short code?
  - id: MMSCallbacks
    intent: Receive inbound MMS callbacks
    question: What does the Mobile Originated MMS callback deliver?
  - id: RCSCallbacks
    intent: Receive inbound RCS replies
    question: How do I capture replies from end users who sent an RCS message to my short code?
  - id: MsgSMSCallbacks
    intent: Receive inbound SMS callbacks
    question: How do I capture inbound text messages from users?
  - id: ViberCallbacks
    intent: Receive inbound Viber replies
    question: How do I capture replies from end users who sent a Viber message to my short code?
  - id: WhatsAppCallbacks
    intent: Receive inbound WhatsApp callbacks
    question: How do I get inbound WhatsApp messages from users?
  phrasing_ops: 6
  slug: telesign-messaging-callbacks-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Number Masking API from Telesign — 2 operation(s) for number masking.
  name: Telesign Number Masking API
  phrasing_intents:
  - id: createMaskedSMSSession
    intent: Create an SMS-only masked session
    question: How do I set up anonymous SMS messaging between two users?
  - id: createMaskedVoiceSMSSession
    intent: Create a SMS-and-voice masked session
    question: How do I create a masked session that supports both SMS and voice?
  phrasing_ops: 2
  slug: telesign-number-masking-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The One-time passcodes API from Telesign — 1 operation(s) for one-time passcodes.
  name: Telesign One-time passcodes API
  phrasing_intents:
  - id: sendSmartVerifyCode
    intent: Send a smart one-time passcode
    question: Should the one-time passcode go by SMS or by voice?
  phrasing_ops: 1
  slug: telesign-one-time-passcodes-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Phone ID API from Telesign — 3 operation(s) for phone id.
  name: Telesign Phone ID API
  phrasing_intents:
  - id: submitPhoneNumberForIdentity
    intent: Look up a phone number's carrier and location
    question: How do I find out which carrier a phone number belongs to?
  - id: submitPhoneNumberForLiveStatus
    intent: Check a phone number's active status
    question: Is this phone number still active or disconnected?
  - id: submitPhoneNumberForIdentityAlt
    intent: Look up a phone number's carrier and location (POST body)
    question: Can I send the phone number in the request body instead of the path?
  phrasing_ops: 3
  slug: telesign-phone-id-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Phone ID Contact API from Telesign — 1 operation(s) for phone id contact.
  name: Telesign Phone ID Contact API
  phrasing_intents:
  - id: getContactDetailsForPhoneNumber
    intent: Get contact details for a phone number
    question: Who is the subscriber behind a phone number?
  phrasing_ops: 1
  slug: telesign-phone-id-contact-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Phone ID Number Deactivation API from Telesign — 1 operation(s) for phone id number deactivation.
  name: Telesign Phone ID Number Deactivation API
  phrasing_intents:
  - id: getPhoneNumberDeactStatus
    intent: Check whether a phone number was deactivated
    question: Has a phone number been disconnected, and by which carrier?
  phrasing_ops: 1
  slug: telesign-phone-id-number-deactivation-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Protect API Authentication API from Telesign — 1 operation(s) for protect api authentication.
  name: Telesign Protect API Authentication API
  phrasing_intents:
  - id: initiateAuthentication
    intent: Generate an access token for Protect Platform
    question: How do I get an access token to call Protect Platform services?
  phrasing_ops: 1
  slug: telesign-protect-api-authentication-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Recordings API from Telesign — 2 operation(s) for recordings.
  name: Telesign Recordings API
  phrasing_intents:
  - id: getRecordingsListByDateRange
    intent: List call recordings by date range
    question: Can I pull all call recordings made between two dates?
  - id: getRecordingsListByCallID
    intent: List recordings for a call
    question: Where do I get the audio recordings for one call?
  - id: deleteRecordings
    intent: Delete a call's recordings and transcripts
    question: Can I delete all recordings and transcripts for a call?
  phrasing_ops: 3
  slug: telesign-recordings-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The SMS API from Telesign — 3 operation(s) for sms.
  name: Telesign SMS API
  phrasing_intents:
  - id: sendSMS
    intent: Send a text message to a phone number
    question: How do I send a one-time password to a user's phone?
  - id: getSMSStatus
    intent: Check the delivery status of an SMS
    question: Has the text message I sent been delivered?
  - id: reportSMSCompletion
    intent: Report that a user received an SMS
    question: How do I tell Telesign the user actually received the text?
  phrasing_ops: 3
  slug: telesign-sms-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The SMS Callbacks API from Telesign — 1 operation(s) for sms callbacks.
  name: Telesign SMS Callbacks API
  phrasing_intents:
  - id: SMSDeliveryReports
    intent: Receive SMS delivery reports
    question: How does Telesign notify me when an SMS is delivered?
  phrasing_ops: 1
  slug: telesign-sms-callbacks-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Templates API from Telesign — 2 operation(s) for templates.
  name: Telesign Templates API
  phrasing_intents:
  - id: getAllMsgTemplates
    intent: List messaging templates
    question: What messaging templates are available for my omnichannel account?
  - id: createMsgTemplate
    intent: Create a messaging template
    question: How do I save a reusable message template for SMS or email?
  - id: getMsgTemplate
    intent: Get a messaging template
    question: What does a specific SMS template contain?
  - id: deleteMsgTemplate
    intent: Delete a messaging template
    question: How do I remove a message template I no longer use?
  phrasing_ops: 4
  slug: telesign-templates-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Templates Callbacks API from Telesign — 1 operation(s) for templates callbacks.
  name: Telesign Templates Callbacks API
  phrasing_intents:
  - id: templatesCallbacks
    intent: Receive template management callbacks
    question: How does Telesign notify me when a message template is created?
  phrasing_ops: 1
  slug: telesign-templates-callbacks-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Transaction Status API from Telesign — 2 operation(s) for transaction status.
  name: Telesign Transaction Status API
  phrasing_intents:
  - id: getAppVerifyStatus
    intent: Check an App Verify voice call status
    question: Has the App Verify voice call I started been answered?
  - id: getSMSVerifyStatus
    intent: Check an SMS Verify status
    question: Did the SMS verification code I sent reach the user?
  phrasing_ops: 2
  slug: telesign-transaction-status-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Verification Process API from Telesign — 3 operation(s) for verification process.
  name: Telesign Verification Process API
  phrasing_intents:
  - id: createVerificationProcess
    intent: Start a phone verification process
    question: How do I send a one-time passcode to a user's phone for verification?
  - id: getVerificationProcess
    intent: Get a verification process
    question: What is the current state of a verification process I started?
  - id: updateVerificationProcess
    intent: Finalize a verification process
    question: How do I mark a verification as complete after the user enters their OTP?
  phrasing_ops: 3
  slug: telesign-verification-process-api
- baseURL: https://accounts.telesign.com
  baseurl_source: declared
  description: The Voice API from Telesign — 1 operation(s) for voice.
  name: Telesign Voice API
  phrasing_intents:
  - id: sendVoiceAction
    intent: Send a voice action
    question: How do I send a voice action to a customer over Telesign Voice?
  phrasing_ops: 1
  slug: telesign-voice-api
artifact_total: 104
asyncapis:
- description: ''
  name: Telesign Webhooks
  slug: telesign-webhooks
common:
- group: other
  href: https://artifacts.apis.io/telesign/capabilities/telesign-capability-edges.yml
  title: Telesign Business Capability Map
  type: CapabilityMap
  url: capabilities/telesign-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/telesign/asyncapi/telesign-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telesign-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/telesign/finops/telesign-finops.yml
  title: ''
  type: FinOps
  url: finops/telesign-finops.yml
- group: operate
  href: https://artifacts.apis.io/telesign/rate-limits/telesign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telesign-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telesign/plans/telesign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telesign-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/telesign/rules/telesign-rules.yml
  title: ''
  type: Spectral
  url: rules/telesign-rules.yml
- group: design
  href: https://artifacts.apis.io/telesign/rules/telesign-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/telesign-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/telesign/json-ld/telesign-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telesign-context.jsonld
- group: design
  href: https://artifacts.apis.io/telesign/vocabulary/telesign-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telesign-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/telesign/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telesign/data-model/telesign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telesign-data-model.yml
- group: operate
  href: https://artifacts.apis.io/telesign/changelog/telesign-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/telesign-changelog.yml
- group: design
  href: https://artifacts.apis.io/telesign/conventions/telesign-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telesign-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.telesign.com/security
- group: operate
  href: https://artifacts.apis.io/telesign/lifecycle/telesign-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/telesign-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telesign/lifecycle/telesign-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telesign-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telesign/errors/telesign-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/telesign-error-codes.yml
- group: design
  href: https://artifacts.apis.io/telesign/errors/telesign-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telesign-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telesign/conformance/telesign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telesign-conformance.yml
- group: other
  href: https://artifacts.apis.io/telesign/overlays/telesign-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telesign-accounts-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/telesign/well-known/telesign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telesign-well-known.yml
- group: other
  title: API Catalog (RFC 9727)
  type: APICatalog
  url: https://developer.telesign.com/.well-known/api-catalog
- group: other
  href: https://artifacts.apis.io/telesign/hosts/telesign-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telesign-hosts.yml
- group: other
  href: https://artifacts.apis.io/telesign/vendors/telesign-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telesign-vendors.yml
- group: build
  href: https://artifacts.apis.io/telesign/packages/telesign-packages.yml
  title: ''
  type: SDKs
  url: packages/telesign-packages.yml
- group: build
  title: Telesign JavaScript SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/node_telesign
- group: build
  title: Telesign JavaScript SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/node_telesign_enterprise
- group: build
  title: Telesign Python SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/python_telesign
- group: build
  title: Telesign Python SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/python_telesign_enterprise
- group: build
  title: Telesign Ruby SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/ruby_telesign
- group: build
  title: Telesign Ruby SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/ruby_telesign_enterprise
- group: build
  title: Telesign Java SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/java_telesign
- group: build
  title: Telesign Java SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/java_telesign_enterprise
- group: build
  title: Telesign C# SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/csharp_telesign
- group: build
  title: Telesign C# SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/csharp_telesign_enterprise
- group: build
  title: Telesign PHP SDK (Self-service)
  type: SDK
  url: https://github.com/TeleSign/php_telesign
- group: build
  title: Telesign PHP SDK (Full-service)
  type: SDK
  url: https://github.com/TeleSign/php_telesign_enterprise
- group: build
  href: https://artifacts.apis.io/telesign/packages/telesign-packages.yml
  title: ''
  type: Packages
  url: packages/telesign-packages.yml
- group: agent
  href: https://artifacts.apis.io/telesign/agentic-access/telesign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telesign-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telesign/security/telesign-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telesign-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telesign/security/telesign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telesign-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telesign/authentication/telesign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telesign-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telesign
- group: company
  title: ''
  type: Website
  url: https://www.telesign.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.telesign.com/enterprise
- group: auth
  title: ''
  type: Authentication
  url: https://developer.telesign.com/enterprise/docs/authentication
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telesign.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.telesign.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telesign.com/terms-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TeleSign
- group: build
  title: ''
  type: Integrations
  url: https://www.telesign.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.telesign.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.telesign.com/enterprise/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.telesign.com/enterprise/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.telesign.com/enterprise/docs/get-started-with-docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.telesign.com/enterprise/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.telesign.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telesign.com/privacy-notice
- group: auth
  title: ''
  type: Security
  url: https://www.telesign.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.telesign.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://my.telesign.com/login
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/app-verify-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/detect-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/email-intelligence-extended-response.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/engage-api-number-masking.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/engage-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/engage-api-voice.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/engage-callbacks.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/intelligence-cloud-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/legacy-phone-id-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/pricing-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/protect-platform-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/silent-verify-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/smart-verify-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/sms-verify-api-callbacks.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/sms-verify-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/verify-api-callbacks.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/verify-api.json
- group: docs
  title: OpenAPI (provider-hosted)
  type: OpenAPI
  url: https://developer.telesign.com/enterprise/openapi/voice-verify-api.json
- group: commercial
  href: https://artifacts.apis.io/telesign/terms/telesign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telesign-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telesign/privacy/telesign-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telesign-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telesign/compliance/telesign-compliance.yml
  title: ''
  type: Attestations
  url: compliance/telesign-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/telesign/data-license/telesign-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/telesign-data-license.yml
description: Telesign provides a comprehensive suite of communications and security APIs enabling businesses to verify phone numbers, send SMS, omnichannel and voice messages, and assess fraud risk. The developer portal publishes 22 OpenAPI contracts (65 operations) covering SMS Verify, Voice Verify, Silent Verify, App Verify and the multi-channel Verify API; Messaging (SMS, WhatsApp, Viber, RCS, MMS, email), Voice, Number Masking and Bulk SMS; Phone ID, Intelligence Cloud and Email Intelligence risk signals; and Accounts, Deactivated Numbers, Flow Builder and Protect Platform management surfaces, plus an RFC 9727 API catalog and callback (webhook) payload contracts.
examples:
- key_count: 4
  name: Telesign Create Verification Example
  slug: telesign-create-verification-example
- key_count: 4
  name: Telesign Phoneid Lookup Example
  slug: telesign-phoneid-lookup-example
- key_count: 4
  name: Telesign Send Sms Example
  slug: telesign-send-sms-example
finops:
- has_sources: true
  method: derived
  name: Telesign Finops
  primary_unit: ''
  service_category: ''
  slug: telesign-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telesign.png
json_schemas:
- name: 200-av-response
  property_count: 5
  slug: telesign-200-av-response
- name: AccountDetails
  property_count: 2
  slug: telesign-account-details
- name: Account
  property_count: 3
  slug: telesign-account
- name: Action
  property_count: 2
  slug: telesign-action
- name: CallerIDAVResponse
  property_count: 5
  slug: telesign-caller-id-av-response
- name: Carrier
  property_count: 2
  slug: telesign-carrier
- name: DeactResFileList
  property_count: 3
  slug: telesign-deact-res-file-list
- name: DeliveryStatusNotification
  property_count: 3
  slug: telesign-delivery-status-notification
- name: EmailMsgCallbackDetails
  property_count: 1
  slug: telesign-email-msg-callback-details
- name: Error
  property_count: 2
  slug: telesign-error
- name: FinalizeAVResponse
  property_count: 6
  slug: telesign-finalize-av-response
- name: GetAVStatusResponse
  property_count: 4
  slug: telesign-get-av-status-response
- name: getPhoneIdLiveResponse
  property_count: 9
  slug: telesign-get-phone-id-live-response
- name: getPhoneIdNDResponse
  property_count: 5
  slug: telesign-get-phone-id-ndresponse
- name: getPhoneIdResponse
  property_count: 9
  slug: telesign-get-phone-id-response
- name: getStatusResponse
  property_count: 6
  slug: telesign-get-status-response
- name: GET Verification Response
  property_count: 9
  slug: telesign-get-verification-response
- name: InitiateAVResponse
  property_count: 7
  slug: telesign-initiate-av-response
- name: NumMaskInputs
  property_count: 3
  slug: telesign-num-mask-inputs
- name: OmniReqChannelObj
  property_count: 2
  slug: telesign-omni-req-channel-obj
- name: OmniReqDetailsForRCS
  property_count: 2
  slug: telesign-omni-req-details-for-rcs
- name: OmniReqDetailsForViber
  property_count: 2
  slug: telesign-omni-req-details-for-viber
- name: OmniReqDetailsForWA
  property_count: 2
  slug: telesign-omni-req-details-for-wa
- name: PATCH Verification State Change Request
  property_count: 2
  slug: telesign-patch-verification-state-request
- name: PatchVerificationStateResponse
  property_count: 1
  slug: telesign-patch-verification-state-response
- name: postBulkSMSResponse
  property_count: 4
  slug: telesign-post-bulk-smsresponse
- name: postEmailIDRequestBody
  property_count: 5
  slug: telesign-post-email-idrequest-body
- name: postEmailIntResponse
  property_count: 5
  slug: telesign-post-email-int-response
- name: postPhoneIDRequestBody
  property_count: 5
  slug: telesign-post-phone-idrequest-body
- name: postScoreResponse
  property_count: 10
  slug: telesign-post-score-response
- name: postSMSSuccessResponse
  property_count: 5
  slug: telesign-post-smssuccess-response
- name: POST Verification request
  property_count: 7
  slug: telesign-post-verification-request
- name: POST Verification Response
  property_count: 7
  slug: telesign-post-verification-response
- name: putCompletionResponse
  property_count: 4
  slug: telesign-put-completion-response
- name: Recording
  property_count: 4
  slug: telesign-recording
- name: RecordingWithDetail
  property_count: 6
  slug: telesign-recording-with-detail
- name: RestAPIKey
  property_count: 3
  slug: telesign-rest-apikey
- name: ScoreNumbering
  property_count: 2
  slug: telesign-score-numbering
- name: ScorePhoneType
  property_count: 2
  slug: telesign-score-phone-type
- name: sendVoiceCodeResponse
  property_count: 6
  slug: telesign-send-voice-code-response
- name: SharedMsgCallbackDetails
  property_count: 2
  slug: telesign-shared-msg-callback-details
- name: SharedNonEmailDetails
  property_count: 1
  slug: telesign-shared-non-email-details
- name: SharedResponseFields
  property_count: 2
  slug: telesign-shared-response-fields
- name: sharedResponseSchema
  property_count: 4
  slug: telesign-shared-response-schema
- name: Shared
  property_count: 1
  slug: telesign-shared
- name: SIMSwapResponse
  property_count: 4
  slug: telesign-simswap-response
- name: Status
  property_count: 3
  slug: telesign-status
- name: SVResponse
  property_count: 2
  slug: telesign-svresponse
- name: TemplateCreationDetails
  property_count: 6
  slug: telesign-template-creation-details
- name: TemplateRecord
  property_count: 7
  slug: telesign-template-record
- name: Template
  property_count: 1
  slug: telesign-template
- name: WAppMsgCallbackDetails
  property_count: 1
  slug: telesign-wapp-msg-callback-details
json_structures:
- name: Telesign Messaging Structure
  property_count: 0
  slug: telesign-messaging-structure
- name: Telesign Structure
  property_count: 0
  slug: telesign-structure
jsonld:
- class_count: 3
  name: Telesign Context
  property_count: 5
  slug: telesign-context
layout: provider
mcp_servers:
- description: developer.telesign.com is a ReadMe-hosted portal and serves ReadMe's MCP endpoint at /mcp under Telesign's own documentation domain. An unauthenticated JSON-RPC tools/list is refused with "Authorizati
  name: Telesign developer portal MCP server (ReadMe-hosted)
  slug: telesign-developer-portal-mcp-server-readme-hosted
modified: '2026-10-07'
name: Telesign
nav: Providers
network: true
overview: 'Telesign publishes 28 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accounts API, Deactivated Numbers API, Email Intelligence API, and 28 more. Tagged areas include Authentication, Communications, Fraud Prevention, Phone Intelligence, and SMS.


  The Telesign catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Telesign''s developer surface includes changelog, SDKs, authentication, pricing, engineering blog, documentation, API reference, and 76 more developer resources.'
plans:
- name: Telesign Plans Pricing
  plan_count: 3
  slug: telesign-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 16
  name: Telesign Rate Limits
  slug: telesign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Telesign — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: telesign-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 12
  extends: []
  name: Telesign API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 7
  slug: telesign-rules
score:
  band: exemplar
  composite: 75.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 20.4
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.55
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.5
    catalog_earned_first_party: 24.0
    catalog_gap: 32.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 81.3
    developer_ergonomics: 73.8
    discoverability: 91.7
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 84.4
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/telesign/telesign-2026-06-20T195043.png
security:
- kind: authentication
  name: Telesign Authentication
  slug: telesign-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Telesign Domain Security
  slug: telesign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Telesign Trust Center
  slug: telesign-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: telesign-phone-risk-check
  slug: telesign-phone-risk-check
  url: https://artifacts.apis.io/telesign/skills/telesign-phone-risk-check.md
- name: telesign-send-sms-message
  slug: telesign-send-sms-message
  url: https://artifacts.apis.io/telesign/skills/telesign-send-sms-message.md
- name: telesign-send-sms-otp
  slug: telesign-send-sms-otp
  url: https://artifacts.apis.io/telesign/skills/telesign-send-sms-otp.md
- name: telesign-silent-verify
  slug: telesign-silent-verify
  url: https://artifacts.apis.io/telesign/skills/telesign-silent-verify.md
slug: telesign
tags:
- Authentication
- Communications
- Fraud Prevention
- Phone Intelligence
- SMS
- Verification
- Telecommunications
- Messaging
- Voice
- Email Intelligence
- Identity
- Number Masking
- Account
website: https://www.telesign.com/
---
