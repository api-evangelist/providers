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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 83.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 793
  human_in_the_loop: 69
  name: Telnyx Agentic Access
  operation_count: 1511
  slug: telnyx-agentic-access
  summary_line: 1511 operations · 793 acting · 69 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Access Tokens creation
  name: Telnyx Access Tokens API
  phrasing_intents:
  - id: CreateTelephonyCredentialToken
    intent: Create a JWT access token for a telephony credential
    question: How do I get a JWT access token for a telephony credential?
  phrasing_ops: 1
  slug: telnyx-access-tokens-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: 'Operations to work with Address records. Address records are emergency-validated addresses meant to be associated with phone numbers. They are validated for emergency usage purposes at creation time, '
  name: Telnyx Addresses API
  phrasing_intents:
  - id: FindAddresses
    intent: List emergency addresses on my account
    question: Which emergency addresses have I saved for emergency calling?
  - id: CreateAddress
    intent: Save an emergency address
    question: How do I save a physical address for emergency calling?
  - id: ValidateAddress
    intent: Validate an address for emergency use
    question: Is this address valid for emergency calling?
  - id: DeleteAddress
    intent: Delete an emergency address
    question: How do I permanently remove an emergency address?
  - id: GetAddress
    intent: Retrieve an emergency address
    question: What are the details of a saved emergency address?
  - id: acceptAddressSuggestions
    intent: Accept an emergency address suggestion
    question: How do I accept a suggested emergency address and finish uploading its numbers?
  phrasing_ops: 6
  slug: telnyx-addresses-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Advanced Number Orders API from Telnyx — 3 operation(s) for advanced number orders.
  name: Telnyx Advanced Number Orders API
  phrasing_intents:
  - id: list_advanced_orders_v2
    intent: List advanced number orders
    question: Which phone number orders have I placed with Telnyx?
  - id: create_advanced_order_v2
    intent: Order phone numbers in bulk
    question: How do I order several phone numbers at once?
  - id: update_advanced_order_v2
    intent: Change a number order's requirement group
    question: Can I attach a requirement group to an existing number order?
  - id: get_advanced_order_v2
    intent: Get an advanced number order
    question: What is the configuration and state of one number order?
  phrasing_ops: 4
  slug: telnyx-advanced-number-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Configure AI assistant specifications
  name: Telnyx Assistants API
  phrasing_intents:
  - id: get_assistants_public_assistants_get
    intent: List my AI assistants
    question: Which AI assistants have I configured?
  - id: create_new_assistant_public_assistants_post
    intent: Create an AI assistant
    question: How do I create an assistant that answers customer questions?
  - id: get_deleted_assistants_public_assistants_deleted_get
    intent: List recently deleted assistants
    question: Which assistants were deleted recently?
  - id: import_assistants_public_assistants_import_post
    intent: Import assistants from another provider
    question: How do I import assistants from a different AI provider?
  - id: get_all_assistant_tags
    intent: List tags on my assistants
    question: What tags have been applied to my assistants?
  - id: get_assistant_tests_public_assistants_tests_get
    intent: List AI assistant tests
    question: Which assistant tests are available for debugging?
  - id: create_assistant_test_public_assistants_tests_post
    intent: Create an assistant test
    question: How do I create a test to evaluate an assistant's performance?
  - id: fetch_test_suites_public_assistants_tests_test_suites_get
    intent: List assistant test suite names
    question: What test suites exist for my assistants?
  phrasing_ops: 50
  slug: telnyx-assistants-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Audio API from Telnyx — 1 operation(s) for audio.
  name: Telnyx Audio API
  phrasing_intents:
  - id: audio_public_audio_transcriptions_post
    intent: Transcribe speech to text
    question: How do I turn a voice recording into text?
  phrasing_ops: 1
  slug: telnyx-audio-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Audit log operations.
  name: Telnyx Audit Logs API
  phrasing_intents:
  - id: ListAuditLogs
    intent: List audit log entries
    question: Who changed what in my account recently?
  phrasing_ops: 1
  slug: telnyx-audit-logs-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Authentication Providers API from Telnyx — 2 operation(s) for authentication providers.
  name: Telnyx Authentication Providers API
  phrasing_intents:
  - id: FindAuthenticationProviders
    intent: List SSO authentication providers
    question: Which SSO identity providers are configured for single sign-on?
  - id: CreateAuthenticationProvider
    intent: Create an SSO authentication provider
    question: How do I add a new SSO identity provider for single sign-on?
  - id: DeleteAuthenticationProvider
    intent: Delete an authentication provider
    question: How do I remove an SSO identity provider?
  - id: GetAuthenticationProvider
    intent: Retrieve an authentication provider
    question: What are the settings of one SSO authentication provider?
  - id: UpdateAuthenticationProvider
    intent: Update an authentication provider's settings
    question: Can I change the settings of an existing SSO identity provider?
  phrasing_ops: 5
  slug: telnyx-authentication-providers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: V2 Auto Recharge Preferences API
  name: Telnyx AutoRechargePreferences API
  phrasing_intents:
  - id: GetAutoRechargePrefs
    intent: Get auto recharge preferences
    question: What auto recharge threshold and amount are set on my account?
  - id: UpdateAutoRechargePrefs
    intent: Update auto recharge preferences
    question: How do I turn on auto recharge when my balance drops below a threshold?
  phrasing_ops: 2
  slug: telnyx-autorechargepreferences-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Billing operations
  name: Telnyx Billing API
  phrasing_intents:
  - id: GetUserBalance
    intent: Check my account balance and credit
    question: How much money is left on my Telnyx account?
  phrasing_ops: 1
  slug: telnyx-billing-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Billing groups operations
  name: Telnyx Billing Groups API
  phrasing_intents:
  - id: ListBillingGroups
    intent: List billing groups
    question: Which billing groups exist on my account?
  - id: CreateBillingGroup
    intent: Create a billing group
    question: How do I group resources under a single billing group?
  - id: DeleteBillingGroup
    intent: Delete a billing group
    question: How do I remove a billing group I no longer need?
  - id: GetBillingGroup
    intent: Get a billing group
    question: What are the details of one billing group?
  - id: UpdateBillingGroup
    intent: Update a billing group
    question: Can I rename an existing billing group?
  phrasing_ops: 5
  slug: telnyx-billing-groups-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Brand operations
  name: Telnyx Brands API
  phrasing_intents:
  - id: GetBrands
    intent: List 10DLC brands
    question: Which brands have I registered for 10DLC campaigns?
  - id: CreateBrandPost
    intent: Register a 10DLC brand
    question: How do I register a brand with The Campaign Registry for 10DLC?
  - id: GetBrandFeedbackById
    intent: Get vetting feedback for a brand
    question: Why was my brand rejected by The Campaign Registry?
  - id: GetBrandSmsOtpStatus
    intent: Check a brand's SMS OTP status by reference
    question: Has the SMS one-time password for my sole proprietor brand been delivered?
  - id: DeleteBrand
    intent: Delete a 10DLC brand
    question: Can I delete a brand that still has active campaigns?
  - id: GetBrand
    intent: Get a 10DLC brand
    question: What are the details of one of my brands?
  - id: UpdateBrand
    intent: Update a 10DLC brand
    question: Can I change the legal name or email on an existing brand?
  - id: ResendBrand2faEmail
    intent: Resend a brand's two-factor email
    question: I never got the two-factor email for my brand registration, can I get it again?
  phrasing_ops: 16
  slug: telnyx-brands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SSL certificate operations
  name: Telnyx Bucket SSL Certificate API
  phrasing_intents:
  - id: RemoveStorageSSLCertificate
    intent: Remove a bucket's SSL certificate
    question: How do I remove the SSL certificate from a bucket?
  - id: GetStorageSSLCertificates
    intent: Get a bucket's SSL certificate
    question: What SSL certificate is stored on a bucket?
  - id: AddStorageSSLCertificate
    intent: Add an SSL certificate to a bucket
    question: How do I upload an SSL certificate so I can use my bucket as a CDN?
  phrasing_ops: 3
  slug: telnyx-bucket-ssl-certificate-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Bucket Usage operations
  name: Telnyx Bucket Usage API
  phrasing_intents:
  - id: GetStorageAPIUsage
    intent: Get API request usage for a storage bucket
    question: How many API calls did a storage bucket receive during a given time period?
  - id: GetBucketUsage
    intent: Get storage space and file count for a bucket
    question: How much storage space and how many files does a bucket contain?
  phrasing_ops: 2
  slug: telnyx-bucket-usage-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Phone number campaign bulk assignment
  name: Telnyx Bulk Phone Number Campaigns API
  phrasing_intents:
  - id: PostAssignMessagingProfileToCampaign
    intent: Assign a messaging profile to a 10DLC campaign
    question: How do I link all the phone numbers on a messaging profile to a 10DLC campaign?
  - id: GetAssignmentTaskStatus
    intent: Check a messaging profile-to-campaign assignment task
    question: Has the task of assigning a messaging profile to a campaign finished?
  - id: GetPhoneNumberStatus
    intent: Check individual phone number assignments in a task
    question: Which phone numbers were assigned to a campaign in a task?
  phrasing_ops: 3
  slug: telnyx-bulk-phone-number-campaigns-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Background jobs performed over a batch of phone numbers
  name: Telnyx Bulk Phone Number Operations API
  phrasing_intents:
  - id: ListPhoneNumbersJobs
    intent: List phone number background jobs
    question: Which background jobs are running on my phone numbers?
  - id: CreateDeletePhoneNumbersJob
    intent: Delete a batch of phone numbers
    question: How do I bulk delete phone numbers?
  - id: CreatePhoneNumbersJobUpdateEmergencySettings
    intent: Enable or disable emergency settings on numbers
    question: Can I turn emergency services on or off for several numbers at once?
  - id: CreateUpdatePhoneNumbersJob
    intent: Update a batch of phone numbers
    question: How do I change the tags or external PIN on many numbers at once?
  - id: RetrievePhoneNumbersJob
    intent: Get a phone number job's status
    question: Has my phone number batch job finished?
  phrasing_ops: 5
  slug: telnyx-bulk-phone-number-operations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Bundles API from Telnyx — 2 operation(s) for bundles.
  name: Telnyx Bundles API
  phrasing_intents:
  - id: GetUserBillingBundles
    intent: List billing bundles
    question: Which billing bundles are available to my account?
  - id: GetBillingBundleById
    intent: Get a billing bundle
    question: What does a particular billing bundle contain before I buy it?
  phrasing_ops: 2
  slug: telnyx-bundles-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Call Control command operations
  name: Telnyx Call Commands API
  phrasing_intents:
  - id: DialCall
    intent: Dial a number from a connection
    question: How do I dial a phone number out from my Call Control App connection?
  - id: CallAddMessagesToAIAssistant
    intent: Add messages to an AI assistant conversation
    question: How do I send messages into an AI assistant conversation on a call?
  - id: CallJoinAIAssistant
    intent: Bring a call leg into an AI assistant conversation
    question: How do I add another participant to an existing AI assistant conversation?
  - id: CallStartAIAssistant
    intent: Start an AI assistant on a call
    question: How do I start an AI assistant on a call?
  - id: CallStopAIAssistant
    intent: Stop an AI assistant on a call
    question: How do I stop the AI assistant on a call without hanging up?
  - id: AnswerCall
    intent: Answer an incoming call
    question: How do I answer an incoming call with my Call Control App?
  - id: BridgeCall
    intent: Bridge two calls together
    question: How do I bridge two calls together?
  - id: UpdateClientState
    intent: Update a call's client state
    question: How do I update the client state on a call for my own tracking?
  phrasing_ops: 42
  slug: telnyx-call-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Call Control applications operations
  name: Telnyx Call Control Applications API
  phrasing_intents:
  - id: ListCallControlApplications
    intent: List call control applications
    question: Which call control applications are set up to handle inbound and outbound calls?
  - id: CreateCallControlApplication
    intent: Create a call control application
    question: How do I set up a call control application that receives webhooks for inbound and outbound calls?
  - id: DeleteCallControlApplication
    intent: Delete a call control application
    question: How do I permanently remove a call control application and its webhook configuration?
  - id: RetrieveCallControlApplication
    intent: Get a call control application
    question: What webhook URL and settings does a specific call control application use?
  - id: UpdateCallControlApplication
    intent: Update a call control application
    question: Can I change the webhook URL or API version on an existing call control application?
  phrasing_ops: 5
  slug: telnyx-call-control-applications-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Call information
  name: Telnyx Call Information API
  phrasing_intents:
  - id: RetrieveCallStatus
    intent: Get the status of a call
    question: Is my call still in progress or has it ended?
  - id: ListConnectionActiveCalls
    intent: List active calls on a connection
    question: Which calls are currently active on my SIP connection?
  phrasing_ops: 2
  slug: telnyx-call-information-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Call Recordings operations.
  name: Telnyx Call Recordings API
  phrasing_intents:
  - id: DeleteCustomStorageCredentials
    intent: Delete custom storage credentials for a connection
    question: How do I remove custom storage credentials from a connection?
  - id: GetCustomStorageCredentials
    intent: Get custom storage credentials for a connection
    question: What storage backend and configuration are saved for a SIP connection?
  - id: CreateCustomStorageCredentials
    intent: Create custom storage credentials for a connection
    question: How do I save a custom storage backend for a SIP connection?
  - id: UpdateCustomStorageCredentials
    intent: Update custom storage credentials for a connection
    question: How do I change the storage backend used for a connection's recordings?
  - id: getRecordingTranscriptions
    intent: List call recording transcriptions
    question: Which transcriptions exist for my call recordings?
  - id: deleteRecordingTranscription
    intent: Delete a recording transcription
    question: How do I permanently delete a recording transcription?
  - id: getRecordingTranscription
    intent: Retrieve a recording transcription
    question: What does a specific recording transcription say?
  - id: GetRecordings
    intent: List call recordings
    question: Which call recordings do I have?
  phrasing_ops: 11
  slug: telnyx-call-recordings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Campaign operations
  name: Telnyx Campaign API
  phrasing_intents:
  - id: GetCampaigns
    intent: List 10DLC campaigns for a brand
    question: Which 10DLC campaigns are associated with my brand?
  - id: AcceptCampaign
    intent: Accept a campaign shared with me
    question: How do I accept a campaign that was shared with my account?
  - id: GetCampaignCost
    intent: Get the cost of a 10DLC use case
    question: How much does a given 10DLC use case cost?
  - id: GetCampaignCost_2
    intent: Get 10DLC campaign cost including carrier fees
    question: What does a 10DLC use case cost including carrier fees?
  - id: DeactivateCampaign
    intent: Deactivate a 10DLC campaign
    question: How do I terminate a 10DLC campaign?
  - id: GetCampaign
    intent: Get a 10DLC campaign's details
    question: What are the details of a specific 10DLC campaign?
  - id: UpdateCampaign
    intent: Edit a 10DLC campaign's sample messages
    question: Can I change the sample messages on a 10DLC campaign?
  - id: AppealCampaign
    intent: Appeal a rejected 10DLC campaign
    question: How do I appeal a 10DLC campaign that was rejected by the carrier?
  phrasing_ops: 15
  slug: telnyx-campaign-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Voice batch detail records
  name: Telnyx CDR Reports API
  phrasing_intents:
  - id: getCdrRequests
    intent: List voice CDR report requests (legacy)
    question: Which CDR report requests have I submitted in the legacy reporting system?
  - id: submitCdrRequest
    intent: Request a voice CDR report (legacy)
    question: How do I request a batch report of voice call detail records in the legacy system?
  - id: getCdrsAvailableFields
    intent: List fields available for voice CDR reports (legacy)
    question: What fields can I include in a voice CDR report from the legacy reporting system?
  - id: deleteCdrRequest
    intent: Delete a voice CDR report request (legacy)
    question: How do I cancel a CDR report request I no longer need in the legacy system?
  - id: getCdrRequest
    intent: Get a voice CDR report request (legacy)
    question: How do I check the status of one CDR report request in the legacy system?
  - id: getCdrRequests_2
    intent: List voice CDR report requests (legacy_reporting)
    question: Which CDR report requests exist in the newer reporting path?
  - id: submitCdrRequest_2
    intent: Request a voice CDR report (legacy_reporting)
    question: How do I request a batch report of voice call detail records in the newer reporting path?
  - id: getCdrsAvailableFields_2
    intent: List fields available for CDR reports
    question: Which fields can I include in a voice CDR report?
  phrasing_ops: 10
  slug: telnyx-cdr-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Voice usage reports
  name: Telnyx CDR Usage Reports API
  phrasing_intents:
  - id: getCdrUsageReports
    intent: List legacy voice usage report requests
    question: Which legacy voice usage report requests have I submitted?
  - id: submitCdrUsageReport
    intent: Request a legacy voice usage report
    question: How do I get a usage report for a date range through the legacy reporting path?
  - id: deleteCdrUsageReport
    intent: Delete a legacy voice usage report request
    question: Can I cancel a legacy voice usage report request I no longer need?
  - id: getCdrUsageReport
    intent: Get a legacy voice usage report
    question: Has my legacy voice usage report finished processing?
  - id: getCdrUsageReports_2
    intent: List the newer voice usage report requests
    question: Which newer voice usage report requests have I made?
  - id: submitCdrUsageReport_2
    intent: Request a legacy voice usage CDR report
    question: Can I request a bulk CDR usage report for voice calls over a date range, scoped to certain managed accounts?
  - id: deleteCdrUsageReport_2
    intent: Delete a newer voice usage report request
    question: Can I cancel a newer voice usage report request I no longer need?
  - id: getCdrUsageReport_2
    intent: Get a newer voice usage report
    question: Has my newer voice usage report finished?
  phrasing_ops: 9
  slug: telnyx-cdr-usage-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Charges Breakdown API from Telnyx — 1 operation(s) for charges breakdown.
  name: Telnyx Charges Breakdown API
  phrasing_intents:
  - id: GetMonthlyChargesBreakdown
    intent: Break down phone number charges by month
    question: How much did my phone numbers cost me last month?
  phrasing_ops: 1
  slug: telnyx-charges-breakdown-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Charges Summary API from Telnyx — 1 operation(s) for charges summary.
  name: Telnyx Charges Summary API
  phrasing_intents:
  - id: GetMonthlyChargesSummary
    intent: Summarize monthly charges for a date range
    question: How much did I spend on Telnyx services last month?
  phrasing_ops: 1
  slug: telnyx-charges-summary-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Generate text with LLMs
  name: Telnyx Chat API
  phrasing_intents:
  - id: chat_public_chat_completions_post
    intent: Chat with a language model (deprecated)
    question: How do I send a chat message to a language model through the deprecated chat endpoint?
  - id: get_models_public_models_get
    intent: List available models (deprecated)
    question: Which models are still available through the deprecated models endpoint?
  - id: chat_public_responses_completions_post
    intent: Create a response (deprecated)
    question: How do I create a response with the deprecated responses endpoint?
  - id: PostSummary
    intent: Summarize a file's content
    question: How do I get a summary of a PDF or audio file's contents?
  phrasing_ops: 4
  slug: telnyx-chat-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Identify common themes and patterns in your embedded documents
  name: Telnyx Clusters API
  phrasing_intents:
  - id: list_all_requested_clusters_public_text_clusters_get
    intent: List text clustering tasks
    question: Which clustering tasks have I requested?
  - id: compute_new_cluster_public_text_clusters_post
    intent: Cluster text in a storage bucket
    question: How do I find common themes in the text stored in an embedded bucket?
  - id: delete_cluster_by_task_id_public_text_clusters__task_id__delete
    intent: Delete a clustering task
    question: How do I delete a clustering task and its results?
  - id: fetch_cluster_by_task_id_public_text_clusters__task_id__get
    intent: Get the results of a clustering task
    question: What clusters did a clustering task discover?
  - id: GetClusterImage
    intent: Get a cluster visualization
    question: Can I see a graph of the clusters a task found?
  phrasing_ops: 5
  slug: telnyx-clusters-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Conference command operations
  name: Telnyx Conference Commands API
  phrasing_intents:
  - id: ListConferences
    intent: List active and scheduled conferences
    question: Which conferences are currently active or scheduled?
  - id: CreateConference
    intent: Create a conference from a call leg
    question: How do I bridge an existing call leg into a conference?
  - id: ListConferenceParticipants
    intent: List participants in a conference
    question: Who is in a particular conference?
  - id: RetrieveConference
    intent: Get a conference's details
    question: What is the current status of a conference?
  - id: EndConference
    intent: End a conference
    question: How do I end a conference and hang up all participants?
  - id: ConferenceGatherUsingAudio
    intent: Gather DTMF from a conference participant
    question: How do I prompt a conference participant to enter digits by phone keypad?
  - id: HoldConferenceParticipants
    intent: Put conference participants on hold
    question: How do I put all participants in a conference on hold?
  - id: JoinConference
    intent: Join a call leg to a conference
    question: How do I add a new call leg to an existing conference?
  phrasing_ops: 23
  slug: telnyx-conference-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Connections operations
  name: Telnyx Connections API
  phrasing_intents:
  - id: ListConnections
    intent: List all connections
    question: Which connections do I have set up?
  - id: CountConnections
    intent: Count connections by type
    question: How many connections do I have, and how many are of each type?
  - id: RetrieveConnection
    intent: Get a connection's details
    question: What are the high-level details of one connection?
  phrasing_ops: 3
  slug: telnyx-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage historical AI assistant conversations
  name: Telnyx Conversations API
  phrasing_intents:
  - id: get_conversations_public_conversations_get
    intent: List AI conversations
    question: Which AI conversations have been set up for my assistants?
  - id: create_new_conversation_public_conversations_post
    intent: Start a new AI conversation
    question: How do I open a new conversation with an AI assistant?
  - id: aggregate_conversation_insights
    intent: Aggregate conversation insights
    question: What insights can I get about conversations grouped by assistant?
  - id: get_all_insight_groups
    intent: List insight template groups
    question: Which insight template groups exist for organizing conversation analyses?
  - id: create_insight_group
    intent: Create an insight template group
    question: How do I group related insight templates together?
  - id: delete_insight_group_by_id
    intent: Delete an insight template group
    question: How do I permanently remove an insight template group?
  - id: get_insight_group_by_id
    intent: Get an insight template group
    question: What insight templates are assigned to a particular insight group?
  - id: update_insight_group_by_id
    intent: Update an insight template group
    question: How do I rename an existing insight template group?
  phrasing_ops: 21
  slug: telnyx-conversations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Country Coverage
  name: Telnyx Country Coverage API
  phrasing_intents:
  - id: retreiveCountryCoverage
    intent: Get service coverage for every country
    question: Which number types and features are available in every country?
  - id: retreiveSpecificCountryCoverage
    intent: Get coverage for one country
    question: What number types and features does a specific country support?
  phrasing_ops: 2
  slug: telnyx-country-coverage-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from Telnyx — 1 operation(s) for coverage.
  name: Telnyx Coverage API
  phrasing_intents:
  - id: ListNetworkCoverage
    intent: List network coverage locations
    question: Which cell towers cover a given area?
  phrasing_ops: 1
  slug: telnyx-coverage-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Credential connection operations
  name: Telnyx Credential Connections API
  phrasing_intents:
  - id: ListCredentialConnections
    intent: List SIP credential connections
    question: Which SIP credential connections have I set up for inbound calling?
  - id: CreateCredentialConnection
    intent: Create a SIP credential connection
    question: How do I authenticate a SIP trunk with a username and password instead of an IP?
  - id: DeleteCredentialConnection
    intent: Delete a credential connection
    question: Can I remove a credential connection I no longer use?
  - id: RetrieveCredentialConnection
    intent: Get a credential connection
    question: Is a particular credential connection still registered?
  - id: UpdateCredentialConnection
    intent: Update a credential connection
    question: Can I change the username or password on an existing credential connection?
  - id: CheckRegistrationStatus
    intent: Check SIP registration status of a credential connection
    question: Is my credential connection currently registered with SIP?
  phrasing_ops: 6
  slug: telnyx-credential-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Credentials operations
  name: Telnyx Credentials API
  phrasing_intents:
  - id: FindTelephonyCredentials
    intent: List on-demand telephony credentials
    question: Which SIP credentials exist on my account for WebRTC clients?
  - id: CreateTelephonyCredential
    intent: Create a telephony credential
    question: How do I generate a credential for a SIP client to connect?
  - id: DeleteTelephonyCredential
    intent: Delete a telephony credential
    question: Does deleting a telephony credential revoke client access?
  - id: GetTelephonyCredential
    intent: Get a telephony credential
    question: What SIP username and expiry does a credential have?
  - id: UpdateTelephonyCredential
    intent: Update a telephony credential
    question: Can I rotate the expiry of an existing credential?
  phrasing_ops: 5
  slug: telnyx-credentials-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The CSV Downloads API from Telnyx — 2 operation(s) for csv downloads.
  name: Telnyx CSV Downloads API
  phrasing_intents:
  - id: ListCsvDownloads
    intent: List phone number CSV exports
    question: Which phone number CSV exports have been created for my account?
  - id: CreateCsvDownload
    intent: Export phone numbers to CSV
    question: How do I export my phone numbers to a CSV file?
  - id: GetCsvDownload
    intent: Check a phone number CSV export
    question: Has my phone number CSV export finished?
  phrasing_ops: 3
  slug: telnyx-csv-downloads-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Customer Service Record operations
  name: Telnyx Customer Service Record API
  phrasing_intents:
  - id: ListCustomerServiceRecords
    intent: List customer service record requests
    question: Which customer service record requests have I made?
  - id: CreateCustomerServiceRecord
    intent: Request a customer service record for a number
    question: How do I request a customer service record for a phone number?
  - id: VerifyPhoneNumberCoverage
    intent: Check coverage for phone numbers
    question: Can I check whether several phone numbers are covered before requesting service records?
  - id: GetCustomerServiceRecord
    intent: Get a customer service record request
    question: What is the status of a customer service record request?
  phrasing_ops: 4
  slug: telnyx-customer-service-record-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Migrate data from an external provider into Telnyx Cloud Storage
  name: Telnyx Data Migration API
  phrasing_intents:
  - id: ListMigrationSourceCoverage
    intent: List storage providers and regions for migration
    question: Which external storage providers and regions can I migrate data from?
  - id: ListMigrationSources
    intent: List configured migration sources
    question: Which external storage buckets have I configured as migration sources?
  - id: CreateMigrationSource
    intent: Create a migration source for external storage
    question: How do I add an external storage bucket as a migration source?
  - id: DeleteMigrationSource
    intent: Delete a migration source
    question: How do I remove an external storage bucket from my migration sources?
  - id: GetMigrationSource
    intent: Get a migration source
    question: What are the details of one of my migration sources?
  - id: ListMigrations
    intent: List storage migrations on the account
    question: What data migrations are running on my account?
  - id: CreateMigration
    intent: Initiate a migration into Telnyx Cloud Storage
    question: How do I move my S3 data into Telnyx Cloud Storage?
  - id: GetMigration
    intent: Get a storage migration's status
    question: Has my data migration finished, and how much data was moved?
  phrasing_ops: 9
  slug: telnyx-data-migration-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Call Control debugging
  name: Telnyx Debugging API
  phrasing_intents:
  - id: ListCallEvents
    intent: List call events with filters
    question: How do I see the call events recorded on my Telnyx account?
  phrasing_ops: 1
  slug: telnyx-debugging-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Detail Records operations
  name: Telnyx Detail Records API
  phrasing_intents:
  - id: SearchDetailRecords
    intent: Search detail records
    question: Can I search all detail records across the platform?
  phrasing_ops: 1
  slug: telnyx-detail-records-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Dialogflow Connection Operations.
  name: Telnyx Dialogflow Integration API
  phrasing_intents:
  - id: DeleteDialogflowConnection
    intent: Delete a Dialogflow connection
    question: How do I remove the Dialogflow connection from my app?
  - id: GetDialogflowConnection
    intent: Get a Dialogflow connection
    question: Which Dialogflow connection is saved for my Call Control app?
  - id: CreateDialogflowConnection
    intent: Save Dialogflow credentials for a connection
    question: How do I connect my Dialogflow agent to Telnyx?
  - id: UpdateDialogflowConnection
    intent: Update a Dialogflow connection
    question: How do I change the service account on a Dialogflow connection?
  phrasing_ops: 4
  slug: telnyx-dialogflow-integration-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Documents
  name: Telnyx Documents API
  phrasing_intents:
  - id: ListDocumentLinks
    intent: List document links
    question: Which documents are linked to a service?
  - id: ListDocuments
    intent: List uploaded documents
    question: What documents have I uploaded?
  - id: CreateDocument
    intent: Upload a document
    question: How do I upload a PDF for a customer?
  - id: DeleteDocument
    intent: Delete an uploaded document
    question: Can I delete a document that's still linked to a service?
  - id: RetrieveDocument
    intent: Get a document's details
    question: What metadata is stored on a document?
  - id: UpdateDocument
    intent: Update a document's attributes
    question: Can I change a document's customer reference?
  - id: DownloadDocument
    intent: Download a document's raw content
    question: How do I download the original file of an uploaded document?
  - id: getDocumentDownloadLink
    intent: Generate a temporary download link
    question: Can I share a document without logging in?
  phrasing_ops: 8
  slug: telnyx-documents-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Dynamic emergency address operations
  name: Telnyx Dynamic Emergency Addresses API
  phrasing_intents:
  - id: ListDynamicEmergencyAddresses
    intent: List dynamic emergency addresses
    question: Which dynamic emergency addresses are provisioned for my SIP endpoints?
  - id: CreateDynamicEmergencyAddress
    intent: Create a dynamic emergency address
    question: How do I provision a validated physical location for dynamic emergency endpoints?
  - id: DeleteDynamicEmergencyAddress
    intent: Delete a dynamic emergency address
    question: How do I remove a dynamic emergency address?
  - id: GetDynamicEmergencyAddress
    intent: Get a dynamic emergency address
    question: What are the details of one dynamic emergency address?
  phrasing_ops: 4
  slug: telnyx-dynamic-emergency-addresses-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Dynamic Emergency Endpoints
  name: Telnyx Dynamic Emergency Endpoints API
  phrasing_intents:
  - id: ListDynamicEmergencyEndpoints
    intent: List dynamic emergency endpoints with filters
    question: Which dynamic emergency endpoints do I have set up so far?
  - id: CreateDynamicEmergencyEndpoint
    intent: Register a callback number for emergency calling
    question: How do I register a callback number so emergency calls reach a location?
  - id: DeleteDynamicEmergencyEndpoint
    intent: Delete a dynamic emergency endpoint
    question: How do I remove a callback number from emergency calling?
  - id: GetDynamicEmergencyEndpoint
    intent: Get a dynamic emergency endpoint
    question: What location and callback number does a dynamic emergency endpoint have?
  phrasing_ops: 4
  slug: telnyx-dynamic-emergency-endpoints-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Embed documents and perform text searches
  name: Telnyx Embeddings API
  phrasing_intents:
  - id: GetTasksByStatus
    intent: List embedding tasks by status
    question: Which documents have failed to embed in my storage bucket?
  - id: PostEmbedding
    intent: Embed documents from a storage bucket
    question: How do I embed the documents in a Telnyx Storage bucket into AI embeddings?
  - id: GetEmbeddingBuckets
    intent: List storage buckets with embeddings
    question: Which storage buckets have been embedded for similarity search?
  - id: DeleteEmbeddingBucket
    intent: Disable AI for a bucket
    question: How do I stop AI from using a storage bucket and delete its embeddings?
  - id: GetBucketName
    intent: Check embedding status of a bucket's files
    question: Which files in my embedded bucket have finished processing?
  - id: PostEmbeddingSimilaritySearch
    intent: Search a bucket for similar documents
    question: How do I find the most similar document chunks to a query in a bucket?
  - id: PostEmbeddingUrl
    intent: Embed a website and its child pages
    question: How do I crawl and embed a website's content into a storage bucket?
  - id: GetEmbeddingTask
    intent: Check an embedding task's status
    question: Has my embedding task finished processing yet?
  phrasing_ops: 8
  slug: telnyx-embeddings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Enterprise management for Branded Calling and Number Reputation services
  name: Telnyx Enterprises API
  phrasing_intents:
  - id: listEnterprises
    intent: List my enterprises
    question: Which legal entities do I own on Telnyx?
  - id: createEnterprise
    intent: Register a business enterprise
    question: How do I create an enterprise for my business on Telnyx?
  - id: deleteEnterprise
    intent: Delete an enterprise
    question: How do I delete an enterprise?
  - id: getEnterprise
    intent: Get an enterprise
    question: What details are stored for one enterprise?
  - id: updateEnterprise
    intent: Update an enterprise's details
    question: Can I change an enterprise's website or address?
  - id: activateBrandedCalling
    intent: Activate Branded Calling
    question: How do I turn on Branded Calling for an enterprise?
  phrasing_ops: 6
  slug: telnyx-enterprises-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Enum API from Telnyx — 1 operation(s) for enum.
  name: Telnyx Enum API
  phrasing_intents:
  - id: GetEnumEndpoint
    intent: Get allowed values for a 10DLC enum endpoint
    question: Which values are accepted for a given 10DLC enumeration endpoint?
  phrasing_ops: 1
  slug: telnyx-enum-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: External Connections operations
  name: Telnyx External Connections API
  phrasing_intents:
  - id: ListExternalConnections
    intent: List SIP trunking external connections
    question: Which SIP trunking integrations have I set up with Telnyx Partners?
  - id: CreateExternalConnection
    intent: Create an external SIP trunking connection
    question: How do I connect my SIP trunking partner to Telnyx?
  - id: ListExternalConnectionLogMessages
    intent: List log messages for external connections
    question: What log messages exist for my SIP trunking connections?
  - id: DeleteExternalConnectionLogMessage
    intent: Dismiss an external connection log message
    question: How do I dismiss a log message from an external connection?
  - id: GetExternalConnectionLogMessage
    intent: Retrieve an external connection log message
    question: What does a specific external connection log message say?
  - id: DeleteExternalConnection
    intent: Delete an external connection
    question: How do I permanently delete an external connection?
  - id: GetExternalConnection
    intent: Retrieve an external connection
    question: What are the settings of one of my external connections?
  - id: UpdateExternalConnection
    intent: Update an external connection
    question: Can I change the webhook URL on an existing external connection?
  phrasing_ops: 23
  slug: telnyx-external-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Customize LLMs for your unique needs
  name: Telnyx Fine Tuning API
  phrasing_intents:
  - id: get_finetuningjob_public_finetuning_get
    intent: List my fine-tuning jobs
    question: Which fine-tuning jobs have I created?
  - id: create_new_finetuningjob_public_finetuning_post
    intent: Start a fine-tuning job
    question: How do I fine-tune a model on my training data?
  - id: get_finetuningjob_public_finetuning__job_id__get
    intent: Get a fine-tuning job
    question: Is my fine-tuning job done yet?
  - id: cancel_new_finetuningjob_public_finetuning_post
    intent: Cancel a fine-tuning job
    question: How do I stop a fine-tuning job that is still running?
  phrasing_ops: 4
  slug: telnyx-fine-tuning-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: FQDN connection operations
  name: Telnyx FQDN Connections API
  phrasing_intents:
  - id: ListFqdnConnections
    intent: List FQDN SIP connections
    question: Which FQDN connections do I have for SIP trunking?
  - id: CreateFqdnConnection
    intent: Create an FQDN SIP connection
    question: How do I connect a SIP trunk using my domain name instead of an IP?
  - id: RetrieveFqdnAuthentication
    intent: Get an FQDN connection's authentication
    question: What username and password does my FQDN connection use for authentication?
  - id: UpdateFqdnAuthentication
    intent: Update an FQDN connection's authentication
    question: How do I rotate the password on an FQDN connection's authentication?
  - id: DeleteFqdnConnection
    intent: Delete an FQDN connection
    question: How do I permanently remove an FQDN connection?
  - id: RetrieveFqdnConnection
    intent: Get an FQDN connection
    question: What are the inbound and outbound settings of one FQDN connection?
  - id: UpdateFqdnConnection
    intent: Update an FQDN connection
    question: Can I change the transport protocol of an existing FQDN connection?
  phrasing_ops: 7
  slug: telnyx-fqdn-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: FQDN operations
  name: Telnyx FQDNs API
  phrasing_intents:
  - id: ListFqdns
    intent: List my DNS nameservers (FQDNs)
    question: Which FQDNs are configured for my domain?
  - id: CreateFqdn
    intent: Attach an FQDN to a connection
    question: How do I add a custom FQDN to a connection?
  - id: DeleteFqdn
    intent: Delete an FQDN
    question: How do I remove an FQDN from a connection?
  - id: RetrieveFqdn
    intent: Get an FQDN
    question: What port and record type does a given FQDN use?
  - id: UpdateFqdn
    intent: Update an FQDN
    question: Can I change the port on an existing FQDN?
  phrasing_ops: 5
  slug: telnyx-fqdns-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Global IPs
  name: Telnyx Global IPs API
  phrasing_intents:
  - id: ListGlobalIpAllowedPorts
    intent: List ports allowed for Global IPs
    question: Which ports can I allow on my Global IPs?
  - id: GetGlobalIpAssignmentHealth
    intent: Check health of Global IP assignments
    question: Is my Global IP assignment healthy?
  - id: ListGlobalIpAssignments
    intent: List Global IP assignments
    question: Which Global IPs are assigned to which WireGuard peers?
  - id: CreateGlobalIpAssignment
    intent: Assign a Global IP to a WireGuard peer
    question: How do I send traffic destined for a Global IP over a WireGuard peer?
  - id: GetGlobalIpAssignmentUsage
    intent: Get usage metrics for a Global IP assignment
    question: How much traffic is a Global IP assignment carrying?
  - id: DeleteGlobalIpAssignment
    intent: Detach a Global IP from a WireGuard peer
    question: How do I stop a Global IP from going over a WireGuard peer?
  - id: GetGlobalIpAssignment
    intent: Get a Global IP assignment
    question: What Global IP and WireGuard peer does an assignment link?
  - id: UpdateGlobalIpAssignment
    intent: Change a Global IP assignment
    question: Can I point an existing Global IP assignment at a different WireGuard peer?
  phrasing_ops: 21
  slug: telnyx-global-ips-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage your messaging hosted numbers
  name: Telnyx Hosted Numbers API
  phrasing_intents:
  - id: ListMessagingHostedNumberOrders
    intent: List hosted-messaging number orders
    question: Which phone numbers have I ordered for hosted messaging?
  - id: CreateMessagingHostedNumberOrder
    intent: Order hosted messaging for numbers
    question: How do I enable messaging on numbers I keep with another carrier?
  - id: CheckEligibilityNumbers
    intent: Check hosted messaging eligibility
    question: Are my numbers eligible for hosted messaging?
  - id: DeleteMessagingHostedNumberOrder
    intent: Delete a hosted-messaging order
    question: Can I delete a hosted-messaging order and its numbers?
  - id: GetMessagingHostedNumberOrder
    intent: Get a hosted-messaging order
    question: What is the current state of a hosted-messaging order?
  - id: UploadMessagingHostedNumberOrderFile
    intent: Upload a document to a hosted-messaging order
    question: How do I upload a letter of authorization for a hosted-messaging order?
  - id: ValidateVerificationCodesForMessagingHostedNumberOrder
    intent: Validate hosted-messaging verification codes
    question: How do I confirm the numbers in a hosted-messaging order?
  - id: CreateVerificationCodesForMessagingHostedNumberOrder
    intent: Send verification codes for messaging hosted numbers
    question: How do I verify the phone numbers on a hosted messaging order?
  phrasing_ops: 9
  slug: telnyx-hosted-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Inexplicit number orders for bulk purchasing without specifying exact numbers
  name: Telnyx Inexplicit Number Orders API
  phrasing_intents:
  - id: ListInexplicitNumberOrders
    intent: List inexplicit number orders
    question: Which phone number orders have I placed without picking specific numbers?
  - id: CreateInexplicitNumberOrder
    intent: Order phone numbers without picking exact numbers
    question: How do I buy phone numbers without specifying the exact digits?
  - id: RetrieveInexplicitNumberOrder
    intent: Get an inexplicit number order
    question: What's the status of an inexplicit number order I placed?
  phrasing_ops: 3
  slug: telnyx-inexplicit-number-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Store and retrieve integration secrets
  name: Telnyx Integration Secrets API
  phrasing_intents:
  - id: list_integration_secrets
    intent: List integration secrets
    question: Which integration secrets have I configured for my integrations?
  - id: create_integration_secret
    intent: Create an integration secret
    question: How do I create a secret for a third-party integration?
  - id: delete_integration_secret
    intent: Delete an integration secret
    question: How do I remove an integration secret I no longer use?
  phrasing_ops: 3
  slug: telnyx-integration-secrets-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Integrations API from Telnyx — 4 operation(s) for integrations.
  name: Telnyx Integrations API
  phrasing_intents:
  - id: list_integrations_public_integrations_get
    intent: List available third-party integrations
    question: Which third-party services can I connect to my AI workflows?
  - id: list_user_integrations_public_integrations_connections_get
    intent: List my integration connections
    question: Which third-party services have I already connected to my account?
  - id: delete_integration_connection
    intent: Disconnect an integration connection
    question: How do I unlink a third-party service from my account?
  - id: GetUserIntegration
    intent: Get one integration connection
    question: How do I see the details of one integration connection?
  - id: list_integration_by_id_public_integrations__integration_id__get
    intent: Get an available integration's details
    question: What configuration does a particular third-party integration require?
  phrasing_ops: 5
  slug: telnyx-integrations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Inventory Level
  name: Telnyx Inventory Level API
  phrasing_intents:
  - id: CreateInventoryCoverage
    intent: Request inventory coverage for phone numbers
    question: Can I check which phone numbers are available for inventory coverage?
  phrasing_ops: 1
  slug: telnyx-inventory-level-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Invoices API from Telnyx — 2 operation(s) for invoices.
  name: Telnyx Invoices API
  phrasing_intents:
  - id: ListInvoices
    intent: List invoices
    question: Which invoices have I been billed for?
  - id: GetInvoiceById
    intent: Get an invoice
    question: How do I look up one invoice by its ID?
  phrasing_ops: 2
  slug: telnyx-invoices-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: IP Address Operations
  name: Telnyx IP Addresses API
  phrasing_intents:
  - id: ListAccessIpAddresses
    intent: List access IP addresses
    question: Which IP addresses are allowed to access my account?
  - id: CreateAccessIpAddress
    intent: Add an access IP address
    question: How do I allow a new IP address to access my account?
  - id: DeleteAccessIpAddress
    intent: Remove an access IP address
    question: How do I revoke an IP address from accessing my account?
  - id: GetAccessIpAddress
    intent: Get an access IP address
    question: What are the details of one access IP address?
  phrasing_ops: 4
  slug: telnyx-ip-addresses-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: IP connection operations
  name: Telnyx IP Connections API
  phrasing_intents:
  - id: ListIpConnections
    intent: List IP-based SIP trunk connections
    question: Which IP-based SIP connections do I have for trunking calls?
  - id: CreateIpConnection
    intent: Create an IP-based SIP trunk connection
    question: How do I set up a SIP trunk that authenticates by source IP address?
  - id: DeleteIpConnection
    intent: Delete an IP connection
    question: How do I permanently remove an IP connection?
  - id: RetrieveIpConnection
    intent: Get an IP connection
    question: What inbound and outbound settings does one IP connection have?
  - id: UpdateIpConnection
    intent: Update an IP connection
    question: Can I change the inbound settings of an existing IP connection?
  phrasing_ops: 5
  slug: telnyx-ip-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: IP Range Operations
  name: Telnyx IP Ranges API
  phrasing_intents:
  - id: ListAccessIpRanges
    intent: List access IP ranges
    question: Which IP ranges are allowed to access my account?
  - id: CreateAccessIPRange
    intent: Add an access IP range
    question: How do I allow a new IP range to access my account?
  - id: DeleteAccessIpRange
    intent: Remove an access IP range
    question: How do I revoke an IP range from my account?
  phrasing_ops: 3
  slug: telnyx-ip-ranges-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Managed Accounts operations
  name: Telnyx Managed Accounts API
  phrasing_intents:
  - id: ListManagedAccounts
    intent: List managed accounts
    question: Which accounts does my manager account manage?
  - id: CreateManagedAccount
    intent: Create a managed account
    question: How do I create a new account under my manager account?
  - id: ListAllocatableGlobalOutboundChannels
    intent: List allocatable global outbound channels
    question: Which global outbound channels can I allocate to managed accounts?
  - id: RetrieveManagedAccount
    intent: Get a managed account
    question: What are the details of one managed account?
  - id: UpdateManagedAccount
    intent: Update a managed account's pricing
    question: How do I change the custom pricing setting on a managed account?
  - id: DisableManagedAccount
    intent: Disable a managed account
    question: How do I stop a managed account from sending calls and SMS?
  - id: EnableManagedAccount
    intent: Enable a managed account
    question: How do I turn a disabled managed account back on?
  - id: UpdateManagedAccountGlobalChannelLimit
    intent: Change a managed account's outbound channel limit
    question: How do I give a managed account more global outbound channels?
  phrasing_ops: 8
  slug: telnyx-managed-accounts-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The MCP Servers API from Telnyx — 2 operation(s) for mcp servers.
  name: Telnyx MCP Servers API
  phrasing_intents:
  - id: list_mcp_servers
    intent: List AI MCP servers
    question: Which AI MCP servers are configured on my account?
  - id: create_mcp_server
    intent: Create an AI MCP server
    question: How do I add an AI MCP server that tools can call?
  - id: delete_mcp_server
    intent: Delete an AI MCP server
    question: How do I remove an MCP server I no longer use?
  - id: get_mcp_server
    intent: Get an AI MCP server
    question: What URL and allowed tools does a specific MCP server have?
  - id: update_mcp_server
    intent: Update an AI MCP server
    question: How do I change the URL of an existing MCP server?
  phrasing_ops: 5
  slug: telnyx-mcp-servers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The MDR Detail Reports API from Telnyx — 1 operation(s) for mdr detail reports.
  name: Telnyx MDR Detail Reports API
  phrasing_intents:
  - id: GetPaginatedMdrs
    intent: List message detail records
    question: How do I pull detailed records of SMS messages sent or received?
  phrasing_ops: 1
  slug: telnyx-mdr-detail-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Messaging batch detail records
  name: Telnyx MDR Detailed Reports API
  phrasing_intents:
  - id: getMdrRequests
    intent: List legacy MDR detailed report requests
    question: Which legacy MDR detailed report requests have I submitted?
  - id: submitMdrRequest
    intent: Request a legacy MDR detailed report
    question: How do I get a detailed report of messaging records for a time range?
  - id: deleteMdrRequest
    intent: Delete a legacy MDR detailed report request
    question: How do I cancel a legacy MDR report request I no longer need?
  - id: getMdrRequest
    intent: Get a legacy MDR detailed report request
    question: What filters does a specific legacy MDR report request use?
  - id: getMdrRequests_2
    intent: List the newer MDR detailed report requests
    question: Which MDR detailed report requests exist in the newer reporting path?
  - id: submitMdrRequest_2
    intent: Request a newer MDR detailed report
    question: How do I request a detailed messaging report through the newer reporting path?
  - id: deleteMdrRequest_2
    intent: Delete a newer MDR detailed report request
    question: How do I remove a newer MDR report request?
  - id: getMdrRequest_2
    intent: Get a newer MDR detailed report request
    question: What does a specific newer MDR report request include?
  phrasing_ops: 8
  slug: telnyx-mdr-detailed-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Messaging usage reports
  name: Telnyx MDR Usage Reports API
  phrasing_intents:
  - id: getMdrUsageReports
    intent: List legacy messaging usage report requests
    question: Which legacy usage report requests have I made for messaging?
  - id: submitMdrUsageReport
    intent: Request a legacy messaging usage report
    question: How do I request a legacy usage report for messaging profiles?
  - id: deleteMdrUsageReport
    intent: Delete a legacy messaging usage report request
    question: Can I delete a legacy messaging usage report request?
  - id: getMdrUsageReport
    intent: Get a legacy messaging usage report
    question: Has my legacy messaging usage report finished processing?
  - id: getMdrUsageReports_2
    intent: List previous MDR usage reports
    question: Which message detail usage reports were requested before?
  - id: submitMdrUsageReport_2
    intent: Request a legacy MDR usage report
    question: How do I request a legacy message detail record usage report?
  - id: deleteMdrUsageReport_2
    intent: Delete a legacy MDR usage report request
    question: How do I cancel a legacy usage report request?
  - id: getMdrUsageReport_2
    intent: Get an MDR usage report
    question: Has my legacy MDR usage report finished yet?
  phrasing_ops: 13
  slug: telnyx-mdr-usage-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Media Storage operations
  name: Telnyx Media Storage API
  phrasing_intents:
  - id: ListMediaStorage
    intent: List media files stored on my account
    question: Which audio and video files have I uploaded to media storage?
  - id: CreateMediaStorage
    intent: Upload a media file to storage
    question: How do I upload an audio file so I can play it back over the phone?
  - id: DeleteMediaStorage
    intent: Delete a stored media file
    question: How do I permanently remove an audio file from storage?
  - id: GetMediaStorage
    intent: Get a stored media file
    question: What are the details of a media file I uploaded?
  - id: UpdateMediaStorage
    intent: Replace a stored media file
    question: How do I replace an audio file already in storage?
  - id: DownloadMedia
    intent: Download a stored media file
    question: How do I download the raw audio file I stored?
  phrasing_ops: 6
  slug: telnyx-media-storage-api-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Messages
  name: Telnyx Messages API
  phrasing_intents:
  - id: SendMessage
    intent: Send a message from any messaging resource
    question: How do I send an SMS or MMS from a long code, short code, number pool or alphanumeric sender?
  - id: SendAlphanumericSenderIdMessage
    intent: Send an SMS from an alphanumeric sender ID
    question: How do I send an SMS using an alphanumeric sender ID?
  - id: SendAlphanumericSenderIdMessage_2
    intent: Send an SMS from an alphanumeric sender ID (legacy path)
    question: Is there an older endpoint for sending alphanumeric sender SMS messages?
  - id: GetGroupMmsMessages
    intent: Retrieve all messages in a group MMS conversation
    question: How do I see every message in a group MMS conversation?
  - id: CreateGroupMmsMessage
    intent: Send a group MMS to several recipients
    question: How do I send one MMS to a group of people in a conversation?
  - id: CreateLongCodeMessage
    intent: Send an SMS or MMS from a long code
    question: How do I send an SMS from my long-code number?
  - id: CreateNumberPoolMessage
    intent: Send a message from a number pool
    question: How do I send a message using a number pool so Telnyx picks an eligible sender?
  - id: ScheduleMessage
    intent: Schedule a message to send later
    question: How do I schedule an SMS or MMS to go out at a specific time?
  phrasing_ops: 11
  slug: telnyx-messages-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Messaging API from Telnyx — 8 operation(s) for messaging.
  name: Telnyx Messaging API
  phrasing_intents:
  - id: ListAlphanumericSenderIds
    intent: List alphanumeric sender IDs
    question: Which alphanumeric sender IDs have I registered for text messaging?
  - id: CreateAlphanumericSenderId
    intent: Register an alphanumeric sender ID
    question: How do I register a custom alphanumeric sender ID for my text messages?
  - id: DeleteAlphanumericSenderId
    intent: Delete an alphanumeric sender ID
    question: How do I remove an alphanumeric sender ID I no longer use?
  - id: GetAlphanumericSenderId
    intent: Look up an alphanumeric sender ID
    question: What are the details of one alphanumeric sender ID?
  - id: ListMessagingHostedNumbers
    intent: List hosted messaging numbers (v2)
    question: Which hosted phone numbers are tied to my messaging profile?
  - id: RegenerateMessagingProfileSecret
    intent: Regenerate a messaging profile secret (v2)
    question: How do I rotate the v1 secret for a messaging profile?
  - id: ListProfileAlphanumericSenderIds
    intent: List alphanumeric sender IDs for a profile (v2)
    question: Which alphanumeric sender IDs belong to a specific messaging profile?
  - id: GetDetailedProfileMetrics
    intent: Get detailed metrics for a messaging profile
    question: How are my messaging profile's messages performing over time?
  phrasing_ops: 15
  slug: telnyx-messaging-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Messaging URL Domains
  name: Telnyx Messaging URL Domains API
  phrasing_intents:
  - id: ListMessagingUrlDomains
    intent: List URL domains for message shortening
    question: Which URL domains can I use to shorten message links?
  phrasing_ops: 1
  slug: telnyx-messaging-url-domains-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Missions API from Telnyx — 23 operation(s) for missions.
  name: Telnyx Missions API
  phrasing_intents:
  - id: get_public_missions_missions
    intent: List AI agent missions
    question: What agent missions are defined in my organization?
  - id: post_public_missions_missions
    intent: Create an AI agent mission
    question: How do I define a new agent mission with its own tools and knowledge base?
  - id: get_public_missions_missions_events
    intent: List recent mission events
    question: What has happened across all my agent missions recently?
  - id: get_public_missions_missions_runs
    intent: List recent mission runs
    question: How are my agent missions performing overall?
  - id: delete_public_missions_missions_mission_id
    intent: Delete an AI agent mission
    question: How do I permanently delete an agent mission?
  - id: get_public_missions_missions_mission_id
    intent: Get an AI agent mission
    question: What tools, knowledge bases and MCP servers does a specific mission have?
  - id: put_public_missions_missions_mission_id
    intent: Update an AI agent mission
    question: How do I change the instructions or model of an existing mission?
  - id: post_public_missions_missions_mission_id_clone
    intent: Clone an AI agent mission
    question: Can I copy a mission so I can change its configuration without touching the original?
  phrasing_ops: 41
  slug: telnyx-missions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Mobile network operators operations
  name: Telnyx Mobile Network Operators API
  phrasing_intents:
  - id: GetMobileNetworkOperators
    intent: List GSM mobile network operators
    question: Which GSM mobile network operators can I roam on?
  phrasing_ops: 1
  slug: telnyx-mobile-network-operators-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Mobile Number Settings API from Telnyx — 2 operation(s) for mobile number settings.
  name: Telnyx Mobile Number Settings API
  phrasing_intents:
  - id: ListMobilePhoneNumbersWithMessagingSettings
    intent: List mobile numbers with messaging settings
    question: Which mobile numbers have messaging settings configured?
  - id: GetMobilePhoneNumberMessagingSettings
    intent: Get a mobile number's messaging settings
    question: What messaging settings are configured for a mobile number?
  phrasing_ops: 2
  slug: telnyx-mobile-number-settings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Mobile phone number operations
  name: Telnyx Mobile Phone Numbers API
  phrasing_intents:
  - id: listMobilePhoneNumbers
    intent: List mobile phone numbers on my account
    question: Which mobile phone numbers are on my account?
  - id: retrieveMobilePhoneNumber
    intent: Get a mobile phone number
    question: What are the details of one mobile number?
  - id: updateMobilePhoneNumber
    intent: Update a mobile phone number
    question: Can I change the caller ID name on a mobile number?
  phrasing_ops: 3
  slug: telnyx-mobile-phone-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Mobile voice connection operations
  name: Telnyx Mobile Voice Connections API
  phrasing_intents:
  - id: listMobileVoiceConnections
    intent: List mobile voice connections
    question: Which mobile voice connections are set up on my account?
  - id: createMobileVoiceConnection
    intent: Create a mobile voice connection
    question: How do I set up a new mobile voice connection?
  - id: deleteMobileVoiceConnection
    intent: Delete a mobile voice connection
    question: How do I remove a mobile voice connection?
  - id: retrieveMobileVoiceConnection
    intent: Get a mobile voice connection
    question: What are the settings of one mobile voice connection?
  - id: updateMobileVoiceConnection
    intent: Update a mobile voice connection
    question: Can I change the inbound or outbound settings of an existing mobile voice connection?
  phrasing_ops: 5
  slug: telnyx-mobile-voice-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Network operations
  name: Telnyx Networks API
  phrasing_intents:
  - id: ListNetworks
    intent: List private networks
    question: Which private networks exist on my account?
  - id: CreateNetwork
    intent: Create a private network
    question: How do I create a private network for my WireGuard interfaces?
  - id: DeleteNetwork
    intent: Delete a private network
    question: How do I permanently delete a private network?
  - id: GetNetwork
    intent: Get a private network
    question: What are the details of one private network?
  - id: UpdateNetwork
    intent: Update a private network
    question: Can I change the attributes of an existing private network?
  - id: DeleteDefaultGateway
    intent: Remove a network's default gateway
    question: How do I remove the default gateway from a private network?
  - id: GetDefaultGateway
    intent: Check a network's default gateway
    question: Is a default gateway set on my private network?
  - id: CreateDefaultGateway
    intent: Set a default gateway on a network
    question: How do I send a network's outbound traffic through a chosen gateway?
  phrasing_ops: 9
  slug: telnyx-networks-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Notification settings operations
  name: Telnyx Notifications API
  phrasing_intents:
  - id: ListNotificationChannels
    intent: List notification delivery channels
    question: Which destinations receive my notifications?
  - id: CreateNotificationChannels
    intent: Create a notification channel
    question: How do I send notifications to a new destination?
  - id: DeleteNotificationChannel
    intent: Delete a notification channel
    question: How do I stop notifications going to a destination?
  - id: GetNotificationChannel
    intent: Get a notification channel
    question: Where is a particular notification channel delivering to?
  - id: UpdateNotificationChannel
    intent: Update a notification channel
    question: Can I change where an existing notification channel delivers?
  - id: FindNotificationsEventsConditions
    intent: List notification event conditions
    question: Which conditions trigger my notification events?
  - id: FindNotificationsEvents
    intent: List notification events
    question: What notification events have been sent?
  - id: FindNotificationsProfiles
    intent: List notification profiles
    question: What notification profiles are set up for me?
  phrasing_ops: 16
  slug: telnyx-notifications-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Look up phone number data
  name: Telnyx Number Lookup API
  phrasing_intents:
  - id: LookupNumber
    intent: Look up a phone number's details
    question: What carrier and type is a phone number?
  phrasing_ops: 1
  slug: telnyx-number-lookup-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Number portout operations
  name: Telnyx Number Portout API
  phrasing_intents:
  - id: ListPortoutRequest
    intent: List portout requests
    question: Which phone numbers have portout requests in progress?
  - id: listPortoutEvents
    intent: List port-out events
    question: What status changes have happened on my portout requests?
  - id: showPortoutEvent
    intent: Get one port-out event
    question: What happened in a specific port-out event?
  - id: republishPortoutEvent
    intent: Resend a port-out event webhook
    question: My webhook for a port-out event never arrived, can I resend it?
  - id: ListPortoutRejections
    intent: List rejection codes for a portout
    question: Which rejection codes can I use to decline a portout request?
  - id: ListPortoutReports
    intent: List port-out reports
    question: What reports have been generated about my portout operations?
  - id: CreatePortoutReport
    intent: Generate a port-out report
    question: Can I generate a report about my portout operations?
  - id: GetPortoutReport
    intent: Get a port-out report
    question: Has my port-out report finished generating?
  phrasing_ops: 14
  slug: telnyx-number-portout-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage Number Reputation enrollment and check frequency settings for an enterprise
  name: Telnyx Number Reputation Settings API
  phrasing_intents:
  - id: DisableReputationSettings
    intent: Disable number reputation for an enterprise
    question: How do I stop number reputation monitoring for my enterprise?
  - id: GetReputationSettings
    intent: Get an enterprise's number reputation settings
    question: Is my enterprise enrolled in number reputation monitoring?
  - id: EnableReputationSettings
    intent: Enroll an enterprise in number reputation monitoring
    question: How do I start monitoring reputation for my phone numbers?
  - id: UpdateReputationFrequency
    intent: Change how often reputation checks run
    question: Can I change how often reputation data is refreshed?
  phrasing_ops: 4
  slug: telnyx-number-reputation-settings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Configure your phone numbers
  name: Telnyx Number Settings API
  phrasing_intents:
  - id: BulkUpdateMessagingSettingsOnPhoneNumbers
    intent: Assign messaging profiles to many numbers
    question: How do I assign the same messaging profile to a batch of phone numbers?
  - id: GetBulkUpdateMessagingSettingsOnPhoneNumbersStatus
    intent: Check a bulk messaging update
    question: Has my bulk messaging profile update finished processing?
  - id: BulkUpdateMessagingSettingsOnPhoneNumbers_2
    intent: Assign messaging profiles to many numbers (new endpoint)
    question: Can I assign messaging profiles to many numbers through the newer bulk endpoint?
  - id: GetBulkUpdateMessagingSettingsOnPhoneNumbersStatus_2
    intent: Check a bulk messaging update (new endpoint)
    question: How do I check a bulk messaging update started with the newer endpoint?
  - id: ListPhoneNumbersWithMessagingSettings
    intent: List phone numbers with messaging settings
    question: Which phone numbers currently have a messaging profile assigned?
  - id: GetPhoneNumberMessagingSettings
    intent: Get a phone number's messaging settings
    question: What messaging product and profile is a specific phone number assigned to?
  - id: UpdatePhoneNumberMessagingSettings
    intent: Update a phone number's messaging profile or product
    question: How do I change the messaging product on one phone number?
  phrasing_ops: 7
  slug: telnyx-number-settings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The numbers features API from Telnyx — 1 operation(s) for numbers features.
  name: Telnyx numbers features API
  phrasing_intents:
  - id: PostNumbersFeatures
    intent: Get features for a list of numbers
    question: What features does each number in a list have?
  phrasing_ops: 1
  slug: telnyx-numbers-features-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The OAuth Clients API from Telnyx — 2 operation(s) for oauth clients.
  name: Telnyx OAuth Clients API
  phrasing_intents:
  - id: ListOAuthClients
    intent: List OAuth clients (v2)
    question: Which OAuth clients have I registered for third-party integrations?
  - id: CreateOAuthClient
    intent: Create an OAuth client (v2)
    question: How do I register a new OAuth client for a third-party integration?
  - id: DeleteOAuthClient
    intent: Delete an OAuth client (v2)
    question: How do I permanently remove an OAuth client I no longer use?
  - id: GetOAuthClient
    intent: Get an OAuth client (v2)
    question: What grant types and redirect URIs does a particular OAuth client allow?
  - id: UpdateOAuthClient
    intent: Update an OAuth client (v2)
    question: Can I change the redirect URIs on an existing OAuth client?
  - id: ListOAuthClients_2
    intent: List OAuth clients (legacy)
    question: Is there an older legacy endpoint for listing OAuth clients?
  - id: CreateOAuthClient_2
    intent: Create an OAuth client (legacy)
    question: Can I still create an OAuth client through the legacy /oauth_clients path?
  - id: DeleteOAuthClient_2
    intent: Delete an OAuth client (legacy)
    question: How do I delete an OAuth client through the legacy /oauth_clients path?
  phrasing_ops: 10
  slug: telnyx-oauth-clients-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The OAuth Discovery API from Telnyx — 2 operation(s) for oauth discovery.
  name: Telnyx OAuth Discovery API
  phrasing_intents:
  - id: GetOAuthAuthorizationServerMetadata
    intent: Get the OAuth authorization server metadata
    question: Where can I find the OAuth authorization server metadata for Telnyx?
  - id: GetOAuthProtectedResourceMetadata
    intent: Get the protected resource metadata
    question: Where can I discover the protected resource metadata for OAuth?
  phrasing_ops: 2
  slug: telnyx-oauth-discovery-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The OAuth Grants API from Telnyx — 2 operation(s) for oauth grants.
  name: Telnyx OAuth Grants API
  phrasing_intents:
  - id: ListOAuthGrants
    intent: List OAuth grants (v1)
    question: Which OAuth grants have been issued to my account?
  - id: RevokeOAuthGrant
    intent: Revoke an OAuth grant (v1)
    question: How do I withdraw access from an OAuth client I previously authorized?
  - id: GetOAuthGrant
    intent: Get an OAuth grant (v1)
    question: What scopes and client does a specific OAuth grant cover?
  - id: ListOAuthGrants_2
    intent: List OAuth grants in the v2 listing
    question: Which third-party clients currently hold OAuth grants on my Telnyx account, per the v2 list endpoint?
  - id: RevokeOAuthGrant_2
    intent: Revoke an OAuth grant via v2
    question: How can I cut off a client's access by revoking its v2 OAuth grant?
  - id: GetOAuthGrant_2
    intent: Get an OAuth grant (v2)
    question: What does a single OAuth grant look like in the v2 endpoint?
  phrasing_ops: 6
  slug: telnyx-oauth-grants-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The OAuth Protocol API from Telnyx — 7 operation(s) for oauth protocol.
  name: Telnyx OAuth Protocol API
  phrasing_intents:
  - id: AuthorizeOAuth
    intent: Start the OAuth authorization code flow
    question: How do I send a user to the authorization URL for the OAuth code flow?
  - id: GetOAuthConsentToken
    intent: Look up an OAuth consent token
    question: What scopes and client does a given consent token cover?
  - id: CreateOAuthGrant
    intent: Complete an OAuth authorization grant
    question: How do I finish an OAuth authorization flow with a grant?
  - id: IntrospectOAuthToken
    intent: Check an OAuth access token's validity
    question: Is a given access token still valid?
  - id: GetOAuthJWKS
    intent: Get the JSON Web Key Set for token verification
    question: Where do I get the public keys to verify OAuth access tokens?
  - id: RegisterOAuthClient
    intent: Register an OAuth client dynamically
    question: How do I register a new OAuth client without a dashboard?
  - id: ExchangeOAuthToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 7
  slug: telnyx-oauth-protocol-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The OpenAI Chat API from Telnyx — 2 operation(s) for openai chat.
  name: Telnyx OpenAI Chat API
  phrasing_intents:
  - id: create_openai_chat_completion
    intent: Chat with a language model via OpenAI's chat API
    question: How do I send a chat message to a language model and get a reply?
  - id: list_openai_models
    intent: List available OpenAI-compatible models
    question: Which models are available for chat completions on Telnyx?
  - id: chat_public_openai_responses_completions_post
    intent: Create a chat response in a conversation
    question: How do I send a chat response to a conversation using the OpenAI Responses API?
  phrasing_ops: 3
  slug: telnyx-openai-chat-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: OpenAI-compatible embeddings endpoints for generating vector representations of text
  name: Telnyx OpenAI Embeddings API
  phrasing_intents:
  - id: create_openai_embeddings
    intent: Create an embedding vector for text
    question: How do I turn a piece of text into an embedding vector?
  - id: list_openai_embedding_models
    intent: List available embedding models
    question: Which embedding models can I use for text?
  phrasing_ops: 2
  slug: telnyx-openai-embeddings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Opt-Out Management
  name: Telnyx Opt-Out Management API
  phrasing_intents:
  - id: ListOptOuts
    intent: List message opt-out blocks
    question: Which phone numbers have opted out of receiving my messages?
  - id: GetAutorespConfigs
    intent: List auto-response rules for a profile
    question: What auto-response rules are configured for my messaging profile?
  - id: CreateAutorespConfig
    intent: Create an auto-response rule
    question: How do I auto-reply to text messages that contain certain keywords?
  - id: DeleteAutorespConfig
    intent: Delete an auto-response rule
    question: How do I stop an auto-response rule from triggering?
  - id: GetAutorespConfig
    intent: Get an auto-response rule
    question: What keywords and response does a specific auto-response rule use?
  - id: UpdateAutoRespConfig
    intent: Update an auto-response rule
    question: Can I change the keywords or response text of an existing auto-response rule?
  phrasing_ops: 6
  slug: telnyx-opt-out-management-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Operations related to users in your organization
  name: Telnyx Organization Users API
  phrasing_intents:
  - id: ListOrganizationUsers
    intent: List users in my organization
    question: Which users are in my Telnyx organization?
  - id: GetOrganizationUsersGroupsReport
    intent: Export users with group memberships
    question: Can I get a CSV of every user and the groups they belong to?
  - id: GetOrganizationUser
    intent: Get a user's details
    question: What are the details of one user in my organization?
  - id: DeleteOrganizationUser
    intent: Remove a user from my organization
    question: How do I remove a user from my organization?
  phrasing_ops: 4
  slug: telnyx-organization-users-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: OTA updates operations
  name: Telnyx OTA updates API
  phrasing_intents:
  - id: ListOtaUpdates
    intent: List SIM over-the-air updates
    question: Which SIM cards have pending over-the-air updates?
  - id: GetOtaUpdate
    intent: Get an OTA update
    question: What is the status of a specific over-the-air update?
  phrasing_ops: 2
  slug: telnyx-ota-updates-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Outbound voice profiles operations
  name: Telnyx Outbound Voice Profiles API
  phrasing_intents:
  - id: ListOutboundVoiceProfiles
    intent: List outbound voice profiles
    question: Which outbound voice profiles have I set up for calling?
  - id: CreateVoiceProfile
    intent: Create an outbound voice profile
    question: How do I restrict which destinations my outbound calls can reach?
  - id: DeleteOutboundVoiceProfile
    intent: Delete an outbound voice profile
    question: How do I remove an outbound voice profile I no longer use?
  - id: GetOutboundVoiceProfile
    intent: Get an outbound voice profile
    question: What destinations and limits does a particular outbound voice profile allow?
  - id: UpdateOutboundVoiceProfile
    intent: Update an outbound voice profile
    question: Can I change the daily spend limit on an existing outbound voice profile?
  phrasing_ops: 5
  slug: telnyx-outbound-voice-profiles-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Phone Number Block Orders API from Telnyx — 2 operation(s) for phone number block orders.
  name: Telnyx Phone Number Block Orders API
  phrasing_intents:
  - id: ListNumberBlockOrders
    intent: List number block orders
    question: Which phone number block orders have I placed?
  - id: CreateNumberBlockOrder
    intent: Order a block of consecutive phone numbers
    question: How do I reserve a block of consecutive phone numbers?
  - id: RetrieveNumberBlockOrder
    intent: Get a phone number block order
    question: What is the status of a phone number block order?
  phrasing_ops: 3
  slug: telnyx-phone-number-block-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Background jobs performed over a phone-numbers block's phone numbers
  name: Telnyx Phone Number Blocks Background Jobs API
  phrasing_intents:
  - id: ListPhoneNumberBlocksJobs
    intent: List phone number block jobs
    question: Which background jobs have been run on my phone number blocks?
  - id: CreatePhoneNumberBlockDeletionJob
    intent: Delete all numbers in a phone number block
    question: How do I remove every phone number from a phone number block?
  - id: GetPhoneNumberBlocksJob
    intent: Get a phone number block job
    question: What is the status of a phone number block job?
  phrasing_ops: 3
  slug: telnyx-phone-number-blocks-background-jobs-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Phone number campaign assignment
  name: Telnyx Phone Number Campaigns API
  phrasing_intents:
  - id: GetAllPhoneNumberCampaigns
    intent: List phone number to campaign assignments
    question: Which phone numbers are assigned to which 10DLC campaigns?
  - id: CreatePhoneNumberCampaign
    intent: Assign a phone number to a 10DLC campaign
    question: How do I assign a phone number to a registered 10DLC campaign?
  - id: DeletePhoneNumberCampaign
    intent: Remove a phone number's campaign assignment
    question: How do I unlink a phone number from its 10DLC campaign?
  - id: GetSinglePhoneNumberCampaign
    intent: Get a phone number's campaign assignment
    question: Which campaign is a given phone number assigned to?
  - id: PutPhoneNumberCampaign
    intent: Replace a phone number's campaign assignment
    question: How do I switch a phone number to a different 10DLC campaign?
  phrasing_ops: 5
  slug: telnyx-phone-number-campaigns-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Configure your phone numbers
  name: Telnyx Phone Number Configurations API
  phrasing_intents:
  - id: ListPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are in my account?
  - id: VerifyPhoneNumberOwnership
    intent: Verify ownership of phone numbers
    question: How do I prove I own a phone number before porting it?
  - id: SlimListPhoneNumbers
    intent: List phone numbers (lightweight)
    question: Is there a faster way to list my phone numbers?
  - id: ListPhoneNumbersWithVoiceSettings
    intent: List phone numbers with voice settings
    question: Which phone numbers have voice settings configured?
  - id: DeletePhoneNumber
    intent: Delete a phone number
    question: How do I remove a phone number from my account?
  - id: RetrievePhoneNumber
    intent: Get a phone number's configuration
    question: What is the current state of a specific phone number?
  - id: UpdatePhoneNumber
    intent: Update a phone number's settings
    question: Can I change the connection or billing group on a phone number?
  - id: PhoneNumberBundleStatusChange
    intent: Add or remove a number from a bundle
    question: How do I put a phone number into a bundle?
  phrasing_ops: 11
  slug: telnyx-phone-number-configurations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Number orders
  name: Telnyx Phone Number Orders API
  phrasing_intents:
  - id: ListComments
    intent: List comments on number orders
    question: What comments have been left on my phone number orders?
  - id: CreateComment
    intent: Comment on a number order record
    question: How do I leave a comment on a phone number order?
  - id: RetrieveComment
    intent: Get a number order comment
    question: What does a specific comment on a number order say?
  - id: MarkCommentRead
    intent: Mark a number order comment as read
    question: How do I mark a comment on a number order as read?
  - id: RetrieveOrderPhoneNumbers
    intent: List phone numbers in number orders
    question: Which phone numbers are in my number orders?
  - id: GetNumberOrderPhoneNumber
    intent: Get one phone number in a number order
    question: What are the details of a single phone number in a number order?
  - id: UpdateNumberOrderPhoneNumber
    intent: Update requirements for an order phone number
    question: How do I change the regulatory requirements for a phone number in a number order?
  - id: ListNumberOrders
    intent: List phone number orders
    question: What phone number orders have I placed?
  phrasing_ops: 21
  slug: telnyx-phone-number-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Determining portability of phone numbers
  name: Telnyx Phone Number Porting API
  phrasing_intents:
  - id: PostPortabilityCheck
    intent: Check whether a number can be ported
    question: Can I check whether a number is ported before I port it?
  phrasing_ops: 1
  slug: telnyx-phone-number-porting-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Number reservations
  name: Telnyx Phone Number Reservations API
  phrasing_intents:
  - id: ListNumberReservations
    intent: List phone number reservations
    question: Which phone numbers have I reserved but not yet purchased?
  - id: CreateNumberReservation
    intent: Reserve several phone numbers
    question: How do I reserve a batch of phone numbers for a customer?
  - id: RetrieveNumberReservation
    intent: Get a number reservation
    question: What status is a particular number reservation in?
  - id: ExtendNumberReservationExpiryTime
    intent: Extend a number reservation's expiry
    question: Can I keep phone numbers reserved past their expiry?
  phrasing_ops: 4
  slug: telnyx-phone-number-reservations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Number search
  name: Telnyx Phone Number Search API
  phrasing_intents:
  - id: ListAvailablePhoneNumberBlocks
    intent: Search for available phone number blocks
    question: Which contiguous phone number blocks are available in a given area?
  - id: ListAvailablePhoneNumbers
    intent: Search for available phone numbers
    question: What individual phone numbers are still available for purchase?
  phrasing_ops: 2
  slug: telnyx-phone-number-search-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Endpoints related to porting orders management.
  name: Telnyx Porting Orders API
  phrasing_intents:
  - id: listPortingEvents
    intent: List porting-related audit events
    question: What has changed on my porting orders, such as status shifts?
  - id: showPortingEvent
    intent: Get one porting event
    question: What type and payload does a specific porting event have?
  - id: republishPortingEvent
    intent: Re-send a porting event webhook
    question: My webhook for a porting event never arrived; can I resend it?
  - id: ListLoaConfigurations
    intent: List LOA configurations
    question: Which Letter of Authorization configurations do I have?
  - id: CreateLoaConfiguration
    intent: Create an LOA configuration
    question: How do I create a Letter of Authorization template with my company details?
  - id: PreviewLoaConfigurationParams
    intent: Preview an LOA template without saving
    question: Can I see what a Letter of Authorization would look like before saving a configuration?
  - id: DeleteLoaConfiguration
    intent: Delete an LOA configuration
    question: How do I delete a Letter of Authorization template I no longer use?
  - id: GetLoaConfiguration
    intent: Get an LOA configuration
    question: What company details and branding are in a specific LOA configuration?
  phrasing_ops: 53
  slug: telnyx-porting-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Presigned object URL operations
  name: Telnyx Presigned Object URLs API
  phrasing_intents:
  - id: CreatePresignedObjectUrl
    intent: Get a presigned URL to upload or download an object
    question: How do I get a temporary link to upload a file to a storage bucket?
  phrasing_ops: 1
  slug: telnyx-presigned-object-urls-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Private Wireless Gateways operations
  name: Telnyx Private Wireless Gateways API
  phrasing_intents:
  - id: GetPrivateWirelessGateways
    intent: List private wireless gateways
    question: Which private wireless gateways do I have?
  - id: CreatePrivateWirelessGateway
    intent: Create a private wireless gateway
    question: How do I create a private wireless gateway for my private wireless network?
  - id: DeleteWirelessGateway
    intent: Delete a private wireless gateway
    question: How do I permanently delete a private wireless gateway?
  - id: GetPrivateWirelessGateway
    intent: Get a private wireless gateway
    question: What is the status of a private wireless gateway I created?
  phrasing_ops: 4
  slug: telnyx-private-wireless-gateways-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Messaging profiles
  name: Telnyx Profiles API
  phrasing_intents:
  - id: ListMemoryProfiles
    intent: List profiles in an AI memory namespace
    question: Which profiles hold memories in my AI memory namespace?
  - id: ForgetProfile
    intent: Forget all memories about a profile
    question: How do I wipe every memory stored about a user or agent?
  - id: ListMemories
    intent: List a profile's memories
    question: What memories have been stored about a user or agent?
  - id: GetMemory
    intent: Read one memory and its source
    question: How do I read a single memory and see what it came from?
  - id: ListMessagingProfiles
    intent: List messaging profiles
    question: Which messaging profiles does my account own?
  - id: CreateMessagingProfile
    intent: Create a messaging profile
    question: How do I create a messaging profile that picks sender numbers and handles inbound messages?
  - id: DeleteMessagingProfile
    intent: Delete a messaging profile
    question: How do I delete a messaging profile I no longer use?
  - id: RetrieveMessagingProfile
    intent: Get a messaging profile's settings
    question: What sender selection and webhook settings does a messaging profile have?
  phrasing_ops: 11
  slug: telnyx-profiles-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Fax Applications operations
  name: Telnyx Programmable Fax Applications API
  phrasing_intents:
  - id: ListFaxApplications
    intent: List fax applications
    question: Which fax applications have I set up for sending and receiving faxes?
  - id: CreateFaxApplication
    intent: Create a fax application
    question: How do I set up a new fax application with a webhook URL?
  - id: DeleteFaxApplication
    intent: Delete a fax application
    question: How do I delete a fax application I no longer use?
  - id: GetFaxApplication
    intent: Get a fax application
    question: What settings does a particular fax application have?
  - id: UpdateFaxApplication
    intent: Update a fax application
    question: Can I change the webhook URL of an existing fax application?
  phrasing_ops: 5
  slug: telnyx-programmable-fax-applications-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Programmable fax command operations
  name: Telnyx Programmable Fax Commands API
  phrasing_intents:
  - id: ListFaxes
    intent: List sent and received faxes
    question: Which faxes have I sent or received on my account?
  - id: SendFax
    intent: Send a fax
    question: How do I send a fax from my account?
  - id: DeleteFax
    intent: Delete a fax
    question: Can I delete a fax from my account?
  - id: ViewFax
    intent: Get a fax's status
    question: Has my fax gone through yet?
  - id: CancelFax
    intent: Cancel an outbound fax
    question: Can I cancel a fax that is still queued or sending?
  - id: RefreshFax
    intent: Refresh an expired inbound fax URL
    question: My inbound fax's media URL expired, how do I get a fresh one?
  phrasing_ops: 6
  slug: telnyx-programmable-fax-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage pronunciation dictionaries for text-to-speech synthesis. Dictionaries contain alias items (text replacement) and phoneme items (IPA pronunciation notation) that control how specific words are s
  name: Telnyx Pronunciation Dictionaries API
  phrasing_intents:
  - id: ListPronunciationDicts
    intent: List pronunciation dictionaries
    question: Which pronunciation dictionaries does my organization have?
  - id: CreatePronunciationDict
    intent: Create a pronunciation dictionary
    question: How do I add a custom pronunciation dictionary for my IVR?
  - id: DeletePronunciationDict
    intent: Delete a pronunciation dictionary
    question: How do I permanently remove a pronunciation dictionary?
  - id: GetPronunciationDict
    intent: Get a pronunciation dictionary
    question: How do I look up one pronunciation dictionary by ID?
  - id: UpdatePronunciationDict
    intent: Update a pronunciation dictionary
    question: Can I change the items in an existing pronunciation dictionary?
  phrasing_ops: 5
  slug: telnyx-pronunciation-dictionaries-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Public Internet Gateway operations
  name: Telnyx Public Internet Gateways API
  phrasing_intents:
  - id: ListPublicInternetGateways
    intent: List public internet gateways
    question: Which public internet gateways exist on my account?
  - id: CreatePublicInternetGateway
    intent: Create a public internet gateway
    question: How do I give a network internet egress by creating a public internet gateway?
  - id: DeletePublicInternetGateway
    intent: Delete a public internet gateway
    question: How do I remove internet egress through a public internet gateway?
  - id: GetPublicInternetGateway
    intent: Get a public internet gateway
    question: What are the details of one public internet gateway?
  phrasing_ops: 4
  slug: telnyx-public-internet-gateways-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Mobile push credential management
  name: Telnyx Push Credentials API
  phrasing_intents:
  - id: ListPushCredentials
    intent: List mobile push credentials
    question: Which mobile push credentials are set up on my account?
  - id: CreatePushCredential
    intent: Create a mobile push credential
    question: How do I register a push certificate for delivering mobile push notifications?
  - id: DeletePushCredentialById
    intent: Delete a mobile push credential
    question: How do I remove a push credential I no longer use?
  - id: GetPushCredentialById
    intent: Get a mobile push credential
    question: What type and alias does a specific push credential have?
  phrasing_ops: 4
  slug: telnyx-push-credentials-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Queue commands operations
  name: Telnyx Queue Commands API
  phrasing_intents:
  - id: ListQueues
    intent: List call queues
    question: Which call queues do I have set up?
  - id: CreateQueue
    intent: Create a call queue
    question: How do I create a queue for callers waiting on hold?
  - id: DeleteQueue
    intent: Delete a call queue
    question: How do I permanently delete a queue?
  - id: RetrieveCallQueue
    intent: Get a call queue's details
    question: What configuration does one of my queues have?
  - id: UpdateQueue
    intent: Change a queue's maximum size
    question: How do I change how many calls a queue can hold?
  - id: ListQueueCalls
    intent: List calls in a queue
    question: Which calls are waiting in a particular queue?
  - id: RemoveQueueCall
    intent: Remove an inactive call from a queue
    question: How do I take a hung-up call out of a queue?
  - id: RetrieveCallFromQueue
    intent: Get one call from a queue
    question: What are the details of a specific call in a queue?
  phrasing_ops: 9
  slug: telnyx-queue-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Send RCS messages
  name: Telnyx RCS API
  phrasing_intents:
  - id: SendRCSMessage
    intent: Send an RCS message to a recipient
    question: How do I send a rich RCS message to a customer's phone number?
  - id: GenerateRCSDeeplink
    intent: Generate an RCS deeplink URL
    question: How do I create a deep link that opens an RCS conversation with a customer?
  - id: GenerateRCSDeeplink_2
    intent: Generate an RCS deeplink (legacy path)
    question: Is there an older endpoint that generates an RCS deeplink?
  - id: ListRCSAgents
    intent: List RCS agents on my account
    question: Which RCS agents are available to my account?
  - id: GetRCSAgentById
    intent: Get an RCS agent's configuration
    question: What is the current state of a specific RCS agent?
  - id: UpdateRCSAgentById
    intent: Update an RCS agent's configuration
    question: How do I change the webhook URL on an RCS agent?
  - id: ListRCSCapabilitiesOfAPhoneNumbersBatch
    intent: Check RCS capabilities for many numbers at once
    question: Can I check which RCS features a batch of recipients support in one request?
  - id: ListRCSCapabilitiesOfAPhoneNumber
    intent: Check RCS capabilities for one number
    question: Which RCS features does a specific recipient support?
  phrasing_ops: 9
  slug: telnyx-rcs-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Regions
  name: Telnyx Regions API
  phrasing_intents:
  - id: ListRegions
    intent: List regions and their interfaces
    question: Which regions does Telnyx support and what interfaces does each offer?
  phrasing_ops: 1
  slug: telnyx-regions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Regulatory Requirements
  name: Telnyx Regulatory Requirements API
  phrasing_intents:
  - id: ListRegulatoryRequirementsPhoneNumbers
    intent: Get regulatory requirements for phone numbers
    question: What documentation is required to order a phone number in a given country?
  - id: ListRegulatoryRequirementsPhoneNumbers_2
    intent: Get regulatory requirements for numbers (legacy path)
    question: Which regulatory requirements apply to a batch of phone numbers on the older endpoint?
  - id: ListRegulatoryRequirements
    intent: List regulatory requirements for ordering or porting
    question: What do I need to order a phone number in a specific country?
  phrasing_ops: 3
  slug: telnyx-regulatory-requirements-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Wireless reporting operations
  name: Telnyx Reporting API
  phrasing_intents:
  - id: GetWdrReports
    intent: List wireless detail record reports (legacy path)
    question: How do I list the older legacy wireless detail record reports?
  - id: CreateWdrReport
    intent: Create a wireless detail record report
    question: How do I get a report of wireless data usage for a time period?
  - id: DeleteWdrReport
    intent: Delete a wireless detail record report (legacy path)
    question: How do I permanently delete a legacy wireless detail record report?
  - id: GetWdrReport
    intent: Get a wireless detail record report (legacy path)
    question: How do I check the status of a legacy wireless detail record report?
  - id: GetWdrReports_2
    intent: List wireless detail record reports (new path)
    question: How do I list the newer wireless detail record reports?
  - id: CreateWdrReport_2
    intent: Generate a wireless usage report for SIM cards
    question: Which SIM cards used data last month, and can I get that as a report?
  - id: DeleteWdrReport_2
    intent: Delete a wireless detail records report
    question: How do I delete a wireless detail records report?
  - id: GetWdrReport_2
    intent: Check a wireless detail records report
    question: Has my wireless detail records report finished processing?
  phrasing_ops: 8
  slug: telnyx-reporting-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Ledger billing reports
  name: Telnyx Reports API
  phrasing_intents:
  - id: CreateBillingGroupReport
    intent: Create a ledger billing group report
    question: How do I get a monthly report of ledger activity by billing group?
  - id: GetBillingGroupReport
    intent: Get a ledger billing group report
    question: Has my ledger billing group report finished processing?
  phrasing_ops: 2
  slug: telnyx-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Associate phone numbers with an enterprise for reputation monitoring and retrieve reputation scores
  name: Telnyx Reputation Phone Numbers API
  phrasing_intents:
  - id: ListReputationNumbers
    intent: List phone numbers under reputation monitoring
    question: Which phone numbers in my enterprise are being monitored for reputation?
  - id: AssociateReputationNumbers
    intent: Add phone numbers to reputation monitoring
    question: How do I start monitoring a new phone number's reputation?
  - id: DisassociateReputationNumber
    intent: Stop monitoring a number's reputation
    question: How do I stop tracking a phone number's reputation?
  - id: GetPhoneNumberReputation
    intent: Get reputation data for a phone number
    question: What is the spam risk and maturity score for a monitored number?
  - id: ListReputationNumbersSimplified
    intent: List all reputation numbers across my account
    question: Which phone numbers across all my enterprises are enrolled in reputation monitoring?
  - id: DisassociateReputationNumberSimplified
    intent: Remove a number from reputation monitoring
    question: How do I take a number out of reputation monitoring without an enterprise ID?
  - id: GetPhoneNumberReputationSimplified
    intent: Check a phone number's reputation
    question: Is a given phone number flagged for spam?
  phrasing_ops: 7
  slug: telnyx-reputation-phone-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Requirement Groups
  name: Telnyx Requirement Groups API
  phrasing_intents:
  - id: getExternalRequirement
    intent: Get an action requirement for a sub number order
    question: What does a sub number order's action requirement need before I can fulfill it?
  - id: createExternalRequirement
    intent: Submit ID details for a sub number order requirement
    question: How do I submit a customer's name for mobile ID verification on a sub number order?
  - id: updateNumberOrderPhoneNumberRequirementGroup
    intent: Associate a requirement group with a phone number order
    question: How do I attach a requirement group to a phone number in a number order?
  - id: GetRequirementGroups
    intent: List regulatory requirement groups
    question: Which requirement groups exist for my account?
  - id: CreateRequirementGroup
    intent: Create a regulatory requirement group
    question: How do I create a requirement group for a country and number type?
  - id: DeleteRequirementGroup
    intent: Delete a requirement group
    question: How do I delete a requirement group?
  - id: GetRequirementGroup
    intent: Get a regulatory requirement group
    question: What requirements and approval status does a requirement group have?
  - id: UpdateRequirementGroup
    intent: Update a requirement group's values
    question: How do I change the customer reference on a requirement group?
  phrasing_ops: 10
  slug: telnyx-requirement-groups-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Types of requirements for international numbers and porting orders
  name: Telnyx Requirement Types API
  phrasing_intents:
  - id: ListRequirementTypes
    intent: List documentation requirement types
    question: What kinds of documentation do I need for my account?
  - id: RetrieveRequirementType
    intent: Get a requirement type
    question: What does a specific requirement type describe?
  phrasing_ops: 2
  slug: telnyx-requirement-types-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Requirements for international numbers and porting orders
  name: Telnyx Requirements API
  phrasing_intents:
  - id: ListRequirements
    intent: List document requirements
    question: What documentation is required for a phone number in a given country?
  - id: RetrieveDocumentRequirements
    intent: Get a document requirement
    question: What documentation does a specific requirement type ask for?
  - id: CreateRequirementVersion
    intent: Schedule a future requirement version
    question: How do I schedule a new requirement version that starts later?
  - id: CancelPendingRequirementVersion
    intent: Cancel a pending requirement version
    question: How do I cancel a requirement version that hasn't started yet?
  phrasing_ops: 4
  slug: telnyx-requirements-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms Compositions operations.
  name: Telnyx Room Compositions API
  phrasing_intents:
  - id: ListRoomCompositions
    intent: List room compositions
    question: Which room compositions have been created in a date range?
  - id: CreateRoomComposition
    intent: Create a room composition
    question: How do I create a room composition that combines video from a room session?
  - id: DeleteRoomComposition
    intent: Delete a room composition
    question: Can I delete a room composition I no longer need?
  - id: ViewRoomComposition
    intent: Get a room composition
    question: What is the processing status and download URL of a room composition?
  phrasing_ops: 4
  slug: telnyx-room-compositions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms Participants operations.
  name: Telnyx Room Participants API
  phrasing_intents:
  - id: ListRoomParticipants
    intent: List participants across room sessions
    question: Who joined or left a room session in a given date range?
  - id: ViewRoomParticipant
    intent: View a room participant
    question: When did a specific participant join or leave a room session?
  phrasing_ops: 2
  slug: telnyx-room-participants-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms Recordings operations.
  name: Telnyx Room Recordings API
  phrasing_intents:
  - id: DeleteRoomRecordings
    intent: Delete several room recordings
    question: Can I delete all recordings from a room in one request?
  - id: ListRoomRecordings
    intent: List room recordings
    question: Which recordings were made in a video room?
  - id: DeleteRoomRecording
    intent: Delete a room recording
    question: How do I permanently remove a single video room recording?
  - id: ViewRoomRecording
    intent: Get a room recording
    question: Where do I get the download URL for a room recording?
  phrasing_ops: 4
  slug: telnyx-room-recordings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms Sessions operations.
  name: Telnyx Room Sessions API
  phrasing_intents:
  - id: ListRoomSessions
    intent: List room sessions
    question: Which room sessions have been created on my account?
  - id: ViewRoomSession
    intent: View a room session
    question: What room and lifecycle timestamps does a room session have?
  - id: EndSession
    intent: End a room session
    question: How do I end a room session and kick everyone out?
  - id: KickParticipantInSession
    intent: Kick participants from a room session
    question: Can I kick specific participants out of a room session?
  - id: MuteParticipantInSession
    intent: Mute participants in a room session
    question: How do I mute participants in a room session?
  - id: UnmuteParticipantInSession
    intent: Unmute participants in a room session
    question: How do I unmute participants in a room session?
  - id: RetrieveListRoomParticipants
    intent: List participants in a room session
    question: Who joined a room session and when?
  phrasing_ops: 7
  slug: telnyx-room-sessions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms operations.
  name: Telnyx Rooms API
  phrasing_intents:
  - id: ListRooms
    intent: List video rooms
    question: Which video rooms exist in my account?
  - id: CreateRoom
    intent: Create a video room
    question: How do I create a video room with a maximum number of participants?
  - id: DeleteRoom
    intent: Delete a video room
    question: How do I permanently delete a video room?
  - id: ViewRoom
    intent: View a video room
    question: What are the settings of a specific video room?
  - id: UpdateRoom
    intent: Update a video room
    question: How do I change the participant limit on an existing room?
  - id: RetrieveListRoomSessions
    intent: List sessions in a video room
    question: Which sessions have happened in a video room?
  phrasing_ops: 6
  slug: telnyx-rooms-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Rooms Client Tokens operations.
  name: Telnyx Rooms Client Tokens API
  phrasing_intents:
  - id: CreateRoomClientToken
    intent: Generate a client token to join a room
    question: How do I get a client token so a user can join a Rooms room?
  - id: RefreshRoomClientToken
    intent: Refresh a client token to join a room
    question: Can I renew a client token that's about to expire?
  phrasing_ops: 2
  slug: telnyx-rooms-client-tokens-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Analyze voice AI sessions, costs, and event hierarchies across Telnyx products.
  name: Telnyx Session Analysis API
  phrasing_intents:
  - id: GetSessionAnalysisMetadata
    intent: List session analysis record types
    question: Which record types can I analyze with session analysis?
  - id: GetSessionAnalysisRecordTypeMetadata
    intent: Get session analysis metadata for a record type
    question: What relationships and examples exist for a session analysis record type?
  - id: GetSessionAnalysis
    intent: Get a session analysis tree for an event
    question: How do I see the full session analysis tree for a call control event?
  phrasing_ops: 3
  slug: telnyx-session-analysis-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Observability into Telnyx platform stability and performance.
  name: Telnyx SETI Observability API
  phrasing_intents:
  - id: GetBlackBoxTestResults
    intent: Get SETI black box test results
    question: What did the SETI black box tests find?
  phrasing_ops: 1
  slug: telnyx-seti-observability-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Shared Campaigns API from Telnyx — 4 operation(s) for shared campaigns.
  name: Telnyx Shared Campaigns API
  phrasing_intents:
  - id: GetPartnerCampaignsSharedByUser
    intent: List partner campaigns I shared to Telnyx
    question: Which partner campaigns have I shared with Telnyx?
  - id: GetPartnerCampaignSharingStatus
    intent: Check sharing status of a campaign
    question: Has Telnyx accepted the campaign I shared?
  - id: GetSharedCampaigns
    intent: List accepted shared 10DLC campaigns
    question: What is the full list of 10DLC campaigns Telnyx has accepted from my sharing?
  - id: GetSharedCampaign
    intent: Get a partner campaign
    question: What are the details of a partner campaign?
  - id: UpdateSharedCampaign
    intent: Update a partner campaign's webhook
    question: Can I change the webhook URL on a campaign I shared?
  phrasing_ops: 5
  slug: telnyx-shared-campaigns-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Short codes
  name: Telnyx Short Codes API
  phrasing_intents:
  - id: ListShortCodes
    intent: List short codes
    question: Which short codes does my account own?
  - id: RetrieveShortCode
    intent: Get a short code's settings
    question: What messaging profile is a short code assigned to?
  - id: UpdateShortCode
    intent: Assign a short code to a messaging profile
    question: How do I assign a short code to a messaging profile?
  phrasing_ops: 3
  slug: telnyx-short-codes-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: View SIM card actions, their progress and timestamps using the SIM Card Actions API
  name: Telnyx SIM Card Actions API
  phrasing_intents:
  - id: ListBulkSimCardActions
    intent: List bulk SIM card actions
    question: Which bulk SIM card actions have been run, like deactivating many SIMs at once?
  - id: GetBulkSimCardAction
    intent: Get a bulk SIM card action
    question: What details are recorded for one bulk SIM card action?
  - id: ListSimCardActions
    intent: List SIM card actions
    question: Which actions have been taken on my SIM cards?
  - id: GetSimCardAction
    intent: Get a SIM card action
    question: What happened when a SIM card action was run?
  phrasing_ops: 4
  slug: telnyx-sim-card-actions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SIM Card Group actions operations
  name: Telnyx SIM Card Group Actions API
  phrasing_intents:
  - id: GetSimCardGroupActions
    intent: List SIM card group actions
    question: What actions have been run on my SIM card groups?
  - id: GetSimCardGroupAction
    intent: Get a SIM card group action
    question: What details are available for one SIM card group action?
  phrasing_ops: 2
  slug: telnyx-sim-card-group-actions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SIM Card Groups operations
  name: Telnyx SIM Card Groups API
  phrasing_intents:
  - id: GetAllSimCardGroups
    intent: List SIM card groups
    question: Which SIM card groups do I have?
  - id: CreateSimCardGroup
    intent: Create a SIM card group
    question: How do I group SIM cards with the same data limit?
  - id: DeleteSimCardGroup
    intent: Delete a SIM card group
    question: How do I permanently remove a SIM card group?
  - id: GetSimCardGroup
    intent: Get a SIM card group
    question: What data limit is set on a SIM card group?
  - id: UpdateSimCardGroup
    intent: Update a SIM card group
    question: Can I change the data limit on an existing SIM card group?
  - id: RemoveSimCardGroupPrivateWirelessGateway
    intent: Remove a private wireless gateway from a SIM card group
    question: How do I stop a SIM card group using a private wireless gateway?
  - id: RemoveWirelessBlocklistForSimCardGroup
    intent: Remove a wireless blocklist from a SIM card group
    question: Can I take a SIM card group off a wireless blocklist?
  - id: SetPrivateWirelessGatewayForSimCardGroup
    intent: Assign a private wireless gateway to a SIM card group
    question: How do I route a SIM card group through a private wireless gateway?
  phrasing_ops: 9
  slug: telnyx-sim-card-groups-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SIM Card Orders operations
  name: Telnyx SIM Card Orders API
  phrasing_intents:
  - id: PreviewSimCardOrders
    intent: Preview a SIM card order
    question: How much will a SIM card order cost before I place it?
  - id: GetSimCardOrders
    intent: List SIM card orders
    question: Which SIM card orders have I placed?
  - id: CreateSimCardOrder
    intent: Order physical SIM cards
    question: How do I order physical SIM cards to ship to an address?
  - id: GetSimCardOrder
    intent: Get a SIM card order
    question: What is the status of one SIM card order?
  phrasing_ops: 4
  slug: telnyx-sim-card-orders-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SIM Cards operations
  name: Telnyx SIM Cards API
  phrasing_intents:
  - id: PurchaseESim
    intent: Buy and register eSIMs
    question: How do I buy a batch of eSIMs for my devices?
  - id: RegisterSimCards
    intent: Register SIM cards from codes
    question: How do I register a SIM card using its registration code?
  - id: ListDataUsageNotifications
    intent: List data usage notifications
    question: Which SIM cards have triggered data usage notifications?
  - id: PostSimCardDataUsageNotification
    intent: Set a data usage notification
    question: How do I get an alert when a SIM card hits a data limit?
  - id: DeleteSimCardDataUsageNotifications
    intent: Delete a data usage notification
    question: How do I stop a data usage notification?
  - id: GetSimCardDataUsageNotification
    intent: Get a data usage notification
    question: What threshold does a specific data usage notification use?
  - id: PatchSimCardDataUsageNotification
    intent: Update a data usage notification
    question: Can I change the threshold on an existing data usage notification?
  - id: GetSimCards
    intent: List SIM cards
    question: Which SIM cards do I have registered?
  phrasing_ops: 26
  slug: telnyx-sim-cards-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: SIPREC connectors configuration.
  name: Telnyx SIPREC Connectors API
  phrasing_intents:
  - id: createSiprecConnector
    intent: Create a SIPREC connector
    question: How do I record SIP calls by sending them to a SIPREC server?
  - id: deleteSiprecConnector
    intent: Delete a SIPREC connector
    question: How do I stop recording calls by deleting a SIPREC connector?
  - id: getSiprecConnector
    intent: Get a SIPREC connector
    question: What host and port is a SIPREC connector configured with?
  - id: updateSiprecConnector
    intent: Update a SIPREC connector
    question: How do I change the host of an existing SIPREC connector?
  phrasing_ops: 4
  slug: telnyx-siprec-connectors-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Speech to text batch detail records
  name: Telnyx Speech to Text Batch Reports API
  phrasing_intents:
  - id: getSttRequests
    intent: List legacy Speech to Text batch requests
    question: Which Speech to Text batch report requests have I submitted?
  - id: submitSttRequest
    intent: Request a legacy Speech to Text batch report
    question: How do I get a batch report of Speech to Text results for a date range?
  - id: deleteSttRequest
    intent: Delete a legacy Speech to Text batch request
    question: Can I cancel a legacy Speech to Text batch report request before it runs?
  - id: getSttRequest
    intent: Get a legacy Speech to Text batch request
    question: What filters does a specific legacy STT batch request use?
  - id: getSttRequests_2
    intent: List Speech to Text batch requests (new path)
    question: Can I list Speech to Text batch report requests on the newer reporting path?
  - id: submitSttRequest_2
    intent: Request a Speech to Text batch report (new path)
    question: How do I request a batch report of Speech to Text results on the current reporting path?
  - id: deleteSttRequest_2
    intent: Delete a Speech to Text batch request (new path)
    question: Can I cancel a Speech to Text batch report request on the current reporting path?
  - id: getSttRequest_2
    intent: Get a Speech to Text batch request (new path)
    question: What filters does a specific STT batch request on the new path use?
  phrasing_ops: 8
  slug: telnyx-speech-to-text-batch-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Speech to text command operations
  name: Telnyx Speech To Text over WebSockets API
  phrasing_intents:
  - id: TranscriptionOverWs
    intent: Transcribe live audio over WebSocket
    question: How do I stream live audio and get real-time transcriptions over WebSocket?
  phrasing_ops: 1
  slug: telnyx-speech-to-text-over-websockets-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Speech to text usage reports
  name: Telnyx Speech to text Usage Reports API
  phrasing_intents:
  - id: getSttUsageReportSync
    intent: Get a synchronous speech-to-text usage report
    question: Can I get a speech-to-text usage report for a date range in one call?
  - id: getSttUsageReportSync_2
    intent: Get a legacy speech-to-text usage report
    question: Is there an older endpoint for speech-to-text usage reports?
  phrasing_ops: 2
  slug: telnyx-speech-to-text-usage-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Operations for managing stored payment transactions.
  name: Telnyx Stored Payment Transactions API
  phrasing_intents:
  - id: createStoredPaymentTransaction
    intent: Charge a stored payment method
    question: How do I charge a card I have on file?
  phrasing_ops: 1
  slug: telnyx-stored-payment-transactions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Number lookup usage reports
  name: Telnyx Telco Data Usage Reports API
  phrasing_intents:
  - id: getTelcoDataUsageReports
    intent: List telco data usage reports (legacy)
    question: Can I pull telco data usage reports from the older reporting path?
  - id: submitTelcoDataUsageReport
    intent: Submit a number lookup usage report (legacy path)
    question: How do I request a number lookup usage report for a date range?
  - id: deleteTelcoDataUsageReport
    intent: Delete a number lookup usage report (legacy path)
    question: Can I delete a number lookup usage report I no longer need?
  - id: getTelcoDataUsageReport
    intent: Get a number lookup usage report (legacy path)
    question: How do I download a number lookup usage report I submitted earlier?
  - id: getTelcoDataUsageReports_2
    intent: List telco data usage reports (legacy_reporting)
    question: Can I get the telco data usage reports from the legacy_reporting location?
  - id: submitTelcoDataUsageReport_2
    intent: Submit a number lookup usage report (new path)
    question: How do I submit a number lookup usage report through the new reporting path?
  - id: deleteTelcoDataUsageReport_2
    intent: Delete a number lookup usage report (new path)
    question: Can I delete a number lookup usage report submitted through the new reporting path?
  - id: getTelcoDataUsageReport_2
    intent: Get a number lookup usage report (new path)
    question: How do I fetch a number lookup usage report I submitted through the new reporting path?
  phrasing_ops: 8
  slug: telnyx-telco-data-usage-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Terms of Service agreement endpoints
  name: Telnyx Terms of Service API
  phrasing_intents:
  - id: listTermsOfServiceAgreements
    intent: List the user's ToS agreements
    question: Which version of the Branded Calling ToS has my account agreed to?
  - id: getTermsOfServiceAgreement
    intent: Get one ToS agreement
    question: When did I agree to a specific ToS version?
  - id: agreeToBrandedCallingTos
    intent: Agree to the Branded Calling ToS
    question: How do I accept the Branded Calling Terms of Service?
  - id: getTermsOfServiceInfo
    intent: Get ToS versions and URLs
    question: What is the current version of the Branded Calling ToS?
  - id: agreeNumberReputationTermsOfService
    intent: Agree to the phone number reputation ToS
    question: How do I agree to the phone number reputation terms of service?
  - id: getTermsOfServiceStatus
    intent: Check ToS agreement status
    question: Has my account agreed to the current Branded Calling ToS?
  phrasing_ops: 6
  slug: telnyx-terms-of-service-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: TeXML Applications operations
  name: Telnyx TeXML Applications API
  phrasing_intents:
  - id: FindTexmlApplications
    intent: List TeXML applications
    question: Which TeXML applications are set up for my voice calls?
  - id: CreateTexmlApplication
    intent: Create a TeXML application
    question: How do I create a TeXML application that serves voice XML instructions?
  - id: DeleteTexmlApplication
    intent: Delete a TeXML application
    question: How do I permanently delete a TeXML application?
  - id: GetTexmlApplication
    intent: Retrieve a TeXML application
    question: What are the settings of one TeXML application?
  - id: UpdateTexmlApplication
    intent: Update a TeXML application
    question: Can I change the voice URL on an existing TeXML application?
  phrasing_ops: 5
  slug: telnyx-texml-applications-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: TeXML REST Commands
  name: Telnyx TeXML REST Commands API
  phrasing_intents:
  - id: GetTexmlCalls
    intent: List TeXML calls
    question: Which TeXML calls were made to a particular number?
  - id: InitiateTexmlCall
    intent: Start an outbound TeXML call
    question: How do I dial a number and play TeXML instructions over it?
  - id: GetTexmlCall
    intent: Get a TeXML call
    question: What is the status of a specific TeXML call?
  - id: UpdateTexmlCall
    intent: Update a TeXML call
    question: How do I change the TeXML instructions a call is following mid-call?
  - id: FetchTeXMLCallRecordings
    intent: List recordings of a TeXML call
    question: Which recordings exist for a TeXML call?
  - id: StartTeXMLCallRecording
    intent: Start recording a TeXML call
    question: How do I record a TeXML call?
  - id: UpdateTeXMLCallRecording
    intent: Update a TeXML call recording
    question: How do I stop recording a TeXML call?
  - id: StartTeXMLSiprecSession
    intent: Start a SIPREC session on a TeXML call
    question: How do I record a TeXML call with SIPREC?
  phrasing_ops: 35
  slug: telnyx-texml-rest-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Text to speech streaming command operations
  name: Telnyx Text To Speech Commands API
  phrasing_intents:
  - id: TextToSpeechOverWs
    intent: Stream text to speech over WebSocket
    question: Can I stream text to speech over WebSocket in real time?
  - id: generateSpeech
    intent: Generate speech from text
    question: How do I turn text into audio with a single request?
  - id: listVoices
    intent: List available text-to-speech voices
    question: Which text-to-speech voices are available?
  phrasing_ops: 3
  slug: telnyx-text-to-speech-commands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Traffic Policy Profiles operations
  name: Telnyx Traffic Policy Profiles API
  phrasing_intents:
  - id: GetTrafficPolicyProfiles
    intent: List traffic policy profiles
    question: Which traffic policy profiles have I created?
  - id: CreateTrafficPolicyProfile
    intent: Create a traffic policy profile
    question: How do I limit bandwidth for a traffic policy profile?
  - id: GetTrafficPolicyProfileServices
    intent: List services usable in traffic policy profiles
    question: Which PCEF services can I use in a traffic policy profile?
  - id: DeleteTrafficPolicyProfile
    intent: Delete a traffic policy profile
    question: How do I permanently remove a traffic policy profile?
  - id: GetTrafficPolicyProfile
    intent: Get a traffic policy profile
    question: What services and domains does a specific traffic policy profile cover?
  - id: UpdateTrafficPolicyProfile
    intent: Update a traffic policy profile
    question: Can I change the bandwidth limit on an existing traffic policy profile?
  - id: GetTrafficPolicyProfiles_2
    intent: List traffic policy profiles with filters
    question: Which traffic policy profiles exist for my account?
  - id: CreateTrafficPolicyProfile_2
    intent: Create a traffic policy profile
    question: How do I limit bandwidth for a group of PCEF services?
  phrasing_ops: 12
  slug: telnyx-traffic-policy-profiles-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: UAC connection operations
  name: Telnyx UAC Connections API
  phrasing_intents:
  - id: ListUacConnections
    intent: List UAC connections
    question: Which PBX connections have I set up as UAC connections?
  - id: CreateUacConnection
    intent: Create a UAC connection
    question: How do I register Telnyx to my PBX when it can't register outbound?
  - id: DeleteUacConnection
    intent: Delete a UAC connection
    question: How do I remove a UAC connection I no longer use?
  - id: RetrieveUacConnection
    intent: Get a UAC connection
    question: What SIP domain and settings does one of my UAC connections use?
  - id: UpdateUacConnection
    intent: Update a UAC connection
    question: Can I change the SIP domain or username of an existing UAC connection?
  - id: CheckUacConnectionRegistrationStatus
    intent: Check a UAC connection's registration status
    question: Is my PBX currently registered to a UAC connection?
  phrasing_ops: 6
  slug: telnyx-uac-connections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Usage data reporting across Telnyx products
  name: Telnyx Usage Reports (BETA) API
  phrasing_intents:
  - id: GetUsageReports
    intent: Get product usage reports (BETA)
    question: How much did I use each Telnyx product last month?
  - id: ListUsageReportsOptions
    intent: List usage report options (BETA)
    question: Which products can I get usage reports for?
  phrasing_ops: 2
  slug: telnyx-usage-reports-beta-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The User Bundles API from Telnyx — 5 operation(s) for user bundles.
  name: Telnyx User Bundles API
  phrasing_intents:
  - id: GetUserBundles
    intent: List user bundles on my account
    question: Which phone number bundles are active on my account?
  - id: CreateUserBundlesBulk
    intent: Create several user bundles at once
    question: How do I bulk-create user bundles for my account?
  - id: GetUnusedUserBundles
    intent: List user bundles not in use
    question: Which user bundles on my account are still unused?
  - id: DeactivateUserBundle
    intent: Deactivate a user bundle
    question: How do I deactivate a user bundle I no longer need?
  - id: GetUserBundleById
    intent: Get a user bundle by ID
    question: What are the details of one user bundle on my account?
  - id: GetUserBundleResources
    intent: List the resources of a user bundle
    question: Which phone numbers are in a given user bundle?
  phrasing_ops: 6
  slug: telnyx-user-bundles-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: User-defined tags for Telnyx resources
  name: Telnyx User Tags API
  phrasing_intents:
  - id: GetUserTags
    intent: List user tags on the account
    question: What user tags are defined on my account?
  phrasing_ops: 1
  slug: telnyx-user-tags-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for working with UserAddress records. UserAddress records are stored addresses that users can use for non-emergency-calling purposes, such as for shipping addresses for orders of wireless S
  name: Telnyx UserAddresses API
  phrasing_intents:
  - id: FindUserAddress
    intent: List user addresses (user_addresses path)
    question: Which addresses are stored under the user_addresses path?
  - id: CreateUserAddress
    intent: Create a user address (user_addresses path)
    question: How do I add a shipping address through the user_addresses path?
  - id: GetUserAddress
    intent: Retrieve a user address (user_addresses path)
    question: What are the details of a user address from the user_addresses path?
  - id: FindUserAddress_2
    intent: List my account's user addresses
    question: Where can I see all the addresses saved on my Telnyx account?
  - id: CreateUserAddress_2
    intent: Create a user address (user/addresses path)
    question: How do I add a shipping address through the user/addresses path?
  - id: GetUserAddress_2
    intent: Retrieve a user address (user/addresses path)
    question: What are the details of a user address from the user/addresses path?
  phrasing_ops: 6
  slug: telnyx-useraddresses-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage your tollfree verification requests
  name: Telnyx Verification Requests API
  phrasing_intents:
  - id: GetVerificationStatusHistory
    intent: List a tollfree verification request's status history
    question: What status changes has a tollfree verification request gone through?
  - id: ListVerificationRequests
    intent: List tollfree verification requests
    question: Which tollfree verification requests have I submitted?
  - id: SubmitVerificationRequest
    intent: Submit a tollfree verification request
    question: How do I get a tollfree number verified for text messaging?
  - id: DeleteVerificationRequest
    intent: Delete a tollfree verification request
    question: Can I delete a tollfree verification request?
  - id: GetVerificationRequest
    intent: Get a tollfree verification request
    question: What is the current status of a tollfree verification request?
  - id: UpdateVerificationRequest
    intent: Update a tollfree verification request
    question: How do I correct a mistake on a tollfree verification request?
  - id: GetVerificationStatusHistory_2
    intent: Track status changes of a toll-free verification request
    question: What status changes has my toll-free number verification gone through?
  phrasing_ops: 7
  slug: telnyx-verification-requests-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Verified Numbers operations
  name: Telnyx Verified Numbers API
  phrasing_intents:
  - id: ListVerifiedNumbers
    intent: List verified phone numbers
    question: Which phone numbers have I verified on my account?
  - id: CreateVerifiedNumber
    intent: Request verification for a phone number
    question: How do I verify a new phone number?
  - id: DeleteVerifiedNumber
    intent: Remove a verified number
    question: How do I remove a verified number from my account?
  - id: GetVerifiedNumber
    intent: Retrieve a verified number
    question: What are the details of one verified number?
  - id: VerifyVerificationCode
    intent: Submit the verification code
    question: How do I confirm the code I received for a verified number?
  phrasing_ops: 5
  slug: telnyx-verified-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Two factor authentication API
  name: Telnyx Verify API
  phrasing_intents:
  - id: ListVerifications
    intent: List verifications for a phone number
    question: Which verification attempts have been made for a given phone number?
  - id: VerifyVerificationCodeByPhoneNumber
    intent: Verify a code submitted by phone number
    question: How do I accept a verification code a user typed in for a phone number?
  - id: CreateVerificationCall
    intent: Start a phone call verification
    question: How do I send a verification code by phone call?
  - id: CreateFlashcallVerification
    intent: Send a flash call verification
    question: Can I have a caller ID flash call deliver the verification code?
  - id: CreateVerificationSms
    intent: Start an SMS verification
    question: How do I send a verification code by text message?
  - id: CreateWhatsappVerification
    intent: Start a WhatsApp verification
    question: How do I send a verification code over WhatsApp?
  - id: RetrieveVerification
    intent: Get a verification record
    question: What channel, phone number and status does a verification have?
  - id: VerifyVerificationCodeById
    intent: Verify a code against a verification ID
    question: How do I accept a code against a verification record by its ID?
  phrasing_ops: 16
  slug: telnyx-verify-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Virtual Cross Connect operations
  name: Telnyx Virtual Cross Connects API
  phrasing_intents:
  - id: ListVirtualCrossConnects
    intent: List virtual cross connects
    question: Which virtual cross connects exist on my account?
  - id: CreateVirtualCrossConnect
    intent: Create a virtual cross connect
    question: How do I create a virtual cross connect to AWS or GCE?
  - id: ListVirtualCrossConnectCoverage
    intent: List cloud coverage for a location
    question: Which cloud regions can I provision a virtual cross connect in?
  - id: DeleteVirtualCrossConnect
    intent: Delete a virtual cross connect
    question: How do I remove a virtual cross connect from my account?
  - id: GetVirtualCrossConnect
    intent: Retrieve a virtual cross connect
    question: What are the details of one virtual cross connect?
  - id: UpdateVirtualCrossConnect
    intent: Update a virtual cross connect
    question: How do I enable or disable the primary circuit of a virtual cross connect?
  - id: ListVirtualCrossConnectCoverage_2
    intent: List cloud coverage for a location (legacy)
    question: Is there an older endpoint that shows cloud coverage for a location?
  phrasing_ops: 7
  slug: telnyx-virtual-cross-connects-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Voice Channels
  name: Telnyx Voice Channels API
  phrasing_intents:
  - id: GetChannelZones
    intent: List non-US voice channels
    question: How many non-US voice channels does my account have?
  - id: PatchChannelZone
    intent: Change non-US voice channel capacity
    question: How do I increase the number of simultaneous calls to my non-US numbers?
  - id: ListInboundChannels
    intent: List inbound voice channels
    question: Which inbound channels are available for my account?
  - id: UpdateOutboundChannels
    intent: Update inbound voice channel capacity
    question: How do I handle more simultaneous inbound calls to US numbers?
  - id: GetAllNumbersChannelZones
    intent: List all numbers using channel billing
    question: Which phone numbers on my account use channel billing?
  - id: GetNumbersChannelZones
    intent: List numbers using channel billing in a zone
    question: Which numbers in a specific zone use channel billing?
  phrasing_ops: 6
  slug: telnyx-voice-channels-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Capture and manage voice identities as clones for use in text-to-speech synthesis.
  name: Telnyx Voice Clones API
  phrasing_intents:
  - id: listVoiceClones
    intent: List voice clones
    question: Which voice clones exist in my account?
  - id: createVoiceClone
    intent: Clone a voice design
    question: How do I turn a voice design into a clone?
  - id: createVoiceCloneFromUpload
    intent: Create a voice clone from an audio file
    question: Can I upload an audio file to create a voice clone?
  - id: deleteVoiceClone
    intent: Delete a voice clone
    question: How do I permanently delete a voice clone?
  - id: updateVoiceClone
    intent: Rename or reclassify a voice clone
    question: Can I change the name or language of a voice clone?
  - id: getVoiceCloneSample
    intent: Download a voice clone's sample
    question: Can I download the audio sample used to create a voice clone?
  phrasing_ops: 6
  slug: telnyx-voice-clones-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create and manage AI-generated voice designs using natural language prompts.
  name: Telnyx Voice Designs API
  phrasing_intents:
  - id: listVoiceDesigns
    intent: List my voice designs
    question: Which TTS voice designs have I created?
  - id: createVoiceDesign
    intent: Create or add a version to a voice design
    question: Can I add a new version to an existing voice design?
  - id: deleteVoiceDesign
    intent: Delete a voice design
    question: How do I permanently delete a voice design?
  - id: getVoiceDesign
    intent: Get a voice design
    question: What prompt and text does a voice design use?
  - id: updateVoiceDesign
    intent: Rename a voice design
    question: Can I rename a voice design?
  - id: getVoiceDesignSample
    intent: Download a voice design sample
    question: Can I download a WAV sample of a voice design?
  - id: deleteVoiceDesignVersion
    intent: Delete one version of a voice design
    question: How do I remove an old version of a voice design?
  phrasing_ops: 7
  slug: telnyx-voice-designs-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Voicemail API
  name: Telnyx Voicemail API
  phrasing_intents:
  - id: GetVoicemail
    intent: Get a phone number's voicemail settings
    question: Is voicemail enabled on a phone number?
  - id: UpdateVoicemail
    intent: Update a phone number's voicemail settings
    question: Can I change the voicemail PIN on a number?
  - id: CreateVoicemail
    intent: Enable voicemail on a phone number
    question: How do I turn on voicemail for a phone number?
  phrasing_ops: 3
  slug: telnyx-voicemail-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The WDR Detail Reports API from Telnyx — 1 operation(s) for wdr detail reports.
  name: Telnyx WDR Detail Reports API
  phrasing_intents:
  - id: GetPaginatedWdrs
    intent: List wireless detail records
    question: Can I pull wireless detail records for a date range?
  phrasing_ops: 1
  slug: telnyx-wdr-detail-reports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Webhooks operations
  name: Telnyx Webhooks API
  phrasing_intents:
  - id: GetWebhookDeliveries
    intent: List webhook deliveries
    question: Which webhook deliveries failed to reach my endpoint?
  - id: GetWebhookDelivery
    intent: Get a webhook delivery
    question: What status and attempts did a specific webhook delivery have?
  phrasing_ops: 2
  slug: telnyx-webhooks-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage Whatsapp business accounts
  name: Telnyx Whatsapp Business Accounts API
  phrasing_intents:
  - id: ListWabas
    intent: List WhatsApp Business Accounts (v2)
    question: Which WhatsApp Business Accounts are linked to my Telnyx account?
  - id: deleteWaba
    intent: Delete a WhatsApp Business Account (v2)
    question: How do I unlink a WhatsApp Business Account from Telnyx?
  - id: GetSingleWaba
    intent: Get a WhatsApp Business Account (v2)
    question: What is the status of one WhatsApp Business Account?
  - id: ListWabaPhones
    intent: List phone numbers on a WABA (v2)
    question: Which phone numbers are registered under a WhatsApp Business Account?
  - id: GetWabaSettings
    intent: Get a WABA's settings (v2)
    question: What timezone and webhook settings does a WhatsApp Business Account have?
  - id: PatchWabaSettings
    intent: Update a WABA's settings (v2)
    question: How do I change the timezone or webhook URL of a WhatsApp Business Account?
  - id: GetWhatsappUserData
    intent: Get WhatsApp user-data settings
    question: Where are WhatsApp signup events sent for my account?
  - id: PatchWhatsappUserData
    intent: Update WhatsApp user-data settings
    question: How do I set the webhook URL for WhatsApp signup events?
  phrasing_ops: 14
  slug: telnyx-whatsapp-business-accounts-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage Whatsapp message templates
  name: Telnyx Whatsapp Message Templates API
  phrasing_intents:
  - id: ListWhatsappTemplates
    intent: List WhatsApp message templates (v2)
    question: Which WhatsApp message templates does my account own?
  - id: PostWhatsappTemplate
    intent: Create a WhatsApp message template (v2)
    question: How do I create a WhatsApp template for a WhatsApp Business Account?
  - id: DeleteWhatsappTemplate
    intent: Delete a WhatsApp message template (v2)
    question: Can I permanently delete a v2 WhatsApp template?
  - id: GetWhatsappTemplate
    intent: Get a WhatsApp message template (v2)
    question: What language and review state does a v2 WhatsApp template have?
  - id: PatchWhatsappTemplate
    intent: Update a WhatsApp message template (v2)
    question: Can I change the category of a v2 WhatsApp template?
  - id: ListWhatsappTemplates_2
    intent: List WhatsApp message templates (legacy)
    question: Which WhatsApp templates exist for my WhatsApp Business Accounts?
  - id: PostWhatsappTemplate_2
    intent: Create a WhatsApp message template (legacy)
    question: How do I create a WhatsApp template through the legacy endpoint?
  - id: DeleteWhatsappTemplate_2
    intent: Delete a WhatsApp message template (legacy)
    question: Can I delete a legacy WhatsApp template?
  phrasing_ops: 10
  slug: telnyx-whatsapp-message-templates-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Send Whatsapp messages
  name: Telnyx Whatsapp messaging API
  phrasing_intents:
  - id: SendWhatsappMessage
    intent: Send a WhatsApp message
    question: How do I send a WhatsApp message to a customer?
  phrasing_ops: 1
  slug: telnyx-whatsapp-messaging-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage Whatsapp phone numbers
  name: Telnyx Whatsapp Phone Numbers API
  phrasing_intents:
  - id: InitializeWhatsappVerification
    intent: Start WhatsApp number verification (v2)
    question: How do I verify a WhatsApp number for a WhatsApp Business Account?
  - id: ListWhatsappPhoneNumbers
    intent: List WhatsApp phone numbers (v2)
    question: Which WhatsApp numbers are linked to my account?
  - id: DeleteWhatsappPhoneNumber
    intent: Remove a WhatsApp number (v2)
    question: How do I unlink a WhatsApp number from my account?
  - id: GetWhatsappPhoneNumber
    intent: Get a WhatsApp phone number (v2)
    question: What is the status of a WhatsApp number?
  - id: GetWhatsappCallingSettings
    intent: Get WhatsApp calling settings (v2)
    question: Is WhatsApp calling enabled on a number?
  - id: PatchWhatsappCallingSettings
    intent: Enable or disable WhatsApp calling (v2)
    question: Can I turn WhatsApp calling on or off for a number?
  - id: GetWhatsappConversationWindow
    intent: Check the WhatsApp conversation window (v2)
    question: Is the 24-hour WhatsApp conversation window open with a number?
  - id: GetWhatsappConversationalComponents
    intent: Get WhatsApp conversational components (v2)
    question: What ice breakers and commands are set up for a WhatsApp number?
  phrasing_ops: 32
  slug: telnyx-whatsapp-phone-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: WireGuard Interface operations
  name: Telnyx WireGuard Interfaces API
  phrasing_intents:
  - id: ListWireguardInterfaces
    intent: List WireGuard interfaces
    question: Which WireGuard interfaces exist on my account?
  - id: CreateWireguardInterface
    intent: Create a WireGuard interface
    question: How do I create a WireGuard interface in a specific region?
  - id: DeleteWireguardInterface
    intent: Delete a WireGuard interface
    question: How do I delete a WireGuard interface?
  - id: GetWireguardInterface
    intent: Get a WireGuard interface
    question: What are the details of one WireGuard interface?
  - id: ListWireguardPeers
    intent: List WireGuard peers
    question: Which WireGuard peers do I have?
  - id: CreateWireguardPeer
    intent: Create a WireGuard peer
    question: How do I add a peer to a WireGuard interface?
  - id: DeleteWireguardPeer
    intent: Delete a WireGuard peer
    question: How do I delete a WireGuard peer?
  - id: GetWireguardPeer
    intent: Get a WireGuard peer
    question: What are the details of one WireGuard peer?
  phrasing_ops: 10
  slug: telnyx-wireguard-interfaces-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Wireless Blocklists operations
  name: Telnyx Wireless Blocklists API
  phrasing_intents:
  - id: WirelessBlocklistsGetAll
    intent: List values for a wireless blocklist type
    question: Which country codes can I block on my wireless gateway?
  - id: GetWirelessBlocklistsGateways
    intent: List wireless blocklists
    question: Which wireless blocklists have I created?
  - id: CreateWirelessBlocklist
    intent: Create a wireless blocklist
    question: How do I prevent SIMs from connecting to certain countries?
  - id: DeleteWirelessBlocklist
    intent: Delete a wireless blocklist
    question: How do I permanently remove a wireless blocklist?
  - id: GetWirelessBlocklist
    intent: Get a wireless blocklist
    question: What values are in one of my wireless blocklists?
  - id: UpdateWirelessBlocklist
    intent: Update a wireless blocklist
    question: Can I change the values in an existing wireless blocklist?
  phrasing_ops: 6
  slug: telnyx-wireless-blocklists-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Regions for wireless services
  name: Telnyx Wireless Regions API
  phrasing_intents:
  - id: WirelessRegionsGetAll
    intent: List wireless regions for a product
    question: Which wireless regions are available for a given product?
  phrasing_ops: 1
  slug: telnyx-wireless-regions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Operations for x402 cryptocurrency payment transactions. Fund your Telnyx account using USDC stablecoin payments via the x402 protocol.
  name: Telnyx x402 Payment Transactions API
  phrasing_intents:
  - id: settleX402Payment
    intent: Settle an x402 payment (legacy path)
    question: How do I settle an x402 payment using the legacy /x402/credit_account path?
  - id: listX402Payments
    intent: List x402 payment transactions
    question: Which x402 payments have I made?
  - id: getX402Payment
    intent: Get an x402 payment transaction
    question: What are the details of one x402 payment?
  - id: createX402Quote
    intent: Create an x402 payment quote (legacy path)
    question: How do I get a quote to fund a USD amount over x402?
  - id: postV2X402CreditAccount
    intent: Settle an x402 payment (v2 path)
    question: How do I settle an x402 payment with the v2 API?
  - id: postV2X402CreditAccountQuote
    intent: Create an x402 payment quote (v2 path)
    question: How do I create an x402 payment quote with the v2 API?
  phrasing_ops: 6
  slug: telnyx-x402-payment-transactions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Callbacks
  name: Telnyx Callbacks API
  slug: telnyx-callbacks-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: IP operations
  name: Telnyx I Ps API
  phrasing_intents:
  - id: ListIps
    intent: List IP records
    question: Which IP addresses are assigned to my connections?
  - id: CreateIp
    intent: Assign an IP to a connection
    question: How do I assign an IP address to an IP connection?
  - id: DeleteIp
    intent: Remove an IP record
    question: Can I permanently remove an IP record from its connection?
  - id: RetrieveIp
    intent: Get an IP record
    question: What connection and port does a given IP record use?
  - id: UpdateIp
    intent: Change an IP record's port
    question: Can I change the port used by an existing IP record?
  phrasing_ops: 5
  slug: telnyx-ips-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create and manage logical collections of your Telnyx data, tune retrieval settings, manage sources, and run collection-scoped semantic search.
  name: Telnyx AI Collections API
  phrasing_intents:
  - id: ListCollections
    intent: List AI collections
    question: Which AI collections exist in my organization?
  - id: CreateCollection
    intent: Create an AI collection
    question: How do I create a new AI collection for my organization?
  - id: GetCollectionBySlug
    intent: Get an AI collection by slug
    question: How do I look up an AI collection using its slug?
  - id: DeleteCollection
    intent: Delete an AI collection
    question: How do I delete an AI collection?
  - id: GetCollection
    intent: Get an AI collection by UUID
    question: Can I fetch an AI collection using its UUID?
  - id: UpdateCollection
    intent: Rename or redescribe an AI collection
    question: Can I rename an existing AI collection?
  - id: GetCollectionSettings
    intent: Get an AI collection's retrieval settings
    question: What retrieval settings does my AI collection use?
  - id: UpdateCollectionSettings
    intent: Partially update an AI collection's retrieval settings
    question: Can I change just one retrieval setting on a collection?
  phrasing_ops: 14
  slug: telnyx-ai-collections-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Anthropic Messages API from Telnyx — 1 operation(s) for anthropic messages.
  name: Telnyx Anthropic Messages API
  phrasing_intents:
  - id: create_anthropic_message
    intent: Send a prompt to an Anthropic-compatible model
    question: How do I send a prompt to a model that speaks the Anthropic Messages API?
  phrasing_ops: 1
  slug: telnyx-anthropic-messages-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: 'Agentic (bot) signup for Telnyx accounts. An AI agent solves a reverse-CAPTCHA challenge designed to be easy for LLMs and hard for humans, registers an account, and signs in by consuming a magic link '
  name: Telnyx Bot Signup API
  phrasing_intents:
  - id: createBotChallenge
    intent: Issue a bot challenge for signup
    question: How do I get a CAPTCHA-like challenge to gate my bot signup?
  - id: createBotSession
    intent: Open a bot signup session from a magic link
    question: How do I turn a magic link token into an API session?
  - id: createBotSignup
    intent: Register a freemium account through bot signup
    question: How do I complete the agentic signup flow for a freemium account?
  - id: resendBotSignupMagicLink
    intent: Resend a bot signup magic link
    question: How do I get the magic link sent again after bot signup?
  phrasing_ops: 4
  slug: telnyx-bot-signup-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage CloudFS filesystems — JuiceFS-compatible filesystems backed by Telnyx Cloud Storage
  name: Telnyx cloudfs filesystems API
  phrasing_intents:
  - id: ListCloudfsFilesystems
    intent: List CloudFS filesystems
    question: Which CloudFS filesystems exist in my organization?
  - id: CreateCloudfsFilesystem
    intent: Create a CloudFS filesystem
    question: How do I create a CloudFS filesystem to store call recordings?
  - id: DeleteCloudfsFilesystem
    intent: Delete a CloudFS filesystem
    question: How do I permanently delete a CloudFS filesystem?
  - id: GetCloudfsFilesystem
    intent: Get a CloudFS filesystem
    question: What status is my CloudFS filesystem in?
  - id: UpdateCloudfsFilesystem
    intent: Rename a CloudFS filesystem
    question: Can I rename an existing CloudFS filesystem?
  - id: RotateCloudfsMetaToken
    intent: Rotate a CloudFS metadata token
    question: How do I rotate the metadata access token for a CloudFS filesystem?
  phrasing_ops: 6
  slug: telnyx-cloudfs-filesystems-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Read messages from the Telnyx vetting team and reply with clarifying information.
  name: Telnyx Comments API
  phrasing_intents:
  - id: listCommentsSimple
    intent: List comments on a directory
    question: What comments have been left on a directory?
  - id: createCommentSimple
    intent: Comment on a directory
    question: How do I reply to reviewer notes on a directory?
  phrasing_ops: 2
  slug: telnyx-comments-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Page content retrieval for URLs.
  name: Telnyx Contents API
  phrasing_intents:
  - id: CreateWebSearchContents
    intent: Retrieve clean page content from URLs
    question: How do I get clean HTML or Markdown from a list of web pages?
  phrasing_ops: 1
  slug: telnyx-contents-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Semantic vector search over ingested conversation history records with multi-region fan-out.
  name: Telnyx Conversation Histories API
  phrasing_intents:
  - id: SearchConversationHistories
    intent: Search conversation histories by keyword
    question: Can I find conversation history records that mention a customer's name?
  phrasing_ops: 1
  slug: telnyx-conversation-histories-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Beta API for evaluating shared context with typed questions and structured answers using Flash or Pro.
  name: Telnyx Decision Models API
  phrasing_intents:
  - id: create_typesafe_systemone
    intent: Evaluate decision models with TypeSafe System One
    question: How do I get a decision model to answer a set of questions over state?
  phrasing_ops: 1
  slug: telnyx-decision-models-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Submit and manage the two business references and one financial reference that vouch for a DIR. References are contacted to confirm the business identity during vetting.
  name: Telnyx DIR References API
  phrasing_intents:
  - id: listDirReferences
    intent: List a Direct Inward Dialing account's references
    question: What business and financial references have I submitted for my Direct Inward Dialing account?
  - id: submitDirReferences
    intent: Submit references for a Direct Inward Dialing account
    question: How do I submit the two business and one financial reference for my Direct Inward Dialing account?
  - id: updateDirReference
    intent: Update one reference on a Direct Inward Dialing account
    question: Can I change a reference's phone number after a call has been dialed?
  phrasing_ops: 3
  slug: telnyx-dir-references-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: A Display Identity Record (DIR) is the verified calling identity (display name, logo, call reasons) shown to recipients on outbound calls.
  name: Telnyx Display Identity Records API
  phrasing_intents:
  - id: listAllDirs
    intent: List every display identity record across all enterprises
    question: Which display identity records do I own across all my enterprises?
  - id: deleteDirSimple
    intent: Request deletion of a display identity record
    question: How do I stop a display identity record from serving branded calls?
  - id: getDirByIdSimple
    intent: Get a display identity record
    question: What is the status and expiry of one display identity record?
  - id: updateDirSimple
    intent: Edit a display identity record
    question: Can I change the display name or call reasons on a DIR?
  - id: listDirBpoAuthorizations
    intent: List BPO authorizations on a DIR
    question: Which business process outsourcers are authorized on a display identity record?
  - id: renderDirBpoLoa
    intent: Render the BPO authorization letter for a DIR
    question: How do I generate a Letter of Authorization for an approved BPO on a DIR?
  - id: renderDirLoa
    intent: Render the branded calling letter of authorization for a DIR
    question: How do I generate a Letter of Authorization for a display identity record?
  - id: submitDirSimple
    intent: Submit a display identity record for vetting
    question: How do I send a DIR through the vetting process?
  phrasing_ops: 10
  slug: telnyx-display-identity-records-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: DNS verification records for email domains
  name: Telnyx Email Domain DNS Records API
  phrasing_intents:
  - id: listEmailDomainDnsRecords
    intent: List DNS records for an email domain
    question: What TXT and MX records does Telnyx need for my email domain?
  - id: verifyEmailDomainDnsRecords
    intent: Verify DNS records for an email domain
    question: Are my published DNS records correct for this email domain?
  phrasing_ops: 2
  slug: telnyx-email-domain-dns-records-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Email domain CRUD operations
  name: Telnyx Email Domains API
  phrasing_intents:
  - id: listEmailDomains
    intent: List email sending domains
    question: Which domains have I registered for sending email?
  - id: createEmailDomain
    intent: Register a domain for email sending
    question: How do I register a new domain so I can send email from it?
  - id: rotateEmailDomainDKIMKey
    intent: Rotate a domain's DKIM key
    question: How do I rotate the DKIM key for an email domain?
  - id: deleteEmailDomain
    intent: Delete an email domain
    question: How do I delete an email domain I no longer send from?
  - id: getEmailDomain
    intent: Get an email domain
    question: What are the current settings of one of my email domains?
  - id: updateEmailDomain
    intent: Update an email domain's settings
    question: How do I change the DMARC policy on an existing email domain?
  - id: getEmailDomainHealth
    intent: Check an email domain's health
    question: Is my email domain verified and usable for sending?
  phrasing_ops: 7
  slug: telnyx-email-domains-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Create, list, retrieve, update, delete, and send unsent draft messages belonging to an agent inbox.
  name: Telnyx Email Drafts API
  phrasing_intents:
  - id: ListEmailDrafts
    intent: List unsent email drafts
    question: Which emails are still drafts in my inbox?
  - id: CreateEmailDraft
    intent: Create an unsent email draft
    question: How do I start writing an email without sending it yet?
  - id: DeleteEmailDraft
    intent: Delete an unsent email draft
    question: Can I permanently delete an email draft I no longer need?
  - id: GetEmailDraft
    intent: Retrieve an email draft
    question: What does a particular unsent draft contain?
  - id: PatchEmailDraft
    intent: Partially update an email draft
    question: Can I change just the subject of a draft without resending it?
  - id: UpdateEmailDraft
    intent: Replace an email draft's content
    question: Can I overwrite all the fields of an existing draft?
  - id: SendEmailDraft
    intent: Send an email draft
    question: How do I send an email that I've been writing as a draft?
  - id: CreateEmailReplyDraft
    intent: Create a draft reply to an email
    question: Can I reply to an inbound email and keep the reply as a draft?
  phrasing_ops: 8
  slug: telnyx-email-drafts-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve account-level email events and event statistics.
  name: Telnyx Email Events API
  phrasing_intents:
  - id: ListEmailEvents
    intent: List email events
    question: Which emails bounced or were rejected in my account?
  - id: GetEmailEventStats
    intent: Get email event counts and rates
    question: What are my email delivery rates over a time range?
  phrasing_ops: 2
  slug: telnyx-email-events-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create and manage agent inboxes, retrieve inbound messages and threads, and reply to or forward messages.
  name: Telnyx Email Inboxes API
  phrasing_intents:
  - id: ListEmailInboxes
    intent: List email inboxes
    question: Which inbound email inboxes does my account have?
  - id: CreateEmailInbox
    intent: Create an inbound email inbox
    question: How do I create an inbox so inbound emails can arrive?
  - id: DeleteEmailInbox
    intent: Delete an email inbox
    question: How do I delete an email inbox I no longer need?
  - id: GetEmailInbox
    intent: Get an email inbox
    question: What are the details of one email inbox?
  - id: RemoveEmailInboxFilterEntries
    intent: Remove sender entries from an inbox filter
    question: How do I take a sender off my email inbox's allowlist or blocklist?
  - id: ListEmailInboxFilters
    intent: List an inbox's sender filters
    question: Which senders are allowed or blocked on an inbox?
  - id: AddEmailInboxFilterEntries
    intent: Add sender filter entries to an inbox
    question: How do I add a sender to an inbox's allowlist?
  - id: ReplaceEmailInboxFilters
    intent: Replace an inbox's sender filters
    question: How do I overwrite both the allowlist and blocklist of an inbox at once?
  phrasing_ops: 19
  slug: telnyx-email-inboxes-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Send and manage email messages. Legacy `/v2/emails` routes are aliases for these endpoints.
  name: Telnyx Email Messages API
  phrasing_intents:
  - id: DeleteEmailMessagesByAddress
    intent: Delete all emails sent to or from an address
    question: How do I delete every email sent from a specific address?
  - id: ListEmailMessages
    intent: List email messages
    question: Which emails have been sent from a particular address?
  - id: CreateEmailMessage
    intent: Send an email message
    question: How do I send an email to a recipient?
  - id: CreateEmailMessageBatch
    intent: Send a batch of email messages
    question: Can I send many emails in one request?
  - id: ListEmailMessageEvents
    intent: List events for an email message
    question: Did a particular email get delivered or bounce?
  - id: ListEmailMessageRecipients
    intent: List delivery status for an email's recipients
    question: Which recipients of an email were delivered, bounced or deferred?
  - id: GetEmailMessageRecipient
    intent: Get one recipient's delivery state
    question: Did a specific recipient of an email actually receive it?
  - id: CancelScheduledEmailMessage
    intent: Cancel a scheduled email
    question: How do I stop an email that is scheduled to go out?
  phrasing_ops: 11
  slug: telnyx-email-messages-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Async CSV import of competitor suppression lists.
  name: Telnyx Email Suppression Imports API
  phrasing_intents:
  - id: createEmailBlockImport
    intent: Import a CSV of email addresses to block
    question: How do I block a list of email addresses from my account?
  - id: showEmailBlockImport
    intent: Check an email block import job
    question: Has my email block import finished?
  phrasing_ops: 2
  slug: telnyx-email-suppression-imports-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Recipient suppression records (`/v2/email_blocks`).
  name: Telnyx Email Suppressions API
  phrasing_intents:
  - id: listEmailBlocks
    intent: List email suppressions
    question: Which email addresses are blocked from receiving my mail?
  - id: createEmailBlock
    intent: Block an email address from being sent to
    question: How do I stop a particular recipient from getting my email?
  - id: exportEmailBlocks
    intent: Export email suppressions as CSV
    question: Can I download all my email blocks as a CSV file?
  - id: deleteEmailBlock
    intent: Remove an email suppression
    question: How do I unblock an email address I blocked by mistake?
  - id: showEmailBlock
    intent: Get one email suppression
    question: What are the details of a specific email block?
  - id: listEmailBlockEvents
    intent: List audit events for an email block
    question: Who changed an email block and when?
  phrasing_ops: 6
  slug: telnyx-email-suppressions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create, list, retrieve, update, delete, and render Liquid email templates.
  name: Telnyx Email Templates API
  phrasing_intents:
  - id: ListEmailTemplates
    intent: List email templates
    question: What email templates have I saved for sending transactional mail?
  - id: CreateEmailTemplate
    intent: Create an email template
    question: How do I save a reusable email template with a subject and body?
  - id: DeleteEmailTemplate
    intent: Delete an email template
    question: How do I permanently delete an email template I no longer send?
  - id: GetEmailTemplate
    intent: Get an email template
    question: What subject and body does a particular email template have?
  - id: UpdateEmailTemplate
    intent: Update an email template
    question: Can I change just the subject of an existing email template?
  - id: ReplaceEmailTemplate
    intent: Replace an email template
    question: How do I overwrite an email template's subject and body in one call?
  - id: RenderEmailTemplate
    intent: Render an email template with variables
    question: How do I preview how an email template will look with real data?
  phrasing_ops: 7
  slug: telnyx-email-templates-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Account-wide conversation threads across every inbox, for agents operating many inboxes at once.
  name: Telnyx Email Threads API
  phrasing_intents:
  - id: ListEmailThreads
    intent: List email threads across inboxes
    question: How do I see every email conversation in my account in one call?
  - id: GetEmailThread
    intent: Get an email thread and its messages
    question: How do I read one email thread and its messages?
  phrasing_ops: 2
  slug: telnyx-email-threads-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Named groups and group-scoped suppressions.
  name: Telnyx Email Unsubscribe Groups API
  phrasing_intents:
  - id: listUnsubscribeGroups
    intent: List email unsubscribe groups
    question: Which unsubscribe groups exist for my account?
  - id: createUnsubscribeGroup
    intent: Create an email unsubscribe group
    question: How do I create a group for suppressing certain email categories?
  - id: deleteUnsubscribeGroup
    intent: Delete an email unsubscribe group
    question: How do I delete an unsubscribe group that still has active suppressions?
  - id: showUnsubscribeGroup
    intent: Retrieve an email unsubscribe group
    question: What are the details of one unsubscribe group?
  - id: updateUnsubscribeGroup
    intent: Update an email unsubscribe group
    question: Can I rename an existing unsubscribe group?
  - id: listGroupSuppressions
    intent: List email suppressions in a group
    question: Which email addresses are suppressed in a given unsubscribe group?
  - id: addGroupSuppression
    intent: Suppress an email address in a group
    question: How do I suppress a recipient from emails sent to a specific unsubscribe group?
  - id: removeGroupSuppression
    intent: Remove an email suppression from a group
    question: How do I lift the suppression on a recipient in an unsubscribe group?
  phrasing_ops: 8
  slug: telnyx-email-unsubscribe-groups-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Validate email addresses synchronously or in asynchronous batches.
  name: Telnyx Email Validations API
  phrasing_intents:
  - id: CreateEmailValidation
    intent: Validate a single email address
    question: How do I check whether a single email address is deliverable?
  - id: CreateEmailValidationBatch
    intent: Validate many email addresses in a batch
    question: Can I validate up to 1,000 email addresses at once?
  - id: GetEmailValidationBatch
    intent: Get a batch email validation job
    question: What is the status of my batch email validation job?
  phrasing_ops: 3
  slug: telnyx-email-validations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Verify ownership of a DIR's authorizer email. A short code is emailed and confirmed; the email must be verified before references can be submitted.
  name: Telnyx Email Verification API
  phrasing_intents:
  - id: getDirEmailVerificationStatus
    intent: Check whether a directory's authorizer email is verified
    question: Has the authorizer email on my directory been verified yet?
  - id: requestDirEmailVerification
    intent: Email a verification code to a directory's authorizer
    question: How do I send a 6-digit code to the authorizer email of a directory?
  - id: confirmDirEmailVerification
    intent: Confirm a directory's email verification code
    question: How do I confirm the 6-digit code I received for a directory?
  - id: requestEnterpriseEmailVerification
    intent: Email a verification code to an enterprise's contact email
    question: How do I verify the contact email on an enterprise account?
  - id: confirmEnterpriseEmailVerification
    intent: Confirm an enterprise's email verification code
    question: How do I confirm the 6-digit code sent to an enterprise's contact email?
  phrasing_ops: 5
  slug: telnyx-email-verification-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Per-domain webhook endpoints with event subscriptions
  name: Telnyx Email Webhooks API
  phrasing_intents:
  - id: listEmailDomainWebhooks
    intent: List webhooks on an email domain
    question: Which webhook subscriptions exist for an email domain?
  - id: createEmailDomainWebhook
    intent: Subscribe an email domain to events
    question: How do I get email events delivered to my own HTTPS endpoint?
  - id: deleteEmailDomainWebhook
    intent: Delete an email domain webhook
    question: How do I stop an email domain from sending events to a webhook?
  - id: getEmailDomainWebhook
    intent: Get an email domain webhook
    question: What URL and events does a specific email domain webhook have?
  - id: updateEmailDomainWebhook
    intent: Change an email domain webhook's URL or events
    question: Can I point an existing email webhook at a new URL?
  phrasing_ops: 5
  slug: telnyx-email-webhooks-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The functions API from Telnyx — 5 operation(s) for functions.
  name: Telnyx Functions API
  phrasing_intents:
  - id: GetComputeFunctionLogs
    intent: Read a function's runtime and invocation logs
    question: How do I see what my function printed to stdout and stderr?
  - id: DeleteComputeFunctionLogExport
    intent: Stop exporting a function's logs
    question: How do I stop my function's logs going to an external destination?
  - id: GetComputeFunctionLogExport
    intent: Get a function's log export configuration
    question: Where are my function's logs being sent?
  - id: SetComputeFunctionLogExport
    intent: Export a function's logs to an OTLP endpoint
    question: How do I stream my function's logs to my own collector?
  - id: GetComputeFunctionMetricAggregates
    intent: Get aggregate metrics for a function
    question: What are the average latency and CPU usage of my function?
  - id: ListComputeFunctionRevisions
    intent: List a function's ship history
    question: Which versions of my function have been shipped?
  - id: GetComputeFunctionShipInspection
    intent: Inspect the latest function ship
    question: Has my function's latest ship succeeded?
  phrasing_ops: 7
  slug: telnyx-functions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Trademark or impersonation claims filed against your DIR. Customers may contest a claim with supporting evidence.
  name: Telnyx Infringement Claims API
  phrasing_intents:
  - id: listInfringementClaimsForDir
    intent: List trademark claims against a Direct Inward Dialing number
    question: What copyright or trademark claims have been filed against my Direct Inward Dialing number?
  - id: updateDirInfringement
    intent: Resolve an infringement claim against a DIR
    question: How do I get a suspended Direct Inward Dialing number back into vetting?
  - id: getInfringementClaim
    intent: Get one infringement claim
    question: What does a specific infringement claim against my DIR say?
  - id: contestInfringementClaim
    intent: Contest an infringement claim
    question: How do I dispute a trademark claim filed against my Direct Inward Dialing number?
  phrasing_ops: 4
  slug: telnyx-infringement-claims-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Read and write keys within a KV namespace
  name: Telnyx kv keys API
  phrasing_intents:
  - id: ListKvKeys
    intent: List keys in a KV namespace
    question: Which keys are stored in my KV namespace?
  - id: DeleteKvKey
    intent: Delete a key
    question: How do I remove a key from a KV namespace?
  - id: GetKvKey
    intent: Get a key's value
    question: How do I read the stored value of a key?
  - id: PutKvKey
    intent: Set a key's value
    question: How do I store raw data under a key?
  phrasing_ops: 4
  slug: telnyx-kv-keys-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage KV storage namespaces
  name: Telnyx kv namespaces API
  phrasing_intents:
  - id: ListKvNamespaces
    intent: List key-value storage namespaces
    question: Which key-value namespaces exist in my organization?
  - id: CreateKvNamespace
    intent: Create a key-value namespace
    question: How do I create a new key-value namespace for storing data?
  - id: DeleteKvNamespace
    intent: Delete a key-value namespace
    question: How do I delete a key-value namespace and all its keys?
  - id: GetKvNamespace
    intent: Get a key-value namespace
    question: What is the provisioning status of a KV namespace?
  phrasing_ops: 4
  slug: telnyx-kv-namespaces-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Machine payment (MPP) account-credit operations. Fund your Telnyx account programmatically from a machine or agent using the Machine Payment Protocol, an HTTP-402 flow settled via Stripe or Tempo.
  name: Telnyx Machine Payments API
  phrasing_intents:
  - id: createMachinePaymentAccountCredit
    intent: Credit an account with machine payments
    question: How do I credit an account balance with machine payments?
  phrasing_ops: 1
  slug: telnyx-machine-payments-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Send real-time speech and chat actions to an active meeting session.
  name: Telnyx Meeting Session Actions API
  phrasing_intents:
  - id: sendChatMeetingSession
    intent: Send a chat message to a meeting session
    question: How do I send a chat message into a meeting session?
  - id: speakMeetingSession
    intent: Speak text into a meeting session
    question: How do I make a bot speak text in a meeting session?
  - id: stopSpeakingMeetingSession
    intent: Stop text-to-speech playback in a meeting session
    question: How do I stop a bot from speaking in a meeting?
  phrasing_ops: 3
  slug: telnyx-meeting-session-actions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Create and retrieve asynchronous summaries and action-item artifacts.
  name: Telnyx Meeting Session Artifacts API
  phrasing_intents:
  - id: listMeetingSessionArtifacts
    intent: List artifacts for a meeting session
    question: What summaries, action items or decisions have been generated for a meeting session?
  - id: createMeetingSessionArtifact
    intent: Generate a meeting session artifact
    question: How do I get a summary of a meeting session?
  - id: retrieveMeetingSessionArtifact
    intent: Get one meeting session artifact
    question: How do I fetch a single meeting session artifact by ID?
  phrasing_ops: 3
  slug: telnyx-meeting-session-artifacts-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Read lifecycle events, transcript segments, and recordings for a meeting session.
  name: Telnyx Meeting Session Data API
  phrasing_intents:
  - id: listMeetingSessionEvents
    intent: List events stored for a meeting session
    question: What stored events happened during a meeting session?
  - id: deleteMeetingSessionRecordingMedia
    intent: Delete the aggregate recording media of a meeting
    question: How do I delete the combined recording media of a meeting without deleting the meeting itself?
  - id: listMeetingSessionRecordings
    intent: List recordings of a meeting session
    question: Which recordings exist for a meeting session?
  - id: listMeetingSessionTranscript
    intent: List transcript segments of a meeting
    question: What did participants say in a meeting, as a transcript?
  phrasing_ops: 4
  slug: telnyx-meeting-session-data-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Outbound webhook deliveries for meeting session events.
  name: Telnyx Meeting Session Webhooks API
  slug: telnyx-meeting-session-webhooks-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create, list, retrieve, update, and stop meeting sessions.
  name: Telnyx Meeting Sessions API
  phrasing_intents:
  - id: listMeetingSessions
    intent: List meeting sessions
    question: Which bots are scheduled to join meetings?
  - id: createMeetingSession
    intent: Schedule a bot to join a meeting
    question: How do I get a bot to join a meeting at a specific time?
  - id: deleteMeetingSession
    intent: Stop a meeting session
    question: How do I stop a bot from joining a meeting without deleting the session record?
  - id: retrieveMeetingSession
    intent: Get a meeting session
    question: What state is a particular meeting session in?
  - id: updateMeetingSession
    intent: Reschedule a scheduled meeting session
    question: Can I reschedule a bot's meeting time after creating the session?
  phrasing_ops: 5
  slug: telnyx-meeting-sessions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Write memories into a profile and recall them.
  name: Telnyx Memory API
  phrasing_intents:
  - id: IngestSession
    intent: Store a session's messages into a profile
    question: How do I store a call transcript into a memory profile?
  - id: RecallMemories
    intent: Recall a profile's memories ranked by relevance
    question: What memories does a profile hold for a given question?
  - id: RememberFact
    intent: Store a fact as written
    question: How do I store a single fact without extracting anything from it?
  - id: GetProfileSummary
    intent: Get a profile's precomputed summary
    question: What is the precomputed summary of a memory profile?
  phrasing_ops: 4
  slug: telnyx-memory-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Namespaces API from Telnyx — 2 operation(s) for namespaces.
  name: Telnyx Namespaces API
  phrasing_intents:
  - id: ListNamespaces
    intent: List AI memory namespaces
    question: Which AI memory namespaces exist in my organization?
  - id: CreateNamespace
    intent: Create an AI memory namespace
    question: How do I create a new namespace for AI memories?
  - id: DeleteNamespace
    intent: Delete an AI memory namespace
    question: How do I delete a namespace and everything in it?
  phrasing_ops: 3
  slug: telnyx-namespaces-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Noise suppression engines that can be selected when configuring noise suppression on voice connections.
  name: Telnyx Noise Suppression Engines API
  phrasing_intents:
  - id: listNoiseSuppressionEngines
    intent: List noise suppression engines
    question: Which noise suppression engines can I use on my calls?
  phrasing_ops: 1
  slug: telnyx-noise-suppression-engines-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Whether a write has finished.
  name: Telnyx Operations API
  phrasing_intents:
  - id: GetMemoryOperation
    intent: Check a memory write operation
    question: Has my memory write finished?
  phrasing_ops: 1
  slug: telnyx-operations-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Phone numbers are submitted to Telnyx for vetting in batches. Batches group all numbers added in a single request under the same Letter of Authorization.
  name: Telnyx Phone Number Batches API
  phrasing_intents:
  - id: listDirPhoneNumberBatchesSimplified
    intent: List phone number batches for a directory
    question: Which phone number batches have I submitted under a directory?
  - id: getDirPhoneNumberBatchSimplified
    intent: Get a phone number batch
    question: How do I check the status of one phone number batch?
  phrasing_ops: 2
  slug: telnyx-phone-number-batches-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Associate phone numbers with a verified DIR so calls from those numbers carry the DIR's display identity.
  name: Telnyx Phone Numbers API
  phrasing_intents:
  - id: deleteDirPhoneNumbersSimplified
    intent: Deregister phone numbers from a Direct Routing brand
    question: How do I remove phone numbers from a Direct Routing brand?
  - id: listDirPhoneNumbersSimplified
    intent: List phone numbers on a Direct Routing brand
    question: Which phone numbers are registered under my Direct Routing brand?
  - id: addDirPhoneNumbersSimplified
    intent: Register phone numbers under a Direct Routing brand
    question: How do I add phone numbers to a Direct Routing brand?
  phrasing_ops: 3
  slug: telnyx-phone-numbers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Public pricing operations
  name: Telnyx Pricing API
  phrasing_intents:
  - id: listPricingProducts
    intent: List the product catalog
    question: What products does Telnyx offer for SIP trunking and SMS?
  - id: getProductPricing
    intent: Get pricing for a product
    question: What are the per-country rates for a given product?
  phrasing_ops: 2
  slug: telnyx-pricing-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage RCS agent registration, testing, verification, and launch.
  name: Telnyx RCS Agents API
  phrasing_intents:
  - id: ListRcsAgents
    intent: List RCS agents
    question: Which RCS agents does my organization have?
  - id: CreateRcsAgent
    intent: Create an RCS agent draft
    question: How do I create an RCS agent draft under a brand?
  - id: RetrieveRcsAgent
    intent: Get an RCS agent's status and approvals
    question: What carrier approvals and test devices does my RCS agent have?
  - id: UpdateRcsAgent
    intent: Update an RCS agent draft
    question: Can I change an RCS agent's configuration before it is submitted?
  - id: ListRcsAgentCarrierApprovals
    intent: List carrier approvals for an RCS agent
    question: Has my RCS agent been approved by each carrier?
  - id: LaunchRcsAgent
    intent: Launch an RCS agent to carriers
    question: How do I submit an RCS agent's campaign and testing for launch?
  - id: SubmitRcsAgent
    intent: Submit an RCS agent for provisioning
    question: How do I start provisioning an RCS agent's basic configuration?
  - id: ListRcsAgentTestDevices
    intent: List test devices on an RCS agent
    question: Which test numbers are attached to my RCS agent?
  phrasing_ops: 10
  slug: telnyx-rcs-agents-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Manage the legal business entities that operate RCS agents.
  name: Telnyx RCS Brands API
  phrasing_intents:
  - id: ListRcsBrands
    intent: List RCS brands
    question: Which RCS brands does my organization own?
  - id: CreateRcsBrand
    intent: Create an RCS brand draft
    question: How do I start an RCS brand for my business?
  - id: RetrieveRcsBrand
    intent: Get an RCS brand and its status
    question: What is the current lifecycle status of an RCS brand?
  - id: UpdateRcsBrand
    intent: Update an RCS brand draft
    question: Can I edit an RCS brand draft before submitting it?
  - id: SubmitRcsBrand
    intent: Submit an RCS brand for review
    question: How do I start the external review of an RCS brand?
  phrasing_ops: 5
  slug: telnyx-rcs-brands-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: 'Static reference values the API accepts: call reasons, document types, rejection types.'
  name: Telnyx Reference Data API
  phrasing_intents:
  - id: listCallReasons
    intent: List call reason phrases for DIR
    question: What call reason phrases are accepted for a caller ID registration?
  - id: validateCallReasons
    intent: Check DIR call reasons before submission
    question: Will my DIR call reasons be rejected for being too generic?
  - id: listDocumentTypes
    intent: List DIR document types
    question: Which document types can I attach to a caller ID registration?
  phrasing_ops: 3
  slug: telnyx-reference-data-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Phone-number reputation monitoring (spam-score lookup and tracking).
  name: Telnyx Reputation API
  phrasing_intents:
  - id: disableReputationSettings
    intent: Disable phone number reputation
    question: Can I turn off phone number reputation for my enterprise?
  - id: getReputationSettings
    intent: Get phone number reputation settings
    question: Is phone number reputation enabled for my enterprise?
  - id: enableReputationSettings
    intent: Enable phone number reputation
    question: How do I turn on phone number reputation for my enterprise?
  - id: updateReputationFrequency
    intent: Change the reputation refresh frequency
    question: Can I make reputation data refresh more often?
  - id: replaceReputationLoa
    intent: Replace the reputation Letter of Authorization
    question: Can I swap the LOA document on my reputation settings?
  - id: generateReputationLoa
    intent: Generate a reputation Letter of Authorization
    question: Can I download a Letter of Authorization for phone number reputation?
  - id: listReputationNumbers
    intent: List reputation-monitored numbers
    question: Which phone numbers are being monitored for reputation?
  - id: associateReputationNumbers
    intent: Register numbers for reputation monitoring
    question: How do I register my outbound phone numbers for reputation monitoring?
  phrasing_ops: 17
  slug: telnyx-reputation-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Deep research with citations and async task polling.
  name: Telnyx Research API
  phrasing_intents:
  - id: CreateWebSearchResearch
    intent: Start a deep web research task
    question: How do I get a synthesized answer with citations for a research question?
  - id: GetWebSearchResearchStatus
    intent: Check a research task's status
    question: Has my asynchronous research task finished?
  phrasing_ops: 2
  slug: telnyx-research-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: How a namespace's summaries are written.
  name: Telnyx Settings API
  phrasing_intents:
  - id: GetNamespaceSettings
    intent: Get a namespace's AI summary settings
    question: What summary instructions are set for a namespace?
  - id: UpdateNamespaceSettings
    intent: Set a namespace's AI summary settings
    question: How do I change the AI summary instructions for a namespace?
  phrasing_ops: 2
  slug: telnyx-settings-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: What a profile stored, and what its memories came from.
  name: Telnyx Sources API
  phrasing_intents:
  - id: ListMemorySources
    intent: List a profile's stored sources
    question: Which sessions and remembered facts has a profile stored?
  - id: ForgetSource
    intent: Forget a stored source
    question: How do I delete a session or remembered fact from a profile?
  - id: GetMemorySource
    intent: Read one stored source
    question: What was stored in a particular source?
  phrasing_ops: 3
  slug: telnyx-sources-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Discover available speech-to-text providers, models, and supported languages.
  name: Telnyx Speech To Text Capabilities API
  phrasing_intents:
  - id: listSttProviders
    intent: List supported speech-to-text providers
    question: Which STT providers and models does Telnyx support?
  phrasing_ops: 1
  slug: telnyx-speech-to-text-capabilities-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Daily and monthly spend limits per product. A limit applies to the organization of the authenticated user, or to the user's own account when they belong to no organization; every user of the organizat
  name: Telnyx Spend Limits API
  phrasing_intents:
  - id: listSpendLimits
    intent: List spend limits per product
    question: What is my spend limit and how much have I used so far for each product?
  - id: createSpendLimit
    intent: Create a spend limit for a product and period
    question: How do I cap what a product can spend in a billing period when no limit exists yet?
  - id: deleteSpendLimit
    intent: Remove a spend limit
    question: How do I remove a spend limit so a product is no longer capped?
  - id: updateSpendLimit
    intent: Change an existing spend limit
    question: How do I raise an existing spend limit?
  phrasing_ops: 4
  slug: telnyx-spend-limits-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage SQL databases and run SQL against them
  name: Telnyx sql databases API
  phrasing_intents:
  - id: ListSqlDatabases
    intent: List SQL databases
    question: Which SQL databases exist in my organization?
  - id: CreateSqlDatabase
    intent: Create a SQL database
    question: How do I create a SQL database for my app?
  - id: DeleteSqlDatabase
    intent: Delete a SQL database
    question: How do I delete a SQL database and its data?
  - id: GetSqlDatabase
    intent: Get a SQL database's status
    question: Has my SQL database finished provisioning?
  - id: QuerySqlDatabase
    intent: Run SQL against a SQL database
    question: How do I run a SQL query against a SQL database?
  phrasing_ops: 5
  slug: telnyx-sql-databases-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Retrieve raw Voice SDK call report stats payloads for WebRTC call troubleshooting.
  name: Telnyx Voice SDK Stats API
  phrasing_intents:
  - id: ListVoiceSdkCallReports
    intent: List Voice SDK call reports
    question: What call reports are stored for my Voice SDK calls?
  - id: GetVoiceSdkCallReport
    intent: Retrieve a Voice SDK call report
    question: How do I get the raw call report for one Voice SDK call?
  phrasing_ops: 2
  slug: telnyx-voice-sdk-stats-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Real-time web search returning structured, LLM-ready JSON results.
  name: Telnyx Web Search API
  phrasing_intents:
  - id: CreateWebSearch
    intent: Search the web and return structured results
    question: Can I get the latest news about a topic from the web in real time?
  phrasing_ops: 1
  slug: telnyx-web-search-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The x402 API from Telnyx — 3 operation(s) for x402.
  name: Telnyx X402 API
  phrasing_intents:
  - id: x402_v1ChatCompletions
    intent: Pay-per-call chat completions over x402
    question: How do I send a chat message to an open-weight model without an API key?
  - id: x402_v1AudioSpeech
    intent: Pay-per-call text-to-speech over x402
    question: How do I turn text into speech without a Telnyx API key?
  - id: x402_v1AudioTranscriptions
    intent: Pay-per-call speech-to-text over x402
    question: How do I transcribe an audio file to text without an API key?
  phrasing_ops: 3
  slug: telnyx-x402-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: 'Execute browser actions: navigate, observe, click, fill, select, press, scroll, wait_for, screenshot, batch.'
  name: Telnyx Actions API
  phrasing_intents:
  - id: ExecuteBrowserAction
    intent: Execute actions on a browser session
    question: How do I click or fill a form with actions on a browser session?
  - id: GetBrowserAction
    intent: Get the result of a browser action
    question: Did a browser action in my session finish, and what did it return?
  phrasing_ops: 2
  slug: telnyx-actions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage and report AI Gateway traffic.
  name: Telnyx AI Gateway API
  phrasing_intents:
  - id: get_ai_gateway_spend_events
    intent: List per-request token spend
    question: How much did my AI gateway token requests cost per request?
  - id: get_ai_gateway_spend_summary
    intent: Summarize gateway token spend
    question: What is my total token spend grouped by day?
  - id: list_token_groups
    intent: List AI gateway token groups
    question: Which token groups exist for my AI gateway?
  - id: create_token_groups
    intent: Create an AI gateway token group
    question: How do I cap token spend per user or group?
  - id: delete_token_groups
    intent: Revoke an AI gateway token group
    question: How do I revoke a token group and its keys at once?
  - id: get_token_groups
    intent: Get an AI gateway token group
    question: What models and rate limits does a token group allow?
  - id: patch_token_groups
    intent: Update an AI gateway token group
    question: Can I change the models allowed in a token group?
  - id: list_token_keys
    intent: List AI gateway token keys
    question: Which token keys exist for my AI gateway?
  phrasing_ops: 14
  slug: telnyx-ai-gateway-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 5
  description: Test agents, evaluator scenarios, metrics, and run results for the AI test framework.
  name: Telnyx AI Tests API
  phrasing_intents:
  - id: list_scheduled_test_jobs
    intent: List scheduled AI test jobs
    question: Which AI test jobs are scheduled to run on my AI assistant?
  - id: create_scheduled_test_job
    intent: Schedule AI test scenarios
    question: How do I run my AI assistant's scenarios on a cron schedule?
  - id: delete_scheduled_test_job
    intent: Delete a scheduled test job
    question: How do I stop a scheduled AI test job from running?
  - id: retrieve_scheduled_test_job
    intent: Get a scheduled test job
    question: What cron schedule and scenarios does a scheduled test job use?
  - id: update_scheduled_test_job
    intent: Update a scheduled test job
    question: Can I change the cron schedule of an existing scheduled test job?
  - id: list_test_agents
    intent: List AI test agents
    question: What AI test agents have I created to drive simulated callers?
  - id: create_test_agent
    intent: Create an AI test agent
    question: How do I wrap an AI assistant so simulated callers can test it?
  - id: delete_test_agent
    intent: Delete an AI test agent
    question: How do I remove a test agent I no longer use?
  phrasing_ops: 34
  slug: telnyx-ai-tests-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Download screenshots and other artifacts.
  name: Telnyx Artifacts API
  phrasing_intents:
  - id: DownloadBrowserArtifact
    intent: Download a browser session artifact
    question: How do I download the actual file behind a browser session artifact?
  - id: GetBrowserArtifact
    intent: Get a browser session artifact's metadata
    question: What metadata is stored for a browser session artifact?
  phrasing_ops: 2
  slug: telnyx-artifacts-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Create and manage real-time AI avatars
  name: Telnyx Avatars API
  phrasing_intents:
  - id: list_avatars_public_avatars_get
    intent: List stock and custom avatars
    question: Which stock and custom avatars can my organization use?
  - id: create_avatar_public_avatars_post
    intent: Create a custom avatar
    question: How do I upload a custom avatar image?
  - id: get_avatar_public_avatars__avatar_id__get
    intent: Get an avatar
    question: What image and voice does a specific avatar have?
  - id: update_avatar_public_avatars__avatar_id__patch
    intent: Rename a custom avatar
    question: Can I rename a custom avatar I already uploaded?
  phrasing_ops: 4
  slug: telnyx-avatars-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Create, list, get, and close browser sessions.
  name: Telnyx Browser Sessions API
  phrasing_intents:
  - id: ListBrowserSessions
    intent: List browser sessions
    question: Which browser sessions are running for my organization?
  - id: CreateBrowserSession
    intent: Create a browser session
    question: How do I create an isolated browser session with a policy?
  - id: CloseBrowserSession
    intent: Close a browser session
    question: How do I release the resources of a ready browser session?
  - id: GetBrowserSession
    intent: Get a browser session's status
    question: What is the current status of a browser session?
  phrasing_ops: 4
  slug: telnyx-browser-sessions-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Purchase and manage dedicated sending IP addresses for your Telnyx email traffic.
  name: Telnyx Dedicated IPs API
  phrasing_intents:
  - id: listDedicatedIps
    intent: List dedicated sending IPs
    question: Which dedicated sending IPs does my account own?
  - id: createDedicatedIp
    intent: Purchase a dedicated sending IP
    question: How do I buy a dedicated sending IP for my account?
  - id: deleteDedicatedIp
    intent: Release a dedicated sending IP
    question: How do I release a dedicated sending IP back to Telnyx?
  - id: getDedicatedIp
    intent: Retrieve a dedicated IP
    question: What is the warm-up state and DNS checklist for one dedicated IP?
  - id: updateDedicatedIp
    intent: Move or pause a dedicated IP's warm-up
    question: Can I move a dedicated IP to another pool?
  - id: completeDedicatedIpWarmup
    intent: Manually complete a dedicated IP's warm-up
    question: How do I mark a dedicated IP as fully warmed up early?
  - id: pauseDedicatedIpWarmup
    intent: Pause an IP warm-up
    question: How do I put a dedicated IP warm-up on hold?
  - id: resumeDedicatedIpWarmup
    intent: Resume a paused dedicated IP warm-up
    question: Can I resume a dedicated IP's paused warm-up ramp?
  phrasing_ops: 9
  slug: telnyx-dedicated-ips-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Group dedicated IPs into pools for sending.
  name: Telnyx IP Pools API
  phrasing_intents:
  - id: listIpPools
    intent: List dedicated IP pools
    question: Which dedicated IP pools does my account have?
  - id: createIpPool
    intent: Create a dedicated IP pool
    question: How do I create a dedicated IP pool for sending email?
  - id: deleteIpPool
    intent: Delete a dedicated IP pool
    question: What happens to IPs when I delete their pool?
  - id: getIpPool
    intent: Retrieve a dedicated IP pool
    question: What IPs are in a particular IP pool?
  - id: updateIpPool
    intent: Rename or reassign an IP pool
    question: How do I rename an existing IP pool?
  - id: addIpToPool
    intent: Add a dedicated IP to a pool
    question: How do I add a dedicated IP to an IP pool?
  - id: removeIpFromPool
    intent: Remove a dedicated IP from a pool
    question: What happens to an IP when it is removed from its pool?
  phrasing_ops: 7
  slug: telnyx-ip-pools-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Routes on a Network that send a CIDR to a next hop, such as a tunnel.
  name: Telnyx Network Routes API
  phrasing_intents:
  - id: ListNetworkRoutes
    intent: List a network's route table
    question: Which CIDR routes are configured on my network?
  - id: CreateNetworkRoute
    intent: Add a static route to a network
    question: How do I send traffic on a network to a subnet behind a tunnel?
  - id: DeleteNetworkRoute
    intent: Delete a static network route
    question: How do I stop traffic going through a route I added?
  - id: GetNetworkRoute
    intent: Get a network route
    question: What next hop does a specific route use?
  phrasing_ops: 4
  slug: telnyx-network-routes-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Generic payment connector configuration.
  name: Telnyx Pay Connectors API
  phrasing_intents:
  - id: listPayConnectors
    intent: List payment connectors
    question: Which payment connectors are configured in my organization?
  - id: createPayConnector
    intent: Create a generic payment connector
    question: How do I add a new generic payment connector to my organization?
  - id: deletePayConnector
    intent: Delete a payment connector
    question: Can I delete a payment connector I no longer use?
  - id: getPayConnector
    intent: Retrieve a payment connector
    question: What type and mode is a particular payment connector?
  - id: updatePayConnector
    intent: Update a generic payment connector
    question: How do I change the mode of an existing payment connector?
  phrasing_ops: 5
  slug: telnyx-pay-connectors-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: Inspect Stateful Actor types
  name: Telnyx stateful actors API
  phrasing_intents:
  - id: GetComputeActor
    intent: Get a stateful actor type
    question: How do I look up a stateful actor type by its ID?
  phrasing_ops: 1
  slug: telnyx-stateful-actors-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Tailscale Subnet Router operations
  name: Telnyx Tailscale Subnet Routers API
  phrasing_intents:
  - id: ListTailscaleSubnetRouters
    intent: List Tailscale subnet routers
    question: Which Tailscale subnet routers exist on my account?
  - id: CreateTailscaleSubnetRouter
    intent: Create a Tailscale subnet router
    question: How do I connect a network to my Tailscale tailnet with a subnet router?
  - id: DeleteTailscaleSubnetRouter
    intent: Delete a Tailscale subnet router
    question: How do I remove a subnet router from my network?
  - id: GetTailscaleSubnetRouter
    intent: Get a Tailscale subnet router
    question: What are the details of one Tailscale subnet router?
  - id: UpdateTailscaleSubnetRouter
    intent: Rename or change a subnet router's routes
    question: Can I change the advertised routes of an existing subnet router?
  phrasing_ops: 5
  slug: telnyx-tailscale-subnet-routers-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Tunnels connect a Network to hosts behind a tunnel process within the user's network.
  name: Telnyx Tunnels API
  phrasing_intents:
  - id: ListTunnels
    intent: List tunnels on the account
    question: Which tunnels are on my account and what status are they in?
  - id: CreateTunnel
    intent: Create a tunnel
    question: How do I create a tunnel for my SIP trunking?
  - id: DeleteTunnel
    intent: Delete a tunnel
    question: How do I delete a tunnel?
  - id: GetTunnel
    intent: Get a tunnel and its connected processes
    question: What status is a particular tunnel in?
  - id: RotateTunnelToken
    intent: Rotate a tunnel's token
    question: How do I rotate a tunnel's token so connected processes reconnect?
  phrasing_ops: 5
  slug: telnyx-tunnels-api
