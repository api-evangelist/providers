---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 2
  name: Recall.ai Agentic Access
  operation_count: 111
  slug: recall-ai-agentic-access
  summary_line: 111 operations · 66 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The audio_mixed API from Recall.ai — 2 operation(s) for audio_mixed.
  name: Recall.ai Audio Mixed API
  phrasing_intents:
  - id: audio_mixed_list
    intent: List mixed audio transcripts
    question: Which mixed audio transcripts have been processed?
  - id: audio_mixed_retrieve
    intent: Get a mixed audio transcript
    question: How do I fetch a mixed audio transcript?
  - id: audio_mixed_partial_update
    intent: Update a mixed audio transcript
    question: Can I add metadata to a mixed audio transcript?
  - id: audio_mixed_destroy
    intent: Delete a mixed audio transcript
    question: Can I delete a mixed audio transcript?
  phrasing_ops: 4
  slug: recall-ai-audio-mixed-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The audio_separate API from Recall.ai — 2 operation(s) for audio_separate.
  name: Recall.ai Audio Separate API
  phrasing_intents:
  - id: audio_separate_list
    intent: List audio separation jobs
    question: Which audio separation jobs have I run?
  - id: audio_separate_retrieve
    intent: Get an audio separation job
    question: How do I check the status of one audio separation?
  - id: audio_separate_partial_update
    intent: Update an audio separation job
    question: Can I add metadata to an audio separation job?
  - id: audio_separate_destroy
    intent: Delete an audio separation job
    question: Can I delete an audio separation I no longer need?
  phrasing_ops: 4
  slug: recall-ai-audio-separate-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The billing API from Recall.ai — 1 operation(s) for billing.
  name: Recall.ai Billing API
  phrasing_intents:
  - id: billing_usage_retrieve
    intent: Get bot usage statistics
    question: How much have my bots used so far?
  phrasing_ops: 1
  slug: recall-ai-billing-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The bot API from Recall.ai — 14 operation(s) for bot.
  name: Recall.ai Bot API
  phrasing_intents:
  - id: bot_list
    intent: List bots
    question: Which bots have joined calls in a given meeting?
  - id: bot_create
    intent: Create a bot
    question: How do I create a bot that joins a Zoom call automatically?
  - id: bot_retrieve
    intent: Get a bot
    question: What meeting URL and status does a specific bot have?
  - id: bot_partial_update
    intent: Update a scheduled bot
    question: How do I change when an existing bot joins a call?
  - id: bot_destroy
    intent: Delete a scheduled bot
    question: Can I delete a bot that hasn't joined a call yet?
  - id: bot_delete_media_create
    intent: Delete a bot's stored media
    question: Can I wipe all media a bot stored from a call?
  - id: bot_leave_call_create
    intent: Remove a bot from a call
    question: How do I pull a bot out of a meeting it is in?
  - id: bot_output_audio_create
    intent: Send audio to a bot's output
    question: Can I push audio into a bot's output stream?
  phrasing_ops: 21
  slug: recall-ai-bot-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The calendar-v1 API from Recall.ai — 7 operation(s) for calendar-v1.
  name: Recall.ai Calendar V1 API
  phrasing_intents:
  - id: calendar_authenticate_create
    intent: Get a calendar auth token
    question: How do I get an auth token for a user's calendar?
  - id: calendar_meetings_list
    intent: List calendar meetings
    question: What meetings are on the calendar?
  - id: calendar_meetings_refresh_create
    intent: Resync calendar meetings
    question: How do I force a resync of my calendar meetings?
  - id: calendar_meetings_retrieve
    intent: Get a calendar meeting
    question: What are the details of one meeting?
  - id: calendar_meetings_update
    intent: Override recording for a meeting
    question: How do I force a meeting to record even if the user said not to?
  - id: calendar_user_retrieve
    intent: Get a calendar user
    question: Which calendar user is connected?
  - id: calendar_user_update
    intent: Update a calendar user's preferences
    question: How do I change a user's recording preferences?
  - id: calendar_user_destroy
    intent: Disconnect and delete a calendar user
    question: How do I disconnect a calendar and delete the user?
  phrasing_ops: 10
  slug: recall-ai-calendar-v1-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The calendar-v2 API from Recall.ai — 6 operation(s) for calendar-v2.
  name: Recall.ai Calendar V2 API
  phrasing_intents:
  - id: calendar_events_list
    intent: List calendar events
    question: What meetings are on a calendar this week?
  - id: calendar_events_retrieve
    intent: Get a calendar event
    question: Can I fetch one calendar event by its ID?
  - id: calendar_events_bot_create
    intent: Schedule a bot on a calendar event
    question: How do I attach a bot to a calendar event?
  - id: calendar_events_bot_destroy
    intent: Remove the bot from a calendar event
    question: Can I detach a bot from a calendar event?
  - id: calendars_list
    intent: List connected calendars
    question: Which calendars are connected to my workspace?
  - id: calendars_create
    intent: Connect a calendar
    question: How do I connect my Google Calendar to Recall?
  - id: calendars_retrieve
    intent: Get a connected calendar
    question: Can I look up a calendar by its ID?
  - id: calendars_partial_update
    intent: Update a connected calendar
    question: Can I change the webhook URL on an existing calendar?
  phrasing_ops: 10
  slug: recall-ai-calendar-v2-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The google-login API from Recall.ai — 2 operation(s) for google-login.
  name: Recall.ai Google Login API
  phrasing_intents:
  - id: google_logins_list
    intent: List Google logins for SSO
    question: Which Google logins are configured for SSO in my workspace?
  - id: google_logins_create
    intent: Add a Google login for SSO
    question: How do I add a Google account as a login for SSO?
  - id: google_logins_retrieve
    intent: Get a Google login
    question: What certificate and private key are stored for one Google login?
  - id: google_logins_update
    intent: Replace a Google login's SSO settings
    question: How do I fully replace a Google login's certificate and private key?
  - id: google_logins_partial_update
    intent: Turn on or off a Google login
    question: Can I deactivate a Google login without deleting it?
  - id: google_logins_destroy
    intent: Delete a Google login
    question: How do I remove a Google login from SSO?
  phrasing_ops: 6
  slug: recall-ai-google-login-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The google-login-group API from Recall.ai — 2 operation(s) for google-login-group.
  name: Recall.ai Google Login Group API
  phrasing_intents:
  - id: google_login_groups_list
    intent: List Google login groups
    question: Which Google login groups exist in my workspace?
  - id: google_login_groups_create
    intent: Create a Google login group
    question: How do I create a new Google login group for my bots?
  - id: google_login_groups_retrieve
    intent: Get a Google login group
    question: What login mode does a specific Google login group use?
  - id: google_login_groups_update
    intent: Replace a Google login group
    question: How do I overwrite a Google login group's name and login mode?
  - id: google_login_groups_partial_update
    intent: Rename or change a login mode on a group
    question: Can I rename a Google login group without touching its login mode?
  - id: google_login_groups_destroy
    intent: Delete a Google login group
    question: How do I delete a Google login group I no longer use?
  phrasing_ops: 6
  slug: recall-ai-google-login-group-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The meeting-direct-connect API from Recall.ai — 2 operation(s) for meeting-direct-connect.
  name: Recall.ai Meeting Direct Connect API
  phrasing_intents:
  - id: meeting_direct_connect_list
    intent: List meeting direct connects
    question: Which meeting direct connects are set up for my workspace?
  - id: meeting_direct_connect_create
    intent: Create a meeting direct connect
    question: How do I connect my Zoom or Google Meet account for meeting direct?
  - id: meeting_direct_connect_retrieve
    intent: Get a meeting direct connect
    question: What are the settings of one meeting direct connect?
  phrasing_ops: 3
  slug: recall-ai-meeting-direct-connect-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The meeting_metadata API from Recall.ai — 2 operation(s) for meeting_metadata.
  name: Recall.ai Meeting Metadata API
  phrasing_intents:
  - id: meeting_metadata_list
    intent: List meeting metadata
    question: Which meeting metadata records have been created since a date?
  - id: meeting_metadata_retrieve
    intent: Get meeting metadata
    question: What is the status of a specific meeting metadata record?
  - id: meeting_metadata_partial_update
    intent: Update meeting metadata
    question: Can I update the metadata on a meeting metadata record?
  - id: meeting_metadata_destroy
    intent: Delete meeting metadata
    question: Can I delete a meeting metadata record?
  phrasing_ops: 4
  slug: recall-ai-meeting-metadata-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The participant_events API from Recall.ai — 2 operation(s) for participant_events.
  name: Recall.ai Participant Events API
  phrasing_intents:
  - id: participant_events_list
    intent: List participant events
    question: Which participant events were created for a recording?
  - id: participant_events_retrieve
    intent: Get a participant event
    question: What happened in a participant's session?
  - id: participant_events_partial_update
    intent: Update a participant event
    question: Can I add metadata to a participant event?
  - id: participant_events_destroy
    intent: Delete a participant event
    question: Can I delete a participant event?
  phrasing_ops: 4
  slug: recall-ai-participant-events-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The realtime_endpoint API from Recall.ai — 2 operation(s) for realtime_endpoint.
  name: Recall.ai Realtime Endpoint API
  phrasing_intents:
  - id: realtime_endpoint_list
    intent: List realtime endpoints
    question: Which RTMP or websocket endpoints are running for a recording?
  - id: realtime_endpoint_retrieve
    intent: Get a realtime endpoint
    question: What is the status of one realtime endpoint?
  - id: realtime_endpoint_partial_update
    intent: Update a realtime endpoint's metadata
    question: Can I add metadata to an existing realtime endpoint?
  phrasing_ops: 3
  slug: recall-ai-realtime-endpoint-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The recording API from Recall.ai — 3 operation(s) for recording.
  name: Recall.ai Recording API
  phrasing_intents:
  - id: recording_list
    intent: List call recordings
    question: Which recordings have been processed for a bot?
  - id: recording_retrieve
    intent: Get a recording
    question: How do I fetch one recording by ID?
  - id: recording_partial_update
    intent: Update a recording's metadata
    question: Can I add metadata to an existing recording?
  - id: recording_destroy
    intent: Delete a recording
    question: How do I delete a recording?
  - id: recording_create_transcript_create
    intent: Create a transcript for a recording
    question: How do I generate a transcript from a recording?
  phrasing_ops: 5
  slug: recall-ai-recording-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The sdk_upload API from Recall.ai — 2 operation(s) for sdk_upload.
  name: Recall.ai SDK Upload API
  phrasing_intents:
  - id: sdk_upload_list
    intent: List desktop SDK uploads
    question: Which desktop SDK uploads have I sent?
  - id: sdk_upload_create
    intent: Upload a desktop SDK recording
    question: How do I send a desktop SDK recording to Recall?
  - id: sdk_upload_retrieve
    intent: Get a desktop SDK upload
    question: What are the details of one desktop SDK upload?
  phrasing_ops: 3
  slug: recall-ai-sdk-upload-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The transcript API from Recall.ai — 2 operation(s) for transcript.
  name: Recall.ai Transcript API
  phrasing_intents:
  - id: transcript_list
    intent: List transcripts of recordings
    question: Which recordings have transcripts that failed to process?
  - id: transcript_retrieve
    intent: Get a transcript
    question: What does a specific transcript say?
  - id: transcript_partial_update
    intent: Add metadata to a transcript
    question: Can I attach metadata to a transcript?
  - id: transcript_destroy
    intent: Delete a transcript
    question: Can I delete a transcript I no longer need?
  phrasing_ops: 4
  slug: recall-ai-transcript-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The video_mixed API from Recall.ai — 2 operation(s) for video_mixed.
  name: Recall.ai Video Mixed API
  phrasing_intents:
  - id: video_mixed_list
    intent: List mixed video artifacts
    question: Which mixed video artifacts have been processed?
  - id: video_mixed_retrieve
    intent: Get a mixed video artifact
    question: How do I fetch one mixed video artifact?
  - id: video_mixed_partial_update
    intent: Update a mixed video artifact's metadata
    question: Can I attach metadata to a mixed video artifact?
  - id: video_mixed_destroy
    intent: Delete a mixed video artifact
    question: Can I delete a mixed video artifact?
  phrasing_ops: 4
  slug: recall-ai-video-mixed-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The video_separate API from Recall.ai — 2 operation(s) for video_separate.
  name: Recall.ai Video Separate API
  phrasing_intents:
  - id: video_separate_list
    intent: List video separation artifacts
    question: Which video separations have I run on a recording?
  - id: video_separate_retrieve
    intent: Get a video separation artifact
    question: How do I check the status of one video separation?
  - id: video_separate_partial_update
    intent: Update a video separation artifact
    question: Can I add metadata to a video separation artifact?
  - id: video_separate_destroy
    intent: Delete a video separation artifact
    question: Can I delete a video separation I no longer need?
  phrasing_ops: 4
  slug: recall-ai-video-separate-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The zoom-meetings-to-credentials API from Recall.ai — 1 operation(s) for zoom-meetings-to-credentials.
  name: Recall.ai Zoom Meetings To Credentials API
  phrasing_intents:
  - id: zoom_meetings_to_credentials_list
    intent: List Zoom meeting-to-credential mappings
    question: Which OAuth credential does Recall use to fetch join tokens for a Zoom meeting?
  phrasing_ops: 1
  slug: recall-ai-zoom-meetings-to-credentials-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The zoom-oauth-apps API from Recall.ai — 3 operation(s) for zoom-oauth-apps.
  name: Recall.ai Zoom OAUTH Apps API
  phrasing_intents:
  - id: zoom_oauth_app_logs_list
    intent: List logs for Zoom OAuth apps
    question: What errors or warnings has a Zoom OAuth app logged?
  - id: zoom_oauth_apps_list
    intent: List Zoom OAuth apps
    question: Which Zoom OAuth apps exist in my workspace?
  - id: zoom_oauth_apps_create
    intent: Create a Zoom OAuth app
    question: How do I register a new Zoom OAuth app?
  - id: zoom_oauth_apps_retrieve
    intent: Get a Zoom OAuth app
    question: How do I look up one Zoom OAuth app by ID?
  - id: zoom_oauth_apps_partial_update
    intent: Update a Zoom OAuth app's secret
    question: How do I rotate the webhook secret of an existing Zoom OAuth app?
  - id: zoom_oauth_apps_destroy
    intent: Delete a Zoom OAuth app
    question: How do I remove a Zoom OAuth app?
  phrasing_ops: 6
  slug: recall-ai-zoom-oauth-apps-api