- baseURL: https://api.telnyx.com/v2
  baseurl_source: declared
  description: The Whatsapp Signup API from Telnyx, for whatsapp signup.
  name: Telnyx Whatsapp Signup API
  phrasing_intents:
  - id: ListWhatsappHostedSignups
    intent: List hosted WhatsApp onboarding signups
    question: Which hosted WhatsApp onboarding signups has my account created?
  - id: CreateWhatsappHostedSignup
    intent: Create a hosted WhatsApp onboarding signup
    question: How do I generate a time-limited onboarding URL for a WhatsApp Business app?
  - id: GetWhatsappHostedSignup
    intent: Get a hosted WhatsApp signup and its URL
    question: What onboarding URL was generated for a hosted WhatsApp signup?
  - id: ListWhatsappSignupSessions
    intent: List finished WhatsApp Embedded Signup sessions
    question: Which WhatsApp Embedded Signup sessions succeeded or failed?
  - id: GetWhatsappSignupSessionStatus
    intent: Check a WhatsApp Embedded Signup session's status
    question: Is my WhatsApp Embedded Signup session still in progress?
  phrasing_ops: 5
  slug: telnyx-whatsapp-signup-api
artifact_total: 838
asyncapis:
- description: ''
  name: Telnyx Webhooks
  slug: telnyx-webhooks