- baseURL: https://us-east-1.recall.ai/api/v1
  baseurl_source: declared
  description: The zoom-oauth-credentials API from Recall.ai — 6 operation(s) for zoom-oauth-credentials.
  name: Recall.ai Zoom OAUTH Credentials API
  phrasing_intents:
  - id: zoom_oauth_credential_logs_list
    intent: List logs for a Zoom OAuth credential
    question: Why did Zoom OAuth login fail for a user?
  - id: zoom_oauth_credentials_list
    intent: List Zoom OAuth credentials
    question: Which Zoom accounts have OAuth credentials set up?
  - id: zoom_oauth_credentials_create
    intent: Connect a Zoom account with OAuth
    question: How do I connect a Zoom account to Recall so it can sync meetings?
  - id: zoom_oauth_credentials_retrieve
    intent: Get a Zoom OAuth credential
    question: What are the details of a specific Zoom OAuth credential?
  - id: zoom_oauth_credentials_destroy
    intent: Disconnect a Zoom account
    question: How do I disconnect a Zoom account from Recall?
  - id: zoom_oauth_credentials_access_token_retrieve
    intent: Get the access token for a Zoom credential
    question: Where do I get the access token for a Zoom OAuth credential?
  - id: zoom_oauth_credentials_sync_meetings_create
    intent: Manually resync meetings from a Zoom account
    question: My Zoom meetings aren't syncing — can I trigger a resync?
  - id: zoom_oauth_credentials_validate_create
    intent: Revalidate a Zoom OAuth credential
    question: My Zoom credentials keep getting disabled — can I revalidate them?
  phrasing_ops: 8
  slug: recall-ai-zoom-oauth-credentials-api