collections:
- collection_type: open
  name: Telnyx Access Tokens API
  slug: open-telnyx-access-tokens-api
- collection_type: open
  name: Telnyx Access Tokens Addresses API
  slug: open-telnyx-addresses-api
- collection_type: open
  name: Telnyx Access Tokens Advanced Number Orders API
  slug: open-telnyx-advanced-number-orders-api
- collection_type: open
  name: Telnyx Access Tokens Assistants API
  slug: open-telnyx-assistants-api
- collection_type: open
  name: Telnyx Access Tokens Audio API
  slug: open-telnyx-audio-api
- collection_type: open
  name: Telnyx Access Tokens Audit Logs API
  slug: open-telnyx-audit-logs-api
- collection_type: open
  name: Telnyx Access Tokens Authentication Providers API
  slug: open-telnyx-authentication-providers-api
- collection_type: open
  name: Telnyx Access Tokens AutoRechargePreferences API
  slug: open-telnyx-autorechargepreferences-api
- collection_type: open
  name: Telnyx Access Tokens Billing API
  slug: open-telnyx-billing-api
- collection_type: open
  name: Telnyx Access Tokens Billing Groups API
  slug: open-telnyx-billing-groups-api
- collection_type: open
  name: Telnyx Access Tokens Brands API
  slug: open-telnyx-brands-api
- collection_type: open
  name: Telnyx Access Tokens Bucket SSL Certificate API
  slug: open-telnyx-bucket-ssl-certificate-api
- collection_type: open
  name: Telnyx Access Tokens Bucket Usage API
  slug: open-telnyx-bucket-usage-api
- collection_type: open
  name: Telnyx Access Tokens Bulk Phone Number Campaigns API
  slug: open-telnyx-bulk-phone-number-campaigns-api
- collection_type: open
  name: Telnyx Access Tokens Bulk Phone Number Operations API
  slug: open-telnyx-bulk-phone-number-operations-api
- collection_type: open
  name: Telnyx Access Tokens Bundles API
  slug: open-telnyx-bundles-api
- collection_type: open
  name: Telnyx Access Tokens Call Commands API
  slug: open-telnyx-call-commands-api
- collection_type: open
  name: Telnyx Access Tokens Call Control Applications API
  slug: open-telnyx-call-control-applications-api
- collection_type: open
  name: Telnyx Access Tokens Call Information API
  slug: open-telnyx-call-information-api
- collection_type: open
  name: Telnyx Access Tokens Call Recordings API
  slug: open-telnyx-call-recordings-api
- collection_type: open
  name: Telnyx Access Tokens Campaign API
  slug: open-telnyx-campaign-api