artifact_total: 89
asyncapis:
- description: ''
  name: Recall Ai Webhooks
  slug: recall-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recall-ai/capabilities/recall-ai-capability-edges.yml
  title: Recall.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/recall-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recall-ai/agentic-access/recall-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recall-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/rules/recall-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/recall-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/json-ld/recall-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recall-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/recall-ai/vocabulary/recall-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recall-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/asyncapi/recall-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recall-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/data-model/recall-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recall-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/conventions/recall-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recall-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/conventions/recall-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recall-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/errors/recall-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recall-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/conformance/recall-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recall-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recall-ai/llms/recall-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recall-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/recall-ai/mcp/recall-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recall-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recall-ai/well-known/recall-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recall-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/recall-ai/hosts/recall-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recall-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/recall-ai/vendors/recall-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recall-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/recall-ai/packages/recall-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/recall-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/recall-ai/packages/recall-ai-packages.yml
  title: ''
  type: Packages
  url: packages/recall-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recall.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recall.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.recall.ai/login
- group: auth
  href: https://artifacts.apis.io/recall-ai/authentication/recall-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recall-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recall-ai/security/recall-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recall-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recall.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recall.ai/docs/getting-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/recallai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recall-ai
- group: company
  title: ''
  type: Blog
  url: https://www.recall.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.recall.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://statusgator.com/services/recallai
- group: other
  title: ''
  type: X
  url: https://twitter.com/recall_ai
- group: commercial
  href: https://artifacts.apis.io/recall-ai/plans/recall-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recall-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/recall-ai/rate-limits/recall-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recall-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recall-ai/finops/recall-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/recall-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/recall-ai/json-ld/recall-ai-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/recall-ai-context.jsonld
- group: company
  href: https://artifacts.apis.io/recall-ai/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: commercial
  href: https://artifacts.apis.io/recall-ai/terms/recall-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recall-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recall-ai/privacy/recall-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recall-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recall-ai/eligibility/recall-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recall-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/recall-ai/ai-preferences/recall-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/recall-ai-ai-preferences.yml
created: '2026-06-12'
description: Recall.ai provides meeting bot infrastructure through a REST API that enables developers to programmatically join Zoom, Microsoft Teams, Google Meet, Webex, Slack Huddles, and other video conferencing platforms. The API delivers real-time and asynchronous access to meeting recordings, AI-powered transcription, participant metadata, and structured meeting data. Developers can deploy bots that stream audio and video, trigger calendar-driven automations, and extract actionable insights from meetings at scale. Recall.ai supports multi-region deployments across US West, US East, EU, and Asia-Pacific, with per-second usage billing and no monthly platform fee.
finops:
- has_sources: true
  method: derived
  name: Recall.ai Finops
  primary_unit: hour of recording
  service_category: ''
  slug: recall-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recall-ai.png