- collection_type: open
  name: Telnyx Access Tokens CDR Reports API
  slug: open-telnyx-cdr-reports-api
- collection_type: open
  name: Telnyx Access Tokens CDR Usage Reports API
  slug: open-telnyx-cdr-usage-reports-api
- collection_type: open
  name: Telnyx Access Tokens Charges Breakdown API
  slug: open-telnyx-charges-breakdown-api
- collection_type: open
  name: Telnyx Access Tokens Charges Summary API
  slug: open-telnyx-charges-summary-api
- collection_type: open
  name: Telnyx Access Tokens Chat API
  slug: open-telnyx-chat-api
- collection_type: open
  name: Telnyx Access Tokens Clusters API
  slug: open-telnyx-clusters-api
- collection_type: open
  name: Telnyx Access Tokens Conference Commands API
  slug: open-telnyx-conference-commands-api
- collection_type: open
  name: Telnyx Access Tokens Connections API
  slug: open-telnyx-connections-api
- collection_type: open
  name: Telnyx Access Tokens Conversations API
  slug: open-telnyx-conversations-api
- collection_type: open
  name: Telnyx Access Tokens Country Coverage API
  slug: open-telnyx-country-coverage-api
- collection_type: open
  name: Telnyx Access Tokens Coverage API
  slug: open-telnyx-coverage-api
- collection_type: open
  name: Telnyx Access Tokens Credential Connections API
  slug: open-telnyx-credential-connections-api
- collection_type: open
  name: Telnyx Access Tokens Credentials API
  slug: open-telnyx-credentials-api
- collection_type: open
  name: Telnyx Access Tokens CSV Downloads API
  slug: open-telnyx-csv-downloads-api
- collection_type: open
  name: Telnyx Access Tokens Customer Service Record API
  slug: open-telnyx-customer-service-record-api
- collection_type: open
  name: Telnyx Access Tokens Data Migration API
  slug: open-telnyx-data-migration-api
- collection_type: open
  name: Telnyx Access Tokens Debugging API
  slug: open-telnyx-debugging-api
- collection_type: open
  name: Telnyx Access Tokens Detail Records API
  slug: open-telnyx-detail-records-api
- collection_type: open
  name: Telnyx Access Tokens Dialogflow Integration API
  slug: open-telnyx-dialogflow-integration-api
- collection_type: open
  name: Telnyx Access Tokens Documents API
  slug: open-telnyx-documents-api
- collection_type: open
  name: Telnyx Access Tokens Dynamic Emergency Addresses API
  slug: open-telnyx-dynamic-emergency-addresses-api
- collection_type: open
  name: Telnyx Access Tokens Dynamic Emergency Endpoints API
  slug: open-telnyx-dynamic-emergency-endpoints-api
- collection_type: open
  name: Telnyx Access Tokens Embeddings API
  slug: open-telnyx-embeddings-api
- collection_type: open
  name: Telnyx Access Tokens Enterprises API
  slug: open-telnyx-enterprises-api
- collection_type: open
  name: Telnyx Access Tokens Enum API
  slug: open-telnyx-enum-api
- collection_type: open
  name: Telnyx Access Tokens External Connections API
  slug: open-telnyx-external-connections-api
- collection_type: open
  name: Telnyx Access Tokens Fine Tuning API
  slug: open-telnyx-fine-tuning-api
- collection_type: open
  name: Telnyx Access Tokens FQDN Connections API
  slug: open-telnyx-fqdn-connections-api
- collection_type: open
  name: Telnyx Access Tokens FQDNs API
  slug: open-telnyx-fqdns-api
- collection_type: open
  name: Telnyx Access Tokens Global IPs API
  slug: open-telnyx-global-ips-api
- collection_type: open
  name: Telnyx Access Tokens Hosted Numbers API
  slug: open-telnyx-hosted-numbers-api
- collection_type: open
  name: Telnyx Access Tokens Inexplicit Number Orders API
  slug: open-telnyx-inexplicit-number-orders-api
- collection_type: open
  name: Telnyx Access Tokens Integration Secrets API
  slug: open-telnyx-integration-secrets-api
- collection_type: open
  name: Telnyx Access Tokens Integrations API
  slug: open-telnyx-integrations-api
- collection_type: open
  name: Telnyx Access Tokens Inventory Level API
  slug: open-telnyx-inventory-level-api
- collection_type: open
  name: Telnyx Access Tokens Invoices API
  slug: open-telnyx-invoices-api
- collection_type: open
  name: Telnyx Access Tokens IP Addresses API
  slug: open-telnyx-ip-addresses-api
- collection_type: open
  name: Telnyx Access Tokens IP Connections API
  slug: open-telnyx-ip-connections-api
- collection_type: open
  name: Telnyx Access Tokens IP Ranges API
  slug: open-telnyx-ip-ranges-api
- collection_type: open
  name: Telnyx Access Tokens IPs API
  slug: open-telnyx-ips-api
- collection_type: open
  name: Telnyx Access Tokens Managed Accounts API
  slug: open-telnyx-managed-accounts-api
- collection_type: open
  name: Telnyx Access Tokens MCP Servers API
  slug: open-telnyx-mcp-servers-api
- collection_type: open
  name: Telnyx Access Tokens MDR Detail Reports API
  slug: open-telnyx-mdr-detail-reports-api
- collection_type: open
  name: Telnyx Access Tokens MDR Detailed Reports API
  slug: open-telnyx-mdr-detailed-reports-api
- collection_type: open
  name: Telnyx Access Tokens MDR Usage Reports API
  slug: open-telnyx-mdr-usage-reports-api
- collection_type: open
  name: Telnyx Access Tokens Media Storage API API
  slug: open-telnyx-media-storage-api-api
- collection_type: open
  name: Telnyx Access Tokens Messages API
  slug: open-telnyx-messages-api
- collection_type: open
  name: Telnyx Access Tokens Messaging API
  slug: open-telnyx-messaging-api
- collection_type: open
  name: Telnyx Access Tokens Messaging URL Domains API
  slug: open-telnyx-messaging-url-domains-api
- collection_type: open
  name: Telnyx Access Tokens Missions API
  slug: open-telnyx-missions-api
- collection_type: open
  name: Telnyx Access Tokens Mobile Network Operators API
  slug: open-telnyx-mobile-network-operators-api
- collection_type: open
  name: Telnyx Access Tokens Mobile Number Settings API
  slug: open-telnyx-mobile-number-settings-api
- collection_type: open
  name: Telnyx Access Tokens Mobile Phone Numbers API
  slug: open-telnyx-mobile-phone-numbers-api
- collection_type: open
  name: Telnyx Access Tokens Mobile Voice Connections API
  slug: open-telnyx-mobile-voice-connections-api
- collection_type: open
  name: Telnyx Access Tokens Networks API
  slug: open-telnyx-networks-api
- collection_type: open
  name: Telnyx Access Tokens Notifications API
  slug: open-telnyx-notifications-api
- collection_type: open
  name: Telnyx Access Tokens Number Lookup API
  slug: open-telnyx-number-lookup-api
- collection_type: open
  name: Telnyx Access Tokens Number Portout API
  slug: open-telnyx-number-portout-api
- collection_type: open
  name: Telnyx Access Tokens Number Reputation Settings API
  slug: open-telnyx-number-reputation-settings-api
- collection_type: open
  name: Telnyx Access Tokens Number Settings API
  slug: open-telnyx-number-settings-api
- collection_type: open
  name: Telnyx Access Tokens numbers features API
  slug: open-telnyx-numbers-features-api
- collection_type: open
  name: Telnyx Access Tokens OAuth Clients API
  slug: open-telnyx-oauth-clients-api
- collection_type: open
  name: Telnyx Access Tokens OAuth Discovery API
  slug: open-telnyx-oauth-discovery-api
- collection_type: open
  name: Telnyx Access Tokens OAuth Grants API
  slug: open-telnyx-oauth-grants-api
- collection_type: open
  name: Telnyx Access Tokens OAuth Protocol API
  slug: open-telnyx-oauth-protocol-api
- collection_type: open
  name: Telnyx Access Tokens OpenAI Chat API
  slug: open-telnyx-openai-chat-api
- collection_type: open
  name: Telnyx Access Tokens OpenAI Embeddings API
  slug: open-telnyx-openai-embeddings-api
- collection_type: open
  name: Telnyx Access Tokens Opt-Out Management API
  slug: open-telnyx-opt-out-management-api
- collection_type: open
  name: Telnyx Access Tokens Organization Users API
  slug: open-telnyx-organization-users-api
- collection_type: open
  name: Telnyx Access Tokens OTA updates API
  slug: open-telnyx-ota-updates-api
- collection_type: open
  name: Telnyx Access Tokens Outbound Voice Profiles API
  slug: open-telnyx-outbound-voice-profiles-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Block Orders API
  slug: open-telnyx-phone-number-block-orders-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Blocks Background Jobs API
  slug: open-telnyx-phone-number-blocks-background-jobs-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Campaigns API
  slug: open-telnyx-phone-number-campaigns-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Configurations API
  slug: open-telnyx-phone-number-configurations-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Orders API
  slug: open-telnyx-phone-number-orders-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Porting API
  slug: open-telnyx-phone-number-porting-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Reservations API
  slug: open-telnyx-phone-number-reservations-api
- collection_type: open
  name: Telnyx Access Tokens Phone Number Search API
  slug: open-telnyx-phone-number-search-api
- collection_type: open
  name: Telnyx Access Tokens Porting Orders API
  slug: open-telnyx-porting-orders-api
- collection_type: open
  name: Telnyx Access Tokens Presigned Object URLs API
  slug: open-telnyx-presigned-object-urls-api
- collection_type: open
  name: Telnyx Access Tokens Private Wireless Gateways API
  slug: open-telnyx-private-wireless-gateways-api
- collection_type: open
  name: Telnyx Access Tokens Profiles API
  slug: open-telnyx-profiles-api
- collection_type: open
  name: Telnyx Access Tokens Programmable Fax Applications API
  slug: open-telnyx-programmable-fax-applications-api
- collection_type: open
  name: Telnyx Access Tokens Programmable Fax Commands API
  slug: open-telnyx-programmable-fax-commands-api
- collection_type: open
  name: Telnyx Access Tokens Pronunciation Dictionaries API
  slug: open-telnyx-pronunciation-dictionaries-api
- collection_type: open
  name: Telnyx Access Tokens Public Internet Gateways API
  slug: open-telnyx-public-internet-gateways-api
- collection_type: open
  name: Telnyx Access Tokens Push Credentials API
  slug: open-telnyx-push-credentials-api