json_schemas:
- name: AudioMixedArtifact
  property_count: 7
  slug: recall-ai-audio-mixed-artifact
- name: AudioSeparateArtifact
  property_count: 7
  slug: recall-ai-audio-separate-artifact
- name: BotGet
  property_count: 20
  slug: recall-ai-bot-get
- name: BotRecordingConfigRequest
  property_count: 19
  slug: recall-ai-bot-recording-config-request
- name: BotRequest
  property_count: 15
  slug: recall-ai-bot-request
- name: Bot
  property_count: 20
  slug: recall-ai-bot
- name: CalendarMeeting
  property_count: 26
  slug: recall-ai-calendar-meeting
- name: DesktopSdkUploadRequest
  property_count: 3
  slug: recall-ai-desktop-sdk-upload-request
- name: DesktopSdkUpload
  property_count: 6
  slug: recall-ai-desktop-sdk-upload
- name: GoogleLoginGroupRequest
  property_count: 2
  slug: recall-ai-google-login-group-request
- name: GoogleLoginGroup
  property_count: 6
  slug: recall-ai-google-login-group
- name: GoogleLoginRequest
  property_count: 6
  slug: recall-ai-google-login-request
- name: GoogleLogin
  property_count: 9
  slug: recall-ai-google-login
- name: MeetingDirectConnectRequest
  property_count: 4
  slug: recall-ai-meeting-direct-connect-request
- name: MeetingDirectConnect
  property_count: 8
  slug: recall-ai-meeting-direct-connect
- name: MeetingMetadataArtifact
  property_count: 6
  slug: recall-ai-meeting-metadata-artifact
- name: PaginatedAudioMixedArtifactList
  property_count: 3
  slug: recall-ai-paginated-audio-mixed-artifact-list
- name: PaginatedAudioSeparateArtifactList
  property_count: 3
  slug: recall-ai-paginated-audio-separate-artifact-list
- name: PaginatedDesktopSdkUploadList
  property_count: 3
  slug: recall-ai-paginated-desktop-sdk-upload-list
- name: PaginatedGoogleLoginGroupList
  property_count: 3
  slug: recall-ai-paginated-google-login-group-list
- name: PaginatedGoogleLoginList
  property_count: 3
  slug: recall-ai-paginated-google-login-list
- name: PaginatedMeetingMetadataArtifactList
  property_count: 3
  slug: recall-ai-paginated-meeting-metadata-artifact-list
- name: PaginatedParticipantEventsArtifactList
  property_count: 3
  slug: recall-ai-paginated-participant-events-artifact-list
- name: PaginatedRealtimeEndpointList
  property_count: 3
  slug: recall-ai-paginated-realtime-endpoint-list
- name: PaginatedRecordingList
  property_count: 3
  slug: recall-ai-paginated-recording-list
- name: PaginatedTranscriptArtifactList
  property_count: 3
  slug: recall-ai-paginated-transcript-artifact-list
- name: PaginatedVideoMixedArtifactList
  property_count: 3
  slug: recall-ai-paginated-video-mixed-artifact-list
- name: PaginatedVideoSeparateArtifactList
  property_count: 3
  slug: recall-ai-paginated-video-separate-artifact-list
- name: PaginatedZoomMeetingToCredentialList
  property_count: 3
  slug: recall-ai-paginated-zoom-meeting-to-credential-list
- name: PaginatedZoomOAuthAppList
  property_count: 3
  slug: recall-ai-paginated-zoom-oauth-app-list
- name: PaginatedZoomOAuthAppLogList
  property_count: 3
  slug: recall-ai-paginated-zoom-oauth-app-log-list
- name: PaginatedZoomOAuthCredentialList
  property_count: 3
  slug: recall-ai-paginated-zoom-oauth-credential-list
- name: PaginatedZoomOAuthCredentialLogList
  property_count: 3
  slug: recall-ai-paginated-zoom-oauth-credential-log-list
- name: ParticipantEventsArtifact
  property_count: 6
  slug: recall-ai-participant-events-artifact
- name: PatchedAudioMixedArtifactRequest
  property_count: 1
  slug: recall-ai-patched-audio-mixed-artifact-request
- name: PatchedAudioSeparateArtifactRequest
  property_count: 1
  slug: recall-ai-patched-audio-separate-artifact-request