- collection_type: open
  name: Telnyx Access Tokens Queue Commands API
  slug: open-telnyx-queue-commands-api
- collection_type: open
  name: Telnyx Access Tokens RCS API
  slug: open-telnyx-rcs-api
- collection_type: open
  name: Telnyx Access Tokens Regions API
  slug: open-telnyx-regions-api
- collection_type: open
  name: Telnyx Access Tokens Regulatory Requirements API
  slug: open-telnyx-regulatory-requirements-api
- collection_type: open
  name: Telnyx Access Tokens Reporting API
  slug: open-telnyx-reporting-api
- collection_type: open
  name: Telnyx Access Tokens Reports API
  slug: open-telnyx-reports-api
- collection_type: open
  name: Telnyx Access Tokens Reputation Phone Numbers API
  slug: open-telnyx-reputation-phone-numbers-api
- collection_type: open
  name: Telnyx Access Tokens Requirement Groups API
  slug: open-telnyx-requirement-groups-api
- collection_type: open
  name: Telnyx Access Tokens Requirement Types API
  slug: open-telnyx-requirement-types-api
- collection_type: open
  name: Telnyx Access Tokens Requirements API
  slug: open-telnyx-requirements-api
- collection_type: open
  name: Telnyx Access Tokens Room Compositions API
  slug: open-telnyx-room-compositions-api
- collection_type: open
  name: Telnyx Access Tokens Room Participants API
  slug: open-telnyx-room-participants-api
- collection_type: open
  name: Telnyx Access Tokens Room Recordings API
  slug: open-telnyx-room-recordings-api
- collection_type: open
  name: Telnyx Access Tokens Room Sessions API
  slug: open-telnyx-room-sessions-api
- collection_type: open
  name: Telnyx Access Tokens Rooms API
  slug: open-telnyx-rooms-api
- collection_type: open
  name: Telnyx Access Tokens Rooms Client Tokens API
  slug: open-telnyx-rooms-client-tokens-api
- collection_type: open
  name: Telnyx Access Tokens Session Analysis API
  slug: open-telnyx-session-analysis-api
- collection_type: open
  name: Telnyx Access Tokens SETI Observability API
  slug: open-telnyx-seti-observability-api
- collection_type: open
  name: Telnyx Access Tokens Shared Campaigns API
  slug: open-telnyx-shared-campaigns-api
- collection_type: open
  name: Telnyx Access Tokens Short Codes API
  slug: open-telnyx-short-codes-api
- collection_type: open
  name: Telnyx Access Tokens SIM Card Actions API
  slug: open-telnyx-sim-card-actions-api
- collection_type: open
  name: Telnyx Access Tokens SIM Card Group Actions API
  slug: open-telnyx-sim-card-group-actions-api
- collection_type: open
  name: Telnyx Access Tokens SIM Card Groups API
  slug: open-telnyx-sim-card-groups-api
- collection_type: open
  name: Telnyx Access Tokens SIM Card Orders API
  slug: open-telnyx-sim-card-orders-api
- collection_type: open
  name: Telnyx Access Tokens SIM Cards API
  slug: open-telnyx-sim-cards-api
- collection_type: open
  name: Telnyx Access Tokens SIPREC Connectors API
  slug: open-telnyx-siprec-connectors-api
- collection_type: open
  name: Telnyx Access Tokens Speech to Text Batch Reports API
  slug: open-telnyx-speech-to-text-batch-reports-api
- collection_type: open
  name: Telnyx Access Tokens Speech To Text over WebSockets API
  slug: open-telnyx-speech-to-text-over-websockets-api
- collection_type: open
  name: Telnyx Access Tokens Speech to text Usage Reports API
  slug: open-telnyx-speech-to-text-usage-reports-api
- collection_type: open
  name: Telnyx Access Tokens Stored Payment Transactions API
  slug: open-telnyx-stored-payment-transactions-api
- collection_type: open
  name: Telnyx Access Tokens Telco Data Usage Reports API
  slug: open-telnyx-telco-data-usage-reports-api
- collection_type: open
  name: Telnyx Access Tokens Terms of Service API
  slug: open-telnyx-terms-of-service-api
- collection_type: open
  name: Telnyx Access Tokens TeXML Applications API
  slug: open-telnyx-texml-applications-api
- collection_type: open
  name: Telnyx Access Tokens TeXML REST Commands API
  slug: open-telnyx-texml-rest-commands-api
- collection_type: open
  name: Telnyx Access Tokens Text To Speech Commands API
  slug: open-telnyx-text-to-speech-commands-api
- collection_type: open
  name: Telnyx Access Tokens Traffic Policy Profiles API
  slug: open-telnyx-traffic-policy-profiles-api
- collection_type: open
  name: Telnyx Access Tokens UAC Connections API
  slug: open-telnyx-uac-connections-api
- collection_type: open
  name: Telnyx Access Tokens Usage Reports (BETA) API
  slug: open-telnyx-usage-reports-beta-api
- collection_type: open
  name: Telnyx Access Tokens User Bundles API
  slug: open-telnyx-user-bundles-api
- collection_type: open
  name: Telnyx Access Tokens User Tags API
  slug: open-telnyx-user-tags-api
- collection_type: open
  name: Telnyx Access Tokens UserAddresses API
  slug: open-telnyx-useraddresses-api
- collection_type: open
  name: Telnyx Access Tokens Verification Requests API
  slug: open-telnyx-verification-requests-api
- collection_type: open
  name: Telnyx Access Tokens Verified Numbers API
  slug: open-telnyx-verified-numbers-api
- collection_type: open
  name: Telnyx Access Tokens Verify API
  slug: open-telnyx-verify-api
- collection_type: open
  name: Telnyx Access Tokens Virtual Cross Connects API
  slug: open-telnyx-virtual-cross-connects-api
- collection_type: open
  name: Telnyx Access Tokens Voice Channels API
  slug: open-telnyx-voice-channels-api
- collection_type: open
  name: Telnyx Access Tokens Voice Clones API
  slug: open-telnyx-voice-clones-api
- collection_type: open
  name: Telnyx Access Tokens Voice Designs API
  slug: open-telnyx-voice-designs-api
- collection_type: open
  name: Telnyx Access Tokens Voicemail API
  slug: open-telnyx-voicemail-api
- collection_type: open
  name: Telnyx Access Tokens WDR Detail Reports API
  slug: open-telnyx-wdr-detail-reports-api
- collection_type: open
  name: Telnyx Access Tokens Webhooks API
  slug: open-telnyx-webhooks-api
- collection_type: open
  name: Telnyx Access Tokens Whatsapp Business Accounts API
  slug: open-telnyx-whatsapp-business-accounts-api
- collection_type: open
  name: Telnyx Access Tokens Whatsapp Message Templates API
  slug: open-telnyx-whatsapp-message-templates-api
- collection_type: open
  name: Telnyx Access Tokens Whatsapp messaging API
  slug: open-telnyx-whatsapp-messaging-api
- collection_type: open
  name: Telnyx Access Tokens Whatsapp Phone Numbers API
  slug: open-telnyx-whatsapp-phone-numbers-api
- collection_type: open
  name: Telnyx Access Tokens WireGuard Interfaces API
  slug: open-telnyx-wireguard-interfaces-api
- collection_type: open
  name: Telnyx Access Tokens Wireless Blocklists API
  slug: open-telnyx-wireless-blocklists-api
- collection_type: open
  name: Telnyx Access Tokens Wireless Regions API
  slug: open-telnyx-wireless-regions-api
- collection_type: open
  name: Telnyx Access Tokens x402 Payment Transactions API
  slug: open-telnyx-x402-payment-transactions-api
- collection_type: open
  name: Telnyx API
  slug: open-telnyx
common:
- group: company
  title: ''
  type: About
  url: https://telnyx.com/why-telnyx
- group: build
  title: OpenAPI source of truth
  type: GitHubRepository
  url: https://github.com/team-telnyx/openapi
- group: start
  title: Bot-challenge signup runbook for AI agents
  type: AgentSignUp
  url: https://telnyx.com/agent-signup.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.telnyx.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://telnyx.com/openapi.json
- group: auth
  title: ''
  type: Authentication
  url: https://developers.telnyx.com/docs/development/api-fundamentals/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://developers.telnyx.com/docs/development/api-fundamentals/webhooks
- group: operate
  title: API versions and deprecations
  type: DeprecationPolicy
  url: https://developers.telnyx.com/docs/development/api-fundamentals/api-versions
- group: design
  title: ''
  type: Versioning
  url: https://developers.telnyx.com/docs/development/api-fundamentals/api-versions
- group: build
  title: ''
  type: SDKs
  url: https://developers.telnyx.com/docs/development/sdk
- group: build
  title: Node.js / TypeScript
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-node
- group: build
  title: Python
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-python
- group: build
  title: Go
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-go
- group: build
  title: Java
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-java
- group: build
  title: Ruby
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-ruby
- group: build
  title: PHP
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-php
- group: build
  title: .NET
  type: SDKs
  url: https://github.com/team-telnyx/telnyx-dotnet
- group: build
  title: ''
  type: CLI
  url: https://developers.telnyx.com/docs/development/cli
- group: build
  title: Telnyx Postman collections (21)
  type: Postman
  url: https://developers.telnyx.com/docs/development/development-tools/postman-setup/collections-list
- group: agent
  title: Developer docs
  type: LLMsTxt
  url: https://developers.telnyx.com/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://telnyx.com/.well-known/mcp.json
- group: agent
  title: ''
  type: MCPServerCard
  url: https://telnyx.com/.well-known/mcp/server-card.json
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://developers.telnyx.com/docs/development/mcp
- group: agent
  title: ''
  type: AgentSkill
  url: https://telnyx.com/.well-known/agent-skills/index.json
- group: other
  title: ''
  type: AgentCard
  url: https://telnyx.com/.well-known/agent-card.json
- group: other
  title: ''
  type: APICatalog
  url: https://telnyx.com/.well-known/api-catalog
- group: agent
  title: ''
  type: WellKnown
  url: https://telnyx.com/.well-known/api-catalog
- group: auth
  title: ''
  type: OAuthAuthorizationServer
  url: https://telnyx.com/.well-known/oauth-authorization-server
- group: design
  title: ''
  type: ProtectedResourceMetadata
  url: https://telnyx.com/.well-known/oauth-protected-resource
- group: agent
  title: ACP discovery document
  type: AgenticCommerce
  url: https://telnyx.com/.well-known/acp.json
- group: agent
  title: UCP discovery document
  type: AgenticCommerce
  url: https://telnyx.com/.well-known/ucp
- group: operate
  title: ''
  type: RateLimits
  url: https://telnyx.com/ai/rate-limits.json
- group: commercial
  title: Pricing JSON for agents
  type: Plans
  url: https://telnyx.com/ai/pricing.json
- group: other
  title: ''
  type: Subprocessors
  url: https://telnyx.com/legal/subprocessors
- group: other
  title: ''
  type: DataProcessingAddendum
  url: https://telnyx.com/legal/data-processing-addendum
- group: operate
  title: 'DPA section 7: personal-data breach notice without undue delay'
  type: IncidentNotification
  url: https://telnyx.com/legal/data-processing-addendum
- group: other
  title: 'DPA section 11: data subject requests'
  type: DataSubjectRequest
  url: https://telnyx.com/legal/data-processing-addendum
- group: other
  title: AI-Enabled Services Addendum
  type: AITransparency
  url: https://telnyx.com/legal/ai-services-addendum
- group: design
  href: https://artifacts.apis.io/telnyx/asyncapi/telnyx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telnyx-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/llms/telnyx-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telnyx-site-llms.txt
- group: design
  href: https://artifacts.apis.io/telnyx/rules/telnyx-rules.yml
  title: ''
  type: Spectral
  url: rules/telnyx-rules.yml
- group: design
  href: https://artifacts.apis.io/telnyx/json-ld/telnyx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telnyx-context.jsonld
- group: design
  href: https://artifacts.apis.io/telnyx/vocabulary/telnyx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telnyx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telnyx/data-model/telnyx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telnyx-data-model.yml
- group: design
  href: https://artifacts.apis.io/telnyx/components/telnyx-components.yml
  title: ''
  type: Components
  url: components/telnyx-components.yml
- group: build
  href: https://artifacts.apis.io/telnyx/cli/telnyx-cli.yml
  title: ''
  type: CLI
  url: cli/telnyx-cli.yml
- group: operate
  href: https://artifacts.apis.io/telnyx/changelog/telnyx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/telnyx-changelog.yml
- group: design
  href: https://artifacts.apis.io/telnyx/conventions/telnyx-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/telnyx-conventions.yml
- group: design
  href: https://artifacts.apis.io/telnyx/conventions/telnyx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telnyx-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.telnyx.com/
- group: design
  href: https://artifacts.apis.io/telnyx/lifecycle/telnyx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telnyx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telnyx/errors/telnyx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/telnyx-error-codes.yml
- group: design
  href: https://artifacts.apis.io/telnyx/errors/telnyx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telnyx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telnyx/conformance/telnyx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telnyx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/llms/telnyx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telnyx-llms.txt
- group: other
  href: https://artifacts.apis.io/telnyx/a2a/telnyx-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/telnyx-a2a.yml
- group: build
  href: https://artifacts.apis.io/telnyx/mcp/telnyx-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/telnyx-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/mcp/telnyx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/telnyx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/well-known/telnyx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telnyx-well-known.yml
- group: other
  href: https://artifacts.apis.io/telnyx/hosts/telnyx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telnyx-hosts.yml
- group: other
  href: https://artifacts.apis.io/telnyx/vendors/telnyx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telnyx-vendors.yml
- group: build
  href: https://artifacts.apis.io/telnyx/packages/telnyx-packages.yml
  title: ''
  type: SDKs
  url: packages/telnyx-packages.yml
- group: build
  href: https://artifacts.apis.io/telnyx/packages/telnyx-packages.yml
  title: ''
  type: Packages
  url: packages/telnyx-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telnyx.com/
- group: auth
  title: ''
  type: Security
  url: https://telnyx.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://telnyx.com/pricing
- group: other
  href: https://artifacts.apis.io/telnyx/capabilities/telnyx-capability-edges.yml
  title: Telnyx Business Capability Map
  type: CapabilityMap
  url: capabilities/telnyx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telnyx/agentic-access/telnyx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telnyx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telnyx/security/telnyx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telnyx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telnyx/security/telnyx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telnyx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telnyx/security/telnyx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telnyx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telnyx/authentication/telnyx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telnyx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telnyx/scopes/telnyx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telnyx-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/team-telnyx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telnyx
- group: company
  title: ''
  type: Website
  url: https://telnyx.com/
- group: commercial
  href: https://artifacts.apis.io/telnyx/plans/telnyx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telnyx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/telnyx/rate-limits/telnyx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telnyx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telnyx/finops/telnyx-finops.yml
  title: ''
  type: FinOps
  url: finops/telnyx-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://telnyx.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://telnyx.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://telnyx.com/resources
- group: docs
  title: ''
  type: Documentation
  url: https://developers.telnyx.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.telnyx.com/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.telnyx.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.telnyx.com/docs/account-setup/create-account
- group: operate
  title: ''
  type: Support
  url: https://support.telnyx.com/
- group: start
  title: ''
  type: SignUp
  url: https://telnyx.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telnyx.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telnyx.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://telnyx.com/release-notes
- group: company
  title: ''
  type: BlogRSS
  url: https://telnyx.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://telnyx.com/products/verify-api
- group: docs
  title: ''
  type: Documentation
  url: https://developers.telnyx.com/docs/identity/verify/quickstart
- group: commercial
  href: https://artifacts.apis.io/telnyx/terms/telnyx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telnyx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telnyx/privacy/telnyx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telnyx-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/telnyx/deprecation/telnyx-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/telnyx-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/telnyx/data-license/telnyx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/telnyx-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/skill-mac-remote-access
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/openclaw-skill-video-creator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/clawtalk-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/clawtalk-plugin-hermes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-hermes-intelligence
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-openclaw-voice-call
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-hermes-sms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-hermes-stt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-hermes-tts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/telnyx-openclaw-intelligence
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/team-telnyx/adgen
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.telnyx.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.telnyx.com/.well-known/skills/index.json
- group: start
  href: https://artifacts.apis.io/telnyx/well-known/telnyx-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-19)
  type: APIOnboarding
  url: well-known/telnyx-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, 40 operations, 2026-12-19)
  type: Certification
  url: https://artifacts.apis.io/telnyx/certification/status.yml
- group: design
  href: https://artifacts.apis.io/telnyx/json-ld/telnyx-agent-onboarding-howto.jsonld
  title: 'HowTo: onboard an AI agent with Telnyx SMS'
  type: JSONLD
  url: json-ld/telnyx-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/telnyx/json-ld/telnyx-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with Telnyx'
  type: JSONLD
  url: json-ld/telnyx-agent-onboarding-faq.jsonld
created: '2026-05-08'
description: Telnyx is a carrier-owned, private-IP cloud communications and AI infrastructure platform. Its REST API (api.telnyx.com/v2, ~1,400 operations) covers programmable voice and SIP trunking, SMS/MMS/RCS/WhatsApp messaging, email, fax, phone numbers and porting, IoT SIM and private wireless, networking, storage, AI inference, embeddings, voice AI assistants and agent memory, plus a hosted MCP server, OAuth 2.0 and x402 pay-per-call access for agents.
finops:
- has_sources: true
  method: derived
  name: Telnyx Finops
  primary_unit: mb
  service_category: ''
  slug: telnyx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telnyx.png
json_schemas:
- name: AcceptSuggestionsRequest
  property_count: 1
  slug: telnyx-accept-suggestions-request
- name: AccessIPAddressListResponseSchema
  property_count: 2
  slug: telnyx-access-ipaddress-list-response-schema
- name: AccessIPAddressPOST
  property_count: 2
  slug: telnyx-access-ipaddress-post
- name: AccessIPAddressResponseSchema
  property_count: 8
  slug: telnyx-access-ipaddress-response-schema
- name: AccessIPRangeListResponseSchema
  property_count: 2
  slug: telnyx-access-iprange-list-response-schema
- name: AccessIPRangePOST
  property_count: 2
  slug: telnyx-access-iprange-post
- name: AccessIPRangeResponseSchema
  property_count: 7
  slug: telnyx-access-iprange-response-schema
- name: ActionsParticipantsRequest
  property_count: 2
  slug: telnyx-actions-participants-request
- name: AddressCreate
  property_count: 15
  slug: telnyx-address-create
- name: AddressSuggestionResponse
  property_count: 1
  slug: telnyx-address-suggestion-response
- name: AdvancedOrderRequest
  property_count: 8
  slug: telnyx-advanced-order-request
- name: Answer Request
  property_count: 31
  slug: telnyx-answer-request
- name: AssignProfileToCampaignRequest
  property_count: 3
  slug: telnyx-assign-profile-to-campaign-request
- name: AssignProfileToCampaignResponse
  property_count: 4
  slug: telnyx-assign-profile-to-campaign-response
- name: AssignmentTaskStatusResponse
  property_count: 4
  slug: telnyx-assignment-task-status-response
- name: AssistantTestResponse
  property_count: 10
  slug: telnyx-assistant-test-response
- name: AudioTranscriptionRequest
  property_count: 7
  slug: telnyx-audio-transcription-request
- name: AudioTranscriptionResponse
  property_count: 4
  slug: telnyx-audio-transcription-response
- name: AuthenticationProviderCreate
  property_count: 5
  slug: telnyx-authentication-provider-create
- name: AuthenticationProvider
  property_count: 10
  slug: telnyx-authentication-provider
- name: AuthorizationServerMetadata
  property_count: 11
  slug: telnyx-authorization-server-metadata
- name: AutoRechargePrefRequest
  property_count: 5
  slug: telnyx-auto-recharge-pref-request
- name: AutoRespConfigCreateSchema
  property_count: 4
  slug: telnyx-auto-resp-config-create-schema
- name: AutorespConfigResponseSchema
  property_count: 1
  slug: telnyx-autoresp-config-response-schema
- name: AutorespConfigsResponseSchema
  property_count: 2
  slug: telnyx-autoresp-configs-response-schema
- name: Base64AudioResponse
  property_count: 1
  slug: telnyx-base64-audio-response
- name: BillingBundleResponse
  property_count: 1
  slug: telnyx-billing-bundle-response
- name: BillingGroup
  property_count: 7
  slug: telnyx-billing-group
- name: BrandSmsOtpStatus
  property_count: 8
  slug: telnyx-brand-sms-otp-status
- name: Bridge Request
  property_count: 20
  slug: telnyx-bridge-request
- name: BucketAPIUsageResponse
  property_count: 3
  slug: telnyx-bucket-apiusage-response
- name: BucketUsage
  property_count: 4
  slug: telnyx-bucket-usage
- name: BulkMessagingSettingsUpdatePhoneNumbersRequest
  property_count: 3
  slug: telnyx-bulk-messaging-settings-update-phone-numbers-request
- name: Dial Request
  property_count: 60
  slug: telnyx-call-request
- name: Update Conference Participant Request
  property_count: 11
  slug: telnyx-call-scripting-update-conference-participant-request
- name: Update Conference Request
  property_count: 3
  slug: telnyx-call-scripting-update-conference-request
- name: CampaignCost
  property_count: 4
  slug: telnyx-campaign-cost
- name: CampaignRecordSet_CSP
  property_count: 3
  slug: telnyx-campaign-record-set-csp
- name: CampaignRequest
  property_count: 35
  slug: telnyx-campaign-request
- name: CampaignSharingStatus
  property_count: 5
  slug: telnyx-campaign-sharing-status
- name: CdrAvailableFieldsResponse
  property_count: 4
  slug: telnyx-cdr-available-fields-response
- name: CdrDeleteDetailReportResponse
  property_count: 1
  slug: telnyx-cdr-delete-detail-report-response
- name: CdrDeleteUsageReportResponse
  property_count: 1
  slug: telnyx-cdr-delete-usage-report-response
- name: CdrDetailedRequest
  property_count: 13
  slug: telnyx-cdr-detailed-request
- name: CdrGetDetailReportByIdResponse
  property_count: 1
  slug: telnyx-cdr-get-detail-report-by-id-response
- name: CdrGetDetailReportResponse
  property_count: 2
  slug: telnyx-cdr-get-detail-report-response
- name: CdrGetSyncUsageReportResponse
  property_count: 1
  slug: telnyx-cdr-get-sync-usage-report-response
- name: CdrGetUsageReportByIdResponse
  property_count: 1
  slug: telnyx-cdr-get-usage-report-by-id-response
- name: CdrGetUsageReportsResponse
  property_count: 2
  slug: telnyx-cdr-get-usage-reports-response
- name: CdrPostUsageReportResponse
  property_count: 1
  slug: telnyx-cdr-post-usage-report-response
- name: ChatCompletionRequest
  property_count: 26
  slug: telnyx-chat-completion-request
- name: ClusteringRequestInfoData
  property_count: 2
  slug: telnyx-clustering-request-info-data
- name: ClusteringStatusResponseData
  property_count: 1
  slug: telnyx-clustering-status-response-data
- name: Comment
  property_count: 9
  slug: telnyx-comment
- name: Conference Gather Using Audio Request
  property_count: 16
  slug: telnyx-conference-gather-using-audio-request
- name: Conference Speak Request
  property_count: 8
  slug: telnyx-conference-speak-request
- name: ConsentTokenResponse
  property_count: 1
  slug: telnyx-consent-token-response
- name: Conversation
  property_count: 5
  slug: telnyx-conversation
- name: CountryCode
  property_count: 0
  slug: telnyx-country-code
- name: Country
  property_count: 2
  slug: telnyx-country
- name: CreateAlphanumericSenderIdRequest
  property_count: 3
  slug: telnyx-create-alphanumeric-sender-id-request
- name: Create Android Push Credential Request
  property_count: 3
  slug: telnyx-create-android-push-credential-request
- name: CreateAssistantRequest
  property_count: 27
  slug: telnyx-create-assistant-request
- name: CreateAssistantTestRequest
  property_count: 8
  slug: telnyx-create-assistant-test-request
- name: CreateBrand
  property_count: 24
  slug: telnyx-create-brand
- name: Create Call Control Application Request
  property_count: 14
  slug: telnyx-create-call-control-application-request
- name: Create Conference Request
  property_count: 12
  slug: telnyx-create-conference-request
- name: CreateConversationRequest
  property_count: 2
  slug: telnyx-create-conversation-request
- name: Create Credential Connection Request
  property_count: 25
  slug: telnyx-create-credential-connection-request
- name: CreateDocServiceDocumentRequest
  property_count: 4
  slug: telnyx-create-doc-service-document-request
- name: CreateEventRequest
  property_count: 6
  slug: telnyx-create-event-request
- name: Create External Connection Request
  property_count: 8
  slug: telnyx-create-external-connection-request
- name: Create Upload Request
  property_count: 5
  slug: telnyx-create-external-connection-upload-request
- name: Create Fax Application Request
  property_count: 9
  slug: telnyx-create-fax-application-request
- name: CreateFineTuningJobRequest
  property_count: 4
  slug: telnyx-create-fine-tuning-job-request
- name: Create FQDN Connection Request
  property_count: 24
  slug: telnyx-create-fqdn-connection-request
- name: Create Fqdn Request
  property_count: 4
  slug: telnyx-create-fqdn-request
- name: CreateIntegrationSecretRequest
  property_count: 5
  slug: telnyx-create-integration-secret-request
- name: Create iOS push credential request
  property_count: 4
  slug: telnyx-create-ios-push-credential-request
- name: Create IP Connection Request
  property_count: 23
  slug: telnyx-create-ip-connection-request
- name: Create Ip Request
  property_count: 3
  slug: telnyx-create-ip-request
- name: Create Managed Account Request
  property_count: 5
  slug: telnyx-create-managed-account-request
- name: CreateMCPServerRequest
  property_count: 5
  slug: telnyx-create-mcpserver-request
- name: CreateMessagingHostedNumberOrderRequest
  property_count: 2
  slug: telnyx-create-messaging-hosted-number-order-request
- name: CreateMessagingProfileRequest
  property_count: 18
  slug: telnyx-create-messaging-profile-request
- name: CreateMissionRequest
  property_count: 6
  slug: telnyx-create-mission-request
- name: CreateMsgReq
  property_count: 8
  slug: telnyx-create-msg-req
- name: CreateMultiPartDocServiceDocumentRequest
  property_count: 2
  slug: telnyx-create-multi-part-doc-service-document-request
- name: CreateNumberBlockOrderRequest
  property_count: 13
  slug: telnyx-create-number-block-order-request
- name: CreateNumberOrderRequest
  property_count: 5
  slug: telnyx-create-number-order-request
- name: CreateNumberReservationRequest
  property_count: 7
  slug: telnyx-create-number-reservation-request
- name: Outbound Voice Profile
  property_count: 14
  slug: telnyx-create-outbound-voice-profile-request
- name: CreatePortingOrderComment
  property_count: 1
  slug: telnyx-create-porting-order-comment
- name: CreatePortingOrder
  property_count: 3
  slug: telnyx-create-porting-order
- name: CreatePronunciationDictRequest
  property_count: 2
  slug: telnyx-create-pronunciation-dict-request
- name: Create Queue Request
  property_count: 2
  slug: telnyx-create-queue-request
- name: CreateRoomClientTokenRequest
  property_count: 2
  slug: telnyx-create-room-client-token-request
- name: CreateRoomCompositionRequest
  property_count: 7
  slug: telnyx-create-room-composition-request
- name: CreateRoomRequest
  property_count: 6
  slug: telnyx-create-room-request
- name: CreateSubNumberOrdersReportRequest
  property_count: 6
  slug: telnyx-create-sub-number-orders-report-request
- name: Create Texml Application Request
  property_count: 15
  slug: telnyx-create-texml-application-request
- name: Create UAC Connection Request
  property_count: 27
  slug: telnyx-create-uac-connection-request
- name: CreateUserBundlesBulkRequest
  property_count: 2
  slug: telnyx-create-user-bundles-bulk-request
- name: CreateVerifiedNumberResponse
  property_count: 2
  slug: telnyx-create-verified-number-response
- name: CreateVerifyProfileSMSRequest
  property_count: 6
  slug: telnyx-create-verify-profile-smsrequest
- name: CreatedUserBundlesResponse
  property_count: 1
  slug: telnyx-created-user-bundles-response
- name: CreatedVerificationCodesResponse
  property_count: 1
  slug: telnyx-created-verification-codes-response
- name: DefaultGateway
  property_count: 7
  slug: telnyx-default-gateway
- name: DetailRecordsSearchResponse
  property_count: 2
  slug: telnyx-detail-records-search-response
- name: Create Conference Participant Request
  property_count: 48
  slug: telnyx-dial-conference-participant-request
- name: DocServiceDocument
  property_count: 11
  slug: telnyx-doc-service-document
- name: DynamicEmergencyAddress
  property_count: 17
  slug: telnyx-dynamic-emergency-address
- name: DynamicEmergencyEndpoint
  property_count: 9
  slug: telnyx-dynamic-emergency-endpoint
- name: EligibilityNumbersRequest
  property_count: 1
  slug: telnyx-eligibility-numbers-request
- name: EmbeddingBucketRequest
  property_count: 5
  slug: telnyx-embedding-bucket-request
- name: EmbeddingResponse
  property_count: 1
  slug: telnyx-embedding-response
- name: EmbeddingSimilaritySearchRequest
  property_count: 3
  slug: telnyx-embedding-similarity-search-request
- name: EmbeddingSimilaritySearchResponse
  property_count: 1
  slug: telnyx-embedding-similarity-search-response
- name: EmbeddingUrlRequest
  property_count: 2
  slug: telnyx-embedding-url-request
- name: EnterpriseCreate
  property_count: 19
  slug: telnyx-enterprise-create
- name: EnterpriseListPublic
  property_count: 2
  slug: telnyx-enterprise-list-public
- name: EnterprisePublicWrapped
  property_count: 1
  slug: telnyx-enterprise-public-wrapped
- name: EnterpriseReputationCreate
  property_count: 2
  slug: telnyx-enterprise-reputation-create
- name: EnterpriseReputationPublicWrapped
  property_count: 1
  slug: telnyx-enterprise-reputation-public-wrapped
- name: EnterpriseReputationUpdateFrequency
  property_count: 1
  slug: telnyx-enterprise-reputation-update-frequency
- name: EnterpriseUpdate
  property_count: 16
  slug: telnyx-enterprise-update
- name: EnumObjecToObjecttResponse
  property_count: 0
  slug: telnyx-enum-objec-to-objectt-response
- name: EnumObjectListResponse
  property_count: 0
  slug: telnyx-enum-object-list-response
- name: EnumObjectToStringResponse
  property_count: 0
  slug: telnyx-enum-object-to-string-response
- name: EnumPaginatedResponse
  property_count: 3
  slug: telnyx-enum-paginated-response
- name: EnumStringListResponse
  property_count: 0
  slug: telnyx-enum-string-list-response
- name: SIMCardRegistration
  property_count: 6
  slug: telnyx-esim-purchase
- name: ExternalVetting
  property_count: 7
  slug: telnyx-external-vetting
- name: ExternalWdrGetDetailResponse
  property_count: 2
  slug: telnyx-external-wdr-get-detail-response
- name: FineTuningJob
  property_count: 9
  slug: telnyx-fine-tuning-job
- name: FineTuningJobListData
  property_count: 1
  slug: telnyx-fine-tuning-jobs-list-data
- name: Gather Using Speak Request
  property_count: 16
  slug: telnyx-gather-using-speak-request
- name: GenerateSpeechRequest
  property_count: 16
  slug: telnyx-generate-speech-request
- name: GlobalIpAssignment
  property_count: 10
  slug: telnyx-global-ip-assignment
- name: GlobalIpAssignmentUpdate
  property_count: 10
  slug: telnyx-global-ip-assignment-update