- name: PatchedBotRequest
  property_count: 15
  slug: recall-ai-patched-bot-request
- name: PatchedGoogleLoginGroupRequest
  property_count: 2
  slug: recall-ai-patched-google-login-group-request
- name: PatchedGoogleLoginRequest
  property_count: 6
  slug: recall-ai-patched-google-login-request
- name: PatchedMeetingMetadataArtifactRequest
  property_count: 1
  slug: recall-ai-patched-meeting-metadata-artifact-request
- name: PatchedParticipantEventsArtifactRequest
  property_count: 1
  slug: recall-ai-patched-participant-events-artifact-request
- name: PatchedRealtimeEndpointRequest
  property_count: 1
  slug: recall-ai-patched-realtime-endpoint-request
- name: PatchedRecordingRequest
  property_count: 1
  slug: recall-ai-patched-recording-request
- name: PatchedTranscriptArtifactRequest
  property_count: 1
  slug: recall-ai-patched-transcript-artifact-request
- name: PatchedVideoMixedArtifactRequest
  property_count: 1
  slug: recall-ai-patched-video-mixed-artifact-request
- name: PatchedVideoSeparateArtifactRequest
  property_count: 1
  slug: recall-ai-patched-video-separate-artifact-request
- name: PatchedZoomOAuthAppPartialUpdateRequest
  property_count: 2
  slug: recall-ai-patched-zoom-oauth-app-partial-update-request
- name: RealtimeEndpoint
  property_count: 8
  slug: recall-ai-realtime-endpoint
- name: RecordingCreateTranscriptArtifactRequest
  property_count: 3
  slug: recall-ai-recording-create-transcript-artifact-request
- name: Recording
  property_count: 11
  slug: recall-ai-recording
- name: TranscriptArtifact
  property_count: 8
  slug: recall-ai-transcript-artifact
- name: UsageResponse
  property_count: 1
  slug: recall-ai-usage-response
- name: VideoMixedArtifact
  property_count: 7
  slug: recall-ai-video-mixed-artifact
- name: VideoSeparateArtifact
  property_count: 7
  slug: recall-ai-video-separate-artifact
- name: ZoomAccessToken
  property_count: 2
  slug: recall-ai-zoom-access-token
- name: ZoomOAuthAppRequest
  property_count: 4
  slug: recall-ai-zoom-oauth-app-request
- name: ZoomOAuthApp
  property_count: 7
  slug: recall-ai-zoom-oauth-app
- name: ZoomOAuthCredentialRequest
  property_count: 3
  slug: recall-ai-zoom-oauth-credential-request
- name: ZoomOAuthCredential
  property_count: 8
  slug: recall-ai-zoom-oauth-credential
jsonld:
- class_count: 7
  name: Recall Ai Context
  property_count: 16
  slug: recall-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.recall.ai over HTTP.
  name: Recall.ai MCP Server
  slug: recall-ai
modified: '2026-06-12'
name: Recall.ai
nav: Providers
network: true
overview: 'Recall.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Audio Mixed API, Audio Separate API, Billing API, and 17 more. Tagged areas include Meeting Bots, Recording, Transcription, Video Conferencing, and Zoom.


  The Recall.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recall.ai''s developer surface includes authentication, documentation, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Recall.ai Plans Pricing
  plan_count: 4
  slug: recall-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 7
  name: Recall.ai Rate Limits
  slug: recall-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Recall.ai API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: recall-ai-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 33.3
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recall-ai/recall-ai-2026-06-20T192655.png
security:
- kind: authentication
  name: Recall.ai Authentication
  slug: recall-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Recall.ai Domain Security
  slug: recall-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recall-ai
tags:
- Meeting Bots
- Recording
- Transcription
- Video Conferencing
- Zoom
- Google Meet
- Microsoft Teams
- Real-Time
- Artificial Intelligence
- Infrastructure
website: https://www.recall.ai/
---