- name: GlobalIP
  property_count: 8
  slug: telnyx-global-ip
- name: GlobalIPHealthCheck
  property_count: 7
  slug: telnyx-global-iphealth-check
- name: ImportExternalVetting
  property_count: 3
  slug: telnyx-import-external-vetting
- name: InboundMessagePayload
  property_count: 27
  slug: telnyx-inbound-message-payload
- name: InexplicitNumberOrderRequest
  property_count: 5
  slug: telnyx-inexplicit-number-order-request
- name: inference-embedding_Assistant
  property_count: 33
  slug: telnyx-inference-embedding-assistant
- name: Initiate AI Call Request
  property_count: 39
  slug: telnyx-initiate-aicall-request
- name: Initiate Call Request
  property_count: 44
  slug: telnyx-initiate-call-request
- name: InsightTemplateCreateReq
  property_count: 4
  slug: telnyx-insight-template-create-req
- name: InsightTemplateUpdateReq
  property_count: 4
  slug: telnyx-insight-template-update-req
- name: IntegrationConnectionResponse
  property_count: 1
  slug: telnyx-integration-connection-response
- name: IntegrationConnectionsListResponse
  property_count: 1
  slug: telnyx-integration-connections-list-response
- name: Integration
  property_count: 7
  slug: telnyx-integration
- name: IntegrationSecretCreatedResponse
  property_count: 1
  slug: telnyx-integration-secret-created-response
- name: SecretsListData
  property_count: 2
  slug: telnyx-integration-secrets-list-data
- name: IntegrationsListResponse
  property_count: 1
  slug: telnyx-integrations-list-response
- name: IntrospectResponse
  property_count: 7
  slug: telnyx-introspect-response
- name: Invoice
  property_count: 6
  slug: telnyx-invoice
- name: Join Conference Request
  property_count: 14
  slug: telnyx-join-conference-request
- name: LedgerBillingGroupReport
  property_count: 7
  slug: telnyx-ledger-billing-group-report
- name: ListPushCredentialsResponse
  property_count: 2
  slug: telnyx-list-push-credentials-response
- name: ListVerifiedNumbersResponse
  property_count: 2
  slug: telnyx-list-verified-numbers-response
- name: Mobile Country Code
  property_count: 2
  slug: telnyx-mcc
- name: MCPServer
  property_count: 7
  slug: telnyx-mcpserver
- name: MCPServersListResponse
  property_count: 0
  slug: telnyx-mcpservers-list-response
- name: MdrDeleteDetailReportResponse
  property_count: 1
  slug: telnyx-mdr-delete-detail-report-response
- name: MdrDeleteUsageReportResponse
  property_count: 1
  slug: telnyx-mdr-delete-usage-report-response
- name: MdrDetailedRequest
  property_count: 12
  slug: telnyx-mdr-detailed-request
- name: MdrGetDetailReportByIdResponse
  property_count: 1
  slug: telnyx-mdr-get-detail-report-by-id-response
- name: MdrGetDetailReportResponse
  property_count: 2
  slug: telnyx-mdr-get-detail-report-response
- name: MdrGetDetailResponse
  property_count: 2
  slug: telnyx-mdr-get-detail-response
- name: MdrGetUsageReportByIdResponse
  property_count: 1
  slug: telnyx-mdr-get-usage-report-by-id-response
- name: MdrGetUsageReportsResponse
  property_count: 2
  slug: telnyx-mdr-get-usage-reports-response
- name: MdrPostDetailReportResponse
  property_count: 1
  slug: telnyx-mdr-post-detail-report-response
- name: MdrPostUsageReportRequest
  property_count: 4
  slug: telnyx-mdr-post-usage-report-request
- name: MdrUsageRequestLegacy
  property_count: 6
  slug: telnyx-mdr-usage-request-legacy
- name: messaging_PaginationMeta
  property_count: 4
  slug: telnyx-messaging-pagination-meta
- name: MetadataOverviewResponse
  property_count: 3
  slug: telnyx-metadata-overview-response
- name: MigrationParams
  property_count: 12
  slug: telnyx-migration-params
- name: MigrationSourceCoverageParams
  property_count: 2
  slug: telnyx-migration-source-coverage-params
- name: MigrationSourceParams
  property_count: 5
  slug: telnyx-migration-source-params
- name: MissionRunsListResponse
  property_count: 2
  slug: telnyx-mission-runs-list-response
- name: MissionsListResponse
  property_count: 2
  slug: telnyx-missions-list-response
- name: MobilePhoneNumber
  property_count: 22
  slug: telnyx-mobile-phone-number
- name: MobilePhoneNumberUpdate
  property_count: 11
  slug: telnyx-mobile-phone-number-update
- name: mobile_phone_numbers_PaginationMeta
  property_count: 4
  slug: telnyx-mobile-phone-numbers-pagination-meta
- name: MobileVoiceConnectionCreate
  property_count: 9
  slug: telnyx-mobile-voice-connection-create
- name: MobileVoiceConnection
  property_count: 13
  slug: telnyx-mobile-voice-connection
- name: MobileVoiceConnectionUpdate
  property_count: 9
  slug: telnyx-mobile-voice-connection-update
- name: mobile_voice_connections_PaginationMeta
  property_count: 4
  slug: telnyx-mobile-voice-connections-pagination-meta
- name: ModelsResponse
  property_count: 2
  slug: telnyx-models-response
- name: MonthlyChargesBreakdownResponse
  property_count: 1
  slug: telnyx-monthly-charges-breakdown-response
- name: MonthlyChargesSummaryResponse
  property_count: 1
  slug: telnyx-monthly-charges-summary-response
- name: NetworkCreate
  property_count: 5
  slug: telnyx-network-create
- name: NewBillingGroup
  property_count: 1
  slug: telnyx-new-billing-group
- name: NewLedgerBillingGroupReport
  property_count: 2
  slug: telnyx-new-ledger-billing-group-report
- name: NotificationChannel
  property_count: 6
  slug: telnyx-notification-channel
- name: NotificationEventCondition
  property_count: 12
  slug: telnyx-notification-event-condition
- name: NotificationEvent
  property_count: 6
  slug: telnyx-notification-event
- name: NotificationProfile
  property_count: 4
  slug: telnyx-notification-profile
- name: NotificationSetting
  property_count: 10
  slug: telnyx-notification-setting
- name: NumberOrderPhoneNumberRequirementGroupResponse
  property_count: 15
  slug: telnyx-number-order-phone-number-requirement-group-response
- name: OAuthClientCreateRequest
  property_count: 9
  slug: telnyx-oauth-client-create-request
- name: OAuthClient
  property_count: 16
  slug: telnyx-oauth-client
- name: OAuthClientUpdateRequest
  property_count: 8
  slug: telnyx-oauth-client-update-request
- name: OAuthDynamicRegistrationRequest
  property_count: 9
  slug: telnyx-oauth-dynamic-registration-request
- name: OAuthDynamicRegistrationResponse
  property_count: 12
  slug: telnyx-oauth-dynamic-registration-response
- name: OAuthGrant
  property_count: 6
  slug: telnyx-oauth-grant
- name: oauth_PaginationMeta
  property_count: 4
  slug: telnyx-oauth-pagination-meta
- name: OpenAIEmbeddingModelsResponse
  property_count: 2
  slug: telnyx-open-aiembedding-models-response
- name: OpenAIEmbeddingRequest
  property_count: 5
  slug: telnyx-open-aiembedding-request
- name: OpenAIEmbeddingResponse
  property_count: 4
  slug: telnyx-open-aiembedding-response
- name: OptOutListResponse
  property_count: 2
  slug: telnyx-opt-out-list-response
- name: OutboundMessagePayloadCancelled
  property_count: 28
  slug: telnyx-outbound-message-payload-cancelled
- name: OutboundMessagePayload
  property_count: 29
  slug: telnyx-outbound-message-payload
- name: PaginatedBillingBundlesResponse
  property_count: 2
  slug: telnyx-paginated-billing-bundles-response
- name: PaginatedUserBundlesResponse
  property_count: 2
  slug: telnyx-paginated-user-bundles-response
- name: Paginated[VerificationRequestStatus]
  property_count: 2
  slug: telnyx-paginated-verification-request-status
- name: Paginated[VerificationStatusHistoryEntry]
  property_count: 2
  slug: telnyx-paginated-verification-status-history-entry
- name: PaginationMeta
  property_count: 4
  slug: telnyx-pagination-meta
- name: PaginationMetaSimple
  property_count: 4
  slug: telnyx-pagination-meta-simple
- name: PatchRoomRequest
  property_count: 6
  slug: telnyx-patch-room-request
- name: PatchWabaSettingsRequest
  property_count: 6
  slug: telnyx-patch-waba-settings-request
- name: PhoneNumberBlocksJobDeletePhoneNumberBlockRequest
  property_count: 1
  slug: telnyx-phone-number-blocks-job-delete-phone-number-block-request
- name: PhoneNumberBlocksJob
  property_count: 9
  slug: telnyx-phone-number-blocks-job
- name: PhoneNumberBundleStatusChangeRequest
  property_count: 1
  slug: telnyx-phone-number-bundle-status-change-request
- name: PhoneNumberCampaignCreate
  property_count: 2
  slug: telnyx-phone-number-campaign-create
- name: PhoneNumberCampaign
  property_count: 10
  slug: telnyx-phone-number-campaign
- name: PhoneNumberEnableEmergencyRequest
  property_count: 2
  slug: telnyx-phone-number-enable-emergency-request
- name: PhoneNumberStatusResponsePaginated
  property_count: 1
  slug: telnyx-phone-number-status-response-paginated
- name: PhoneNumberVerifyOwnershipResponse
  property_count: 3
  slug: telnyx-phone-number-verify-ownership-response
- name: PhoneNumberWithMessagingSettings
  property_count: 15
  slug: telnyx-phone-number-with-messaging-settings
- name: PhoneNumberWithVoiceSettings
  property_count: 14
  slug: telnyx-phone-number-with-voice-settings
- name: PhoneNumbersJobDeletePhoneNumbersRequest
  property_count: 1
  slug: telnyx-phone-numbers-job-delete-phone-numbers-request
- name: PhoneNumbersJob
  property_count: 11
  slug: telnyx-phone-numbers-job
- name: PhoneNumbersJobUpdateEmergencySettingsRequest
  property_count: 3
  slug: telnyx-phone-numbers-job-update-emergency-settings-request
- name: PhoneNumbersJobUpdatePhoneNumbersRequest
  property_count: 9
  slug: telnyx-phone-numbers-job-update-phone-numbers-request
- name: Public land mobile network
  property_count: 2
  slug: telnyx-plmn
- name: PLMNCode
  property_count: 0
  slug: telnyx-plmncode
- name: PresignedObjectUrlParams
  property_count: 1
  slug: telnyx-presigned-object-url-params
- name: PresignedObjectUrl
  property_count: 1
  slug: telnyx-presigned-object-url
- name: ProfileMetricsHighLevel
  property_count: 0
  slug: telnyx-profile-metrics-high-level
- name: ProfileMetrics
  property_count: 0
  slug: telnyx-profile-metrics
- name: PronunciationDictListResponse
  property_count: 2
  slug: telnyx-pronunciation-dict-list-response
- name: PronunciationDictResponse
  property_count: 1
  slug: telnyx-pronunciation-dict-response
- name: PublicInternetGatewayCreate
  property_count: 9
  slug: telnyx-public-internet-gateway-create
- name: PublicTextClusteringRequest
  property_count: 5
  slug: telnyx-public-text-clustering-request
- name: PushCredentialResponse
  property_count: 1
  slug: telnyx-push-credential-response
- name: RCSAgentUpdate
  property_count: 3
  slug: telnyx-rcsagent-update
- name: RCSCapabilityListRequest
  property_count: 2
  slug: telnyx-rcscapability-list-request
- name: RCSDeeplinkResponse
  property_count: 1
  slug: telnyx-rcsdeeplink-response
- name: RCSMessage
  property_count: 8
  slug: telnyx-rcsmessage
- name: RCSResponse
  property_count: 1
  slug: telnyx-rcsresponse
- name: RCSTestNumberInviteResponse
  property_count: 1
  slug: telnyx-rcstest-number-invite-response
- name: RecordTypeMetadataResponse
  property_count: 7
  slug: telnyx-record-type-metadata-response
- name: RefreshRoomClientTokenRequest
  property_count: 2
  slug: telnyx-refresh-room-client-token-request
- name: ReputationPhoneNumberCreate
  property_count: 1
  slug: telnyx-reputation-phone-number-create
- name: ReputationPhoneNumberList
  property_count: 2
  slug: telnyx-reputation-phone-number-list
- name: ReputationPhoneNumberListWithReputation
  property_count: 2
  slug: telnyx-reputation-phone-number-list-with-reputation
- name: ReputationPhoneNumberWithReputation
  property_count: 1
  slug: telnyx-reputation-phone-number-with-reputation
- name: RequirementGroup
  property_count: 10
  slug: telnyx-requirement-group
- name: ResourceMetadata
  property_count: 2
  slug: telnyx-resource-metadata
- name: Send fax multipart request
  property_count: 9
  slug: telnyx-send-fax-multipart-request
- name: Send fax request
  property_count: 15
  slug: telnyx-send-fax-request
- name: SharedCampaignRecordSet
  property_count: 3
  slug: telnyx-shared-campaign-record-set
- name: SimCardDataUsageNotification
  property_count: 6
  slug: telnyx-sim-card-data-usage-notification
- name: SimCardOrderCreate
  property_count: 2
  slug: telnyx-sim-card-order-create
- name: SIMCardGroupCreate
  property_count: 2
  slug: telnyx-simcard-group-create
- name: SIMCardGroupPatch
  property_count: 2
  slug: telnyx-simcard-group-patch
- name: SIMCardRegistrationCodeValidations
  property_count: 1
  slug: telnyx-simcard-registration-code-validations
- name: SIMCardRegistration
  property_count: 4
  slug: telnyx-simcard-registration
- name: SIMCard
  property_count: 28
  slug: telnyx-simcard
- name: Speak Request
  property_count: 11
  slug: telnyx-speak-request
- name: SSLCertificate
  property_count: 6
  slug: telnyx-sslcertificate
- name: standard_MdrGetUsageReportsResponse
  property_count: 2
  slug: telnyx-standard-mdr-get-usage-reports-response
- name: Start Conference Recording Request
  property_count: 7
  slug: telnyx-start-conference-recording-request
- name: StoredPaymentTransactionRequest
  property_count: 1
  slug: telnyx-stored-payment-transaction-request
- name: StoredPaymentTransactionResponse
  property_count: 1
  slug: telnyx-stored-payment-transaction-response
- name: SttClientEvent
  property_count: 0
  slug: telnyx-stt-client-event
- name: SttDeleteDetailReportResponse
  property_count: 1
  slug: telnyx-stt-delete-detail-report-response
- name: SttDetailedRequest
  property_count: 2
  slug: telnyx-stt-detailed-request
- name: SttGetDetailReportByIdResponse
  property_count: 1
  slug: telnyx-stt-get-detail-report-by-id-response
- name: SttGetDetailReportResponse
  property_count: 1
  slug: telnyx-stt-get-detail-report-response
- name: SttPostDetailReportResponse
  property_count: 1
  slug: telnyx-stt-post-detail-report-response
- name: SttUsageReportResponse
  property_count: 1
  slug: telnyx-stt-usage-report-response
- name: SubNumberOrderRequirementGroupResponse
  property_count: 1
  slug: telnyx-sub-number-order-requirement-group-response
- name: SummaryRequest
  property_count: 3
  slug: telnyx-summary-request
- name: SummaryResponseData
  property_count: 1
  slug: telnyx-summary-response-data
- name: TaskStatusResponse
  property_count: 1
  slug: telnyx-task-status-response
- name: TelcoDataGetUsageReportByIdResponse
  property_count: 1
  slug: telnyx-telco-data-get-usage-report-by-id-response
- name: TelcoDataGetUsageReportsResponse
  property_count: 2
  slug: telnyx-telco-data-get-usage-reports-response
- name: TelcoDataPostUsageReportResponse
  property_count: 1
  slug: telnyx-telco-data-post-usage-report-response
- name: TelcoDataUsageRequest
  property_count: 4
  slug: telnyx-telco-data-usage-request
- name: TelephonyCredentialCreateRequest
  property_count: 4
  slug: telnyx-telephony-credential-create-request
- name: TelephonyCredentialUpdateRequest
  property_count: 4
  slug: telnyx-telephony-credential-update-request
- name: TelnyxBrand
  property_count: 38
  slug: telnyx-telnyx-brand
- name: TelnyxCampaign_CSP
  property_count: 50
  slug: telnyx-telnyx-campaign-csp
- name: TelnyxDownstreamCampaignRecordSet
  property_count: 3
  slug: telnyx-telnyx-downstream-campaign-record-set
- name: TelnyxDownstreamCampaign
  property_count: 37
  slug: telnyx-telnyx-downstream-campaign
- name: TestRunResponse
  property_count: 12
  slug: telnyx-test-run-response
- name: TextClusteringResponseData
  property_count: 1
  slug: telnyx-text-clustering-response-data
- name: VerificationRequest
  property_count: 33
  slug: telnyx-tfverification-request
- name: TokenRequest
  property_count: 8
  slug: telnyx-token-request
- name: TokenResponse
  property_count: 5
  slug: telnyx-token-response
- name: Transfer Call Request
  property_count: 38
  slug: telnyx-transfer-call-request
- name: UnusedUserBundlesResponse
  property_count: 1
  slug: telnyx-unused-user-bundles-response
- name: UpdateAssistantRequest
  property_count: 28
  slug: telnyx-update-assistant-request
- name: Update Authentication Provider Request
  property_count: 5
  slug: telnyx-update-authentication-provider-request
- name: UpdateBillingGroup
  property_count: 1
  slug: telnyx-update-billing-group
- name: UpdateBrand
  property_count: 25
  slug: telnyx-update-brand
- name: Update Call Control Application Request
  property_count: 15
  slug: telnyx-update-call-control-application-request
- name: Update Call Request
  property_count: 8
  slug: telnyx-update-call-request
- name: UpdateCampaignRequest
  property_count: 11
  slug: telnyx-update-campaign-request
- name: Update Conference Request
  property_count: 5
  slug: telnyx-update-conference-request
- name: UpdateConversationRequest
  property_count: 1
  slug: telnyx-update-conversation-request
- name: Update Credential Connection Request
  property_count: 25
  slug: telnyx-update-credential-connection-request
- name: Update External Connection Request
  property_count: 7
  slug: telnyx-update-external-connection-request
- name: Update Fax Application Request
  property_count: 10
  slug: telnyx-update-fax-application-request
- name: Update FQDN Connection Request
  property_count: 23
  slug: telnyx-update-fqdn-connection-request
- name: Update FQDN Request
  property_count: 4
  slug: telnyx-update-fqdn-request
- name: Update Ip Connection Request
  property_count: 23
  slug: telnyx-update-ip-connection-request
- name: Update Ip Request
  property_count: 3
  slug: telnyx-update-ip-request
- name: Update Managed Account Global Outbound Channels Request
  property_count: 1
  slug: telnyx-update-managed-account-global-channel-limit-request
- name: Update Managed Account Request
  property_count: 1
  slug: telnyx-update-managed-account-request
- name: UpdateMCPServerRequest
  property_count: 7
  slug: telnyx-update-mcpserver-request
- name: Upload media multipart request
  property_count: 2
  slug: telnyx-update-media-multipart-request
- name: Upload media request
  property_count: 2
  slug: telnyx-update-media-request
- name: UpdateMessagingProfileRequest
  property_count: 20
  slug: telnyx-update-messaging-profile-request
- name: UpdateMissionRequest
  property_count: 6
  slug: telnyx-update-mission-request
- name: UpdateMissionRunRequest
  property_count: 5
  slug: telnyx-update-mission-run-request
- name: UpdateNumberOrderPhoneNumberRequest
  property_count: 1
  slug: telnyx-update-number-order-phone-number-request
- name: UpdateNumberOrderRequest
  property_count: 2
  slug: telnyx-update-number-order-request
- name: Outbound Voice Profile
  property_count: 14
  slug: telnyx-update-outbound-voice-profile-request
- name: UpdateCampaignRequest
  property_count: 2
  slug: telnyx-update-partner-campaign-request
- name: UpdatePhoneNumberMessagingSettingsRequest
  property_count: 3
  slug: telnyx-update-phone-number-messaging-settings-request
- name: UpdatePhoneNumberRequest
  property_count: 8
  slug: telnyx-update-phone-number-request
- name: UpdatePhoneNumberVoiceSettingsRequest
  property_count: 9
  slug: telnyx-update-phone-number-voice-settings-request
- name: UpdatePortingOrder
  property_count: 12
  slug: telnyx-update-porting-order
- name: UpdatePronunciationDictRequest
  property_count: 2
  slug: telnyx-update-pronunciation-dict-request
- name: Update Queue Request
  property_count: 1
  slug: telnyx-update-queue-request
- name: Update Queued Call Request
  property_count: 1
  slug: telnyx-update-queued-call-request
- name: UpdateShortCodeRequest
  property_count: 2
  slug: telnyx-update-short-code-request
- name: UpdateSubNumberOrderRequest
  property_count: 1
  slug: telnyx-update-sub-number-order-request
- name: Update Texml Application Request
  property_count: 15
  slug: telnyx-update-texml-application-request
- name: Update UAC Connection Request
  property_count: 27
  slug: telnyx-update-uac-connection-request
- name: UpdateVerifyProfileSMSRequest
  property_count: 6
  slug: telnyx-update-verify-profile-smsrequest
- name: UploadFileMessagingHostedNumberOrderRequest
  property_count: 2
  slug: telnyx-upload-file-messaging-hosted-number-order-request
- name: Upload media multipart request
  property_count: 3
  slug: telnyx-upload-media-multipart-request
- name: Upload media request
  property_count: 3
  slug: telnyx-upload-media-request
- name: UsageReportsOptionsResponse
  property_count: 1
  slug: telnyx-usage-reports-options-response
- name: UsageReportsResponse
  property_count: 2
  slug: telnyx-usage-reports-response
- name: UsageRequestLegacy
  property_count: 7
  slug: telnyx-usage-request-legacy
- name: UsecaseMetadata
  property_count: 7
  slug: telnyx-usecase-metadata
- name: UserAddressCreate
  property_count: 14
  slug: telnyx-user-address-create
- name: UserBundleCreateResponse
  property_count: 1
  slug: telnyx-user-bundle-create-response
- name: UserBundleResourcesResponse
  property_count: 1
  slug: telnyx-user-bundle-resources-response
- name: ValidateAddressRequest
  property_count: 6
  slug: telnyx-validate-address-request
- name: ValidationCodesRequest
  property_count: 1
  slug: telnyx-validation-codes-request
- name: VerificationCodesRequest
  property_count: 2
  slug: telnyx-verification-codes-request
- name: VerificationRequestEgress
  property_count: 36
  slug: telnyx-verification-request-egress
- name: VerificationRequestStatus
  property_count: 38
  slug: telnyx-verification-request-status
- name: VerifiedNumberResponseDataWrapper
  property_count: 1
  slug: telnyx-verified-number-response-data-wrapper
- name: VirtualCrossConnectCreate
  property_count: 22
  slug: telnyx-virtual-cross-connect-create
- name: VirtualCrossConnectPatch
  property_count: 6
  slug: telnyx-virtual-cross-connect-patch
- name: VoiceCloneListResponse
  property_count: 2
  slug: telnyx-voice-clone-list-response
- name: VoiceCloneRequest
  property_count: 0
  slug: telnyx-voice-clone-request
- name: VoiceCloneResponse
  property_count: 1
  slug: telnyx-voice-clone-response
- name: VoiceCloneUpdateRequest
  property_count: 3
  slug: telnyx-voice-clone-update-request
- name: VoiceCloneUploadRequest
  property_count: 0
  slug: telnyx-voice-clone-upload-request
- name: VoiceDesignListResponse
  property_count: 2
  slug: telnyx-voice-design-list-response
- name: VoiceDesignRequest
  property_count: 11
  slug: telnyx-voice-design-request
- name: VoiceDesignResponse
  property_count: 1
  slug: telnyx-voice-design-response
- name: VoiceDesignUpdateRequest
  property_count: 1
  slug: telnyx-voice-design-update-request
- name: VoiceDesignUpdatedResponse
  property_count: 1
  slug: telnyx-voice-design-updated-response
- name: VoicemailRequest
  property_count: 2
  slug: telnyx-voicemail-request
- name: VoicesResponse
  property_count: 1
  slug: telnyx-voices-response
- name: WdrReportRequest
  property_count: 2
  slug: telnyx-wdr-report-request
- name: webhook_delivery
  property_count: 8
  slug: telnyx-webhook-delivery
- name: WhatsappCreateTemplateRequest
  property_count: 5
  slug: telnyx-whatsapp-create-template-request
- name: WhatsappMessage
  property_count: 6
  slug: telnyx-whatsapp-message
- name: WhatsappPatchCallingSettingsRequest
  property_count: 1
  slug: telnyx-whatsapp-patch-calling-settings-request
- name: WhatsappPhoneNumberVerificationRequest
  property_count: 4
  slug: telnyx-whatsapp-phone-number-verification-request
- name: WhatsappProfilePhotoResponse
  property_count: 1
  slug: telnyx-whatsapp-profile-photo-response
- name: WhatsappResendVerificationRequest
  property_count: 1
  slug: telnyx-whatsapp-resend-verification-request
- name: WhatsappResponse
  property_count: 1
  slug: telnyx-whatsapp-response
- name: WhatsappUpdateProfileRequest
  property_count: 8
  slug: telnyx-whatsapp-update-profile-request
- name: WhatsappUpdateTemplateRequest
  property_count: 2
  slug: telnyx-whatsapp-update-template-request
- name: WhatsappVerifyCodeRequest
  property_count: 1
  slug: telnyx-whatsapp-verify-code-request
- name: WireguardInterfaceCreate
  property_count: 11
  slug: telnyx-wireguard-interface-create
- name: WireguardPeerCreate
  property_count: 8
  slug: telnyx-wireguard-peer-create
- name: WireguardPeerPatch
  property_count: 1
  slug: telnyx-wireguard-peer-patch
- name: wireless_Id
  property_count: 0
  slug: telnyx-wireless-id
- name: Region
  property_count: 4
  slug: telnyx-wireless-region
- name: X402QuoteRequest
  property_count: 1
  slug: telnyx-x402-quote-request
- name: X402QuoteResponse
  property_count: 1
  slug: telnyx-x402-quote-response
- name: X402SettleRequest
  property_count: 2
  slug: telnyx-x402-settle-request
- name: X402TransactionResponse
  property_count: 1
  slug: telnyx-x402-transaction-response
jsonld:
- class_count: 0
  name: Telnyx Agent Onboarding Faq Context
  property_count: 0
  slug: telnyx-agent-onboarding-faq
- class_count: 0
  name: Telnyx Agent Onboarding Howto Context
  property_count: 0
  slug: telnyx-agent-onboarding-howto
- class_count: 120
  name: Telnyx Context
  property_count: 261
  slug: telnyx-context
layout: provider
mcp_servers:
- description: ''
  name: Telnyx MCP Server
  slug: mcp-json
- description: Remote MCP server at api.telnyx.com over streamable HTTP requiring an API key; 6 tools listed.
  name: Telnyx MCP Server
  slug: io-github-team-telnyx-telnyx-mcp
modified: '2026-10-08'
name: Telnyx
nav: Providers
network: true
overview: 'Telnyx publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 237 APIs, including Access Tokens API, Addresses API, Advanced Number Orders API, and 234 more. Tagged areas include Communications, CPaaS, Voice, SMS, and IoT.


  The Telnyx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 1 Spectral governance ruleset.


  Telnyx''s developer surface includes authentication, CLI, changelog, pricing, engineering blog, documentation, API reference, and 110 more developer resources.'
plans:
- name: Telnyx Plans Pricing
  plan_count: 19
  slug: telnyx-plans-pricing
- name: Telnyx Price Estimates
  plan_count: 0
  slug: telnyx-price-estimates
random_paper: 36
rate_limits:
- limit_count: 7
  name: Telnyx Rate Limits
  slug: telnyx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Telnyx API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: telnyx-rules
scopes:
- name: Telnyx Scopes
  scope_count: 33
  slug: telnyx-scopes
  summary_line: 33 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 93.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.43
      facet: regulatory
      mean: 20.4
      score: 49.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 84.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 92.95
  coverage:
    artifact_dirs: 51
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 35.6
    contract_quality: 86.5
    developer_ergonomics: 93.0
    discoverability: 96.7
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 93.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 89.0
      total: 237
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 49.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/telnyx/telnyx-2026-06-20T195051.png
security:
- kind: authentication
  name: Telnyx Authentication
  slug: telnyx-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Telnyx Domain Security
  slug: telnyx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Telnyx Vulnerability Disclosure
  slug: telnyx-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Telnyx Trust Center
  slug: telnyx-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 12
skills:
- name: telnyx-ai-assistants-curl
  slug: telnyx-ai-assistants-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-ai-assistants-curl.md
- name: telnyx-cli
  slug: telnyx-cli
  url: https://artifacts.apis.io/telnyx/skills/telnyx-cli.md
- name: telnyx-create-and-manage-number-order
  slug: telnyx-create-and-manage-number-order
  url: https://artifacts.apis.io/telnyx/skills/telnyx-create-and-manage-number-order.md
- name: telnyx-messaging-curl
  slug: telnyx-messaging-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-messaging-curl.md
- name: telnyx-numbers-curl
  slug: telnyx-numbers-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-numbers-curl.md
- name: telnyx-oauth-curl
  slug: telnyx-oauth-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-oauth-curl.md
- name: telnyx-provision-number
  slug: telnyx-provision-number
  url: https://artifacts.apis.io/telnyx/skills/telnyx-provision-number.md
- name: telnyx-send-sms
  slug: telnyx-send-sms
  url: https://artifacts.apis.io/telnyx/skills/telnyx-send-sms.md
- name: telnyx-verify-curl
  slug: telnyx-verify-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-verify-curl.md
- name: telnyx-voice-curl
  slug: telnyx-voice-curl
  url: https://artifacts.apis.io/telnyx/skills/telnyx-voice-curl.md
- name: telnyx-x402-create-quote-and-settle-payment
  slug: telnyx-x402-create-quote-and-settle-payment
  url: https://artifacts.apis.io/telnyx/skills/telnyx-x402-create-quote-and-settle-payment.md
- name: telnyx-x402-payment
  slug: telnyx-x402-payment
  url: https://artifacts.apis.io/telnyx/skills/telnyx-x402-payment.md
slug: telnyx
tags:
- Communications
- CPaaS
- Voice
- SMS
- IoT
- Telecommunications
- Messaging
- Artificial Intelligence
- MCP
- Voice AI
- Phone Numbers
- Inference
- Number Verification
- Phone Verification
- OTP
- 2FA
- Lookup
- Verify
- Number Lookup
- CNAM
- Identity
- Fraud Prevention
use_cases:
- description: Let an agent send and receive text messages through one API, with a clear error code for every refusal and a per-message delivery status from the carrier.
  name: Send SMS from an AI agent
- description: Send one-time passcodes by SMS or voice and check them with the Verify API, without building code storage yourself.
  name: Verification codes and 2FA
- description: Send transactional texts such as reminders, alerts and order updates from registered numbers, with delivery webhooks.
  name: Appointment reminders and notifications
- description: Run AI assistants that answer and place phone calls, with call control, speech-to-text and text-to-speech on the same network.
  name: Voice AI agents
- description: Search, order, configure and port local, toll-free and international numbers programmatically.
  name: Phone number provisioning
- description: Receive inbound SMS, MMS and WhatsApp messages by webhook and reply from the same number, for support and conversational flows.
  name: Two-way support messaging
website: https://telnyx.com/
---
