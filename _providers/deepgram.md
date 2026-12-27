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
    agent_card: conformant
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Deepgram Agentic Access
  operation_count: 53
  slug: deepgram-agentic-access
  summary_line: 53 operations · 26 acting
api_count: 5
apis:
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: 'The Deepgram Voice Agent API is an end-to-end solution that combines speech-to-text, LLM orchestration, and text-to-speech into a single real-time API. It simplifies the development of conversational '
  name: Deepgram Voice Agent API
  slug: voice-agent-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Retrieve billing balance information for projects.
  name: Deepgram Balances API
  phrasing_intents:
  - id: balances_list
    intent: List outstanding balances for a project
    question: Which balances are still outstanding for my project?
  - id: balances_get
    intent: Get one project balance
    question: What are the details of a specific balance?
  phrasing_ops: 2
  slug: deepgram-balances-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Create, list, and manage API keys for projects.
  name: Deepgram Keys API
  phrasing_intents:
  - id: keys_list
    intent: List a project's API keys
    question: Which API keys exist for my project?
  - id: keys_create
    intent: Create an API key for a project
    question: How do I generate a new API key for a project?
  - id: keys_get
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: keys_delete
    intent: Delete an API key
    question: How do I revoke an API key from a project?
  phrasing_ops: 4
  slug: deepgram-keys-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Manage project team members.
  name: Deepgram Members API
  phrasing_intents:
  - id: members_list
    intent: List members of a project
    question: Who are the members of a Deepgram project?
  - id: members_delete
    intent: Remove a member from a project
    question: How do I remove someone from a Deepgram project?
  phrasing_ops: 2
  slug: deepgram-members-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve available model metadata.
  name: Deepgram Models API
  phrasing_intents:
  - id: models_list
    intent: List models available for agent thinking
    question: Which think models can my AI agent use for processing?
  - id: models_list_2
    intent: List models a project has access to
    question: Which models does my project have access to, including private ones?
  - id: models_get
    intent: Get metadata for a project model
    question: What metadata is available for a specific model in my project?
  - id: models_list_3
    intent: List public models
    question: What public models are available to all users?
  - id: models_get_2
    intent: Get metadata for a public model
    question: What metadata is available for a specific public model?
  phrasing_ops: 5
  slug: deepgram-models-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Manage Deepgram projects and project settings.
  name: Deepgram Projects API
  phrasing_intents:
  - id: projects_list
    intent: List my projects
    question: Which projects am I a member of?
  - id: projects_get
    intent: Get a project
    question: What is the name and status of one project?
  - id: projects_update
    intent: Rename or update a project
    question: Can I rename a project?
  - id: projects_delete
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: projects_leave
    intent: Leave a project
    question: How do I leave a project I was added to?
  phrasing_ops: 5
  slug: deepgram-projects-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Manage member scopes and permissions within projects.
  name: Deepgram Scopes API
  phrasing_intents:
  - id: scopes_list
    intent: List a member's project scopes
    question: Which scopes are assigned to a member in my project?
  - id: scopes_update
    intent: Update a member's project scopes
    question: How do I change what a member can do in a project?
  phrasing_ops: 2
  slug: deepgram-scopes-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Retrieve usage data and request logs for projects.
  name: Deepgram Usage API
  phrasing_intents:
  - id: usage_get
    intent: Get usage for a project
    question: How many requests did my project make last month?
  phrasing_ops: 1
  slug: deepgram-usage-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The audio API from Deepgram — 2 operation(s) for audio.
  name: Deepgram Audio API
  phrasing_intents:
  - id: audio_generate
    intent: Convert text to speech (v1)
    question: How do I turn a script into a natural-sounding audio file with the v1 TTS endpoint?
  - id: audio_generate_2
    intent: Batch-synthesize text to speech (v2)
    question: Can I pre-render a long narration as one audio file with the v2 batch TTS?
  phrasing_ops: 2
  slug: deepgram-audio-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The breakdown API from Deepgram — 2 operation(s) for breakdown.
  name: Deepgram Breakdown API
  phrasing_intents:
  - id: breakdown_get
    intent: Get a project's usage breakdown
    question: How much did one of my projects use of each feature last month?
  - id: breakdown_list
    intent: Get a project's billing breakdown
    question: What did a project cost me, broken down by deployment or tag?
  phrasing_ops: 2
  slug: deepgram-breakdown-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The configurations API from Deepgram — 2 operation(s) for configurations.
  name: Deepgram Configurations API
  phrasing_intents:
  - id: configurations_create
    intent: Create a reusable agent configuration
    question: How do I save a reusable agent configuration for my project?
  - id: configurations_list
    intent: List agent configurations in a project
    question: Which reusable agent configurations exist in my project?
  - id: configurations_get
    intent: Get an agent configuration
    question: What does a specific agent configuration contain?
  - id: configurations_update
    intent: Update an agent configuration's metadata
    question: Can I change the metadata on an agent configuration?
  - id: configurations_delete
    intent: Delete an agent configuration
    question: What happens to active sessions when I delete an agent configuration?
  phrasing_ops: 5
  slug: deepgram-configurations-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The distributionCredentials API from Deepgram — 2 operation(s) for distributioncredentials.
  name: Deepgram Distribution Credentials API
  phrasing_intents:
  - id: distributionCredentials_list
    intent: List self-hosted distribution credentials
    question: Which self-hosted distribution credentials exist for my project?
  - id: distributionCredentials_create
    intent: Create self-hosted distribution credentials
    question: How do I generate a download key for a self-hosted deployment?
  - id: distributionCredentials_get
    intent: Get self-hosted distribution credentials
    question: What are the details of one distribution credential?
  - id: distributionCredentials_delete
    intent: Delete self-hosted distribution credentials
    question: How do I revoke a self-hosted download key?
  phrasing_ops: 4
  slug: deepgram-distributioncredentials-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The fields API from Deepgram — 2 operation(s) for fields.
  name: Deepgram Fields API
  phrasing_intents:
  - id: fields_list
    intent: List usage fields for a project
    question: Which features, models and languages were used in my project last month?
  - id: fields_list_2
    intent: List billing fields for a project
    question: What accessors and deployment types make up my project's billing?
  phrasing_ops: 2
  slug: deepgram-fields-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The invites API from Deepgram — 2 operation(s) for invites.
  name: Deepgram Invites API
  phrasing_intents:
  - id: invites_list
    intent: List invites sent to a project
    question: Who has been invited to a Deepgram project?
  - id: invites_create
    intent: Invite someone to a project
    question: How do I invite a teammate to a project?
  - id: invites_delete
    intent: Revoke an invite to a project
    question: Can I withdraw an invitation sent to a teammate?
  phrasing_ops: 3
  slug: deepgram-invites-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The media API from Deepgram — 1 operation(s) for media.
  name: Deepgram Media API
  phrasing_intents:
  - id: media_transcribe
    intent: Transcribe audio or video over REST
    question: How do I transcribe a long audio file with speaker diarization?
  phrasing_ops: 1
  slug: deepgram-media-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The purchases API from Deepgram — 1 operation(s) for purchases.
  name: Deepgram Purchases API
  phrasing_intents:
  - id: purchases_list
    intent: List a project's purchase history
    question: What did a project originally purchase?
  phrasing_ops: 1
  slug: deepgram-purchases-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The requests API from Deepgram — 2 operation(s) for requests.
  name: Deepgram Requests API
  phrasing_intents:
  - id: requests_list
    intent: List requests made to a project
    question: Which requests did my project make to Deepgram?
  - id: requests_get
    intent: Get one request from a project
    question: What happened in a single request from my project?
  phrasing_ops: 2
  slug: deepgram-requests-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The text API from Deepgram — 1 operation(s) for text.
  name: Deepgram Text API
  phrasing_intents:
  - id: text_analyze
    intent: Analyze text for sentiment, topics and intents
    question: Can I get sentiment and topic detection on a transcript?
  phrasing_ops: 1
  slug: deepgram-text-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The tokens API from Deepgram — 1 operation(s) for tokens.
  name: Deepgram Tokens API
  phrasing_intents:
  - id: tokens_grant
    intent: Get a temporary JWT for voice APIs
    question: How do I get a short-lived token to call the core voice APIs?
  phrasing_ops: 1
  slug: deepgram-tokens-api
- baseURL: https://agent.deepgram.com
  baseurl_source: declared
  description: The variables API from Deepgram — 2 operation(s) for variables.
  name: Deepgram Variables API
  phrasing_intents:
  - id: variables_create
    intent: Create an agent template variable
    question: How do I add a new template variable to an agent project?
  - id: variables_list
    intent: List agent template variables
    question: Which template variables are defined in my agent project?
  - id: variables_get
    intent: Get an agent template variable
    question: What value is a particular agent variable set to?
  - id: variables_update
    intent: Update an agent template variable
    question: Can I change the value of an existing agent variable?
  - id: variables_delete
    intent: Delete an agent template variable
    question: How do I remove a template variable from an agent project?
  phrasing_ops: 5
  slug: deepgram-variables-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Manage project invitations.
  name: Deepgram Invitations API
  phrasing_intents:
  - id: listProjectInvitations
    intent: List pending project invitations
    question: Who is still waiting on an invitation to join my project?
  - id: sendProjectInvitation
    intent: Invite someone to a project
    question: How do I add a teammate to a project by email?
  - id: deleteProjectInvitation
    intent: Revoke a pending project invitation
    question: Can I withdraw an invitation before the person accepts it?
  phrasing_ops: 3
  slug: deepgram-invitations-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Transcribe pre-recorded audio files or audio from URLs.
  name: Deepgram Pre Recorded API
  phrasing_intents:
  - id: transcribePreRecordedAudio
    intent: Transcribe a pre-recorded audio file
    question: How do I get a transcript of a long audio file I already have?
  phrasing_ops: 1
  slug: deepgram-pre-recorded-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Analyze text content for summarization, sentiment, topics, and intents.
  name: Deepgram Text Intelligence API
  phrasing_intents:
  - id: analyzeText
    intent: Analyze text for sentiment, topics and intents
    question: Can I get a sentiment score for a transcript?
  phrasing_ops: 1
  slug: deepgram-text-intelligence-api
- baseURL: https://api.deepgram.com
  baseurl_source: declared
  description: Convert text into natural-sounding speech audio.
  name: Deepgram Text To Speech API
  phrasing_intents:
  - id: synthesizeSpeech
    intent: Convert text to natural-sounding speech
    question: How do I turn a script into spoken audio with Deepgram?
  phrasing_ops: 1
  slug: deepgram-text-to-speech-api
arazzos:
- description: Pull a project's details, usage summary, request log, and billing balances into a single audit snapshot.
  name: Deepgram Audit Project Usage and Billing
  slug: deepgram-audit-project-usage-workflow
- description: Check a project's billing balance and only transcribe audio when sufficient credit remains.
  name: Deepgram Balance-Gated Transcription
  slug: deepgram-balance-gated-transcription-workflow
- description: Transcribe a multi-speaker recording with diarization, then run targeted text intelligence over the transcript.
  name: Deepgram Diarized Transcript Intelligence
  slug: deepgram-diarized-transcript-intelligence-workflow
- description: Send a project invitation, confirm it appears in the pending invitation list, and list current members.
  name: Deepgram Invite and Confirm a Project Member
  slug: deepgram-invite-and-confirm-member-workflow
- description: Create a new project, mint a scoped API key for it, and verify the key appears in the project key list.
  name: Deepgram Provision a Project API Key
  slug: deepgram-provision-project-key-workflow
- description: Mint a replacement API key in a project, verify it, then delete the old key to complete a rotation.
  name: Deepgram Rotate a Project API Key
  slug: deepgram-rotate-project-key-workflow
- description: Browse available models, read the metadata for a chosen model, then transcribe audio with that model.
  name: Deepgram Select a Model and Transcribe
  slug: deepgram-select-model-and-transcribe-workflow
- description: Transcribe audio to text, run text intelligence on the transcript, then synthesize a spoken response.
  name: Deepgram Transcribe, Analyze, and Synthesize
  slug: deepgram-transcribe-analyze-synthesize-workflow
- description: Transcribe a pre-recorded audio URL and then reconcile the request against project usage and request logs.
  name: Deepgram Transcribe Audio and Track Usage
  slug: deepgram-transcribe-and-track-usage-workflow
- description: Locate a project member, read their current scopes, update them, and confirm the new scopes took effect.
  name: Deepgram Update a Member's Scopes
  slug: deepgram-update-member-scopes-workflow
artifact_total: 196
asyncapis:
- description: The Deepgram Speech-to-Text streaming API provides real-time transcription of audio using a WebSocket connection. Audio data is sent as binary WebSocket messages and transcription results are returned
  name: Deepgram Speech-to-Text Streaming Events
  slug: deepgram-speech-to-text-asyncapi
- description: The Deepgram Text-to-Speech streaming API provides real-time speech synthesis over a WebSocket connection. Text is sent as JSON messages and audio data is returned as binary WebSocket messages, enabli
  name: Deepgram Text-to-Speech Streaming Events
  slug: deepgram-text-to-speech-asyncapi
- description: 'The Deepgram Voice Agent API is an end-to-end solution that combines speech-to-text, LLM orchestration, and text-to-speech into a single real-time WebSocket API. It simplifies building conversational '
  name: Deepgram Voice Agent Events
  slug: deepgram-voice-agent-asyncapi
collections:
- collection_type: postman
  name: Deepgram Management API
  slug: postman-deepgram-management
- collection_type: postman
  name: Deepgram Speech-to-Text API
  slug: postman-deepgram-speech-to-text
- collection_type: postman
  name: Deepgram Text-to-Speech API
  slug: postman-deepgram-text-to-speech
- collection_type: open
  name: Deepgram Management Balances API
  slug: open-deepgram-balances-api
- collection_type: open
  name: Deepgram Management Balances Invitations API
  slug: open-deepgram-invitations-api
- collection_type: open
  name: Deepgram Management Balances Keys API
  slug: open-deepgram-keys-api
- collection_type: open
  name: Deepgram Management API
  slug: open-deepgram-management
- collection_type: open
  name: Deepgram Management Balances Members API
  slug: open-deepgram-members-api
- collection_type: open
  name: Deepgram Management Balances Models API
  slug: open-deepgram-models-api
- collection_type: open
  name: Deepgram Management Balances Pre-Recorded API
  slug: open-deepgram-pre-recorded-api
- collection_type: open
  name: Deepgram Management Balances Projects API
  slug: open-deepgram-projects-api
- collection_type: open
  name: Deepgram Management Balances Scopes API
  slug: open-deepgram-scopes-api
- collection_type: open
  name: Deepgram Speech-to-Text API
  slug: open-deepgram-speech-to-text
- collection_type: open
  name: Deepgram Management Balances Text Intelligence API
  slug: open-deepgram-text-intelligence-api
- collection_type: open
  name: Deepgram Management Balances Text-To-Speech API
  slug: open-deepgram-text-to-speech-api
- collection_type: open
  name: Deepgram Text-to-Speech API
  slug: open-deepgram-text-to-speech
- collection_type: open
  name: Deepgram Management Balances Usage API
  slug: open-deepgram-usage-api
common:
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-text-to-speech-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-text-to-speech-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-speech-to-text-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-speech-to-text-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-rules.yml
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-management-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-management-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/deepgram/rules/deepgram-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deepgram-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/deepgram/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepgram/data-model/deepgram-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepgram-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deepgram/changelog/deepgram-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deepgram-changelog.yml
- group: auth
  href: https://artifacts.apis.io/deepgram/security/deepgram-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/deepgram-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/deepgram/errors/deepgram-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepgram-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepgram/conformance/deepgram-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepgram-conformance.yml
- group: other
  href: https://artifacts.apis.io/deepgram/overlays/deepgram-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepgram-audio-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deepgram/llms/deepgram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepgram-llms.txt
- group: other
  href: https://artifacts.apis.io/deepgram/a2a/deepgram-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deepgram-a2a.yml
- group: agent
  href: https://artifacts.apis.io/deepgram/mcp/deepgram-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deepgram-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deepgram/well-known/deepgram-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepgram-security.txt
- group: auth
  href: https://artifacts.apis.io/deepgram/well-known/deepgram-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepgram-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/deepgram/well-known/deepgram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepgram-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepgram/hosts/deepgram-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepgram-hosts.yml
- group: build
  href: https://artifacts.apis.io/deepgram/integrations/deepgram-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deepgram-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deepgram/vendors/deepgram-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepgram-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepgram/packages/deepgram-packages.yml
  title: ''
  type: Packages
  url: packages/deepgram-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.deepgram.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deepgram.com
- group: start
  title: ''
  type: SignUp
  url: https://console.deepgram.com/signup
- group: company
  title: ''
  type: Newsroom
  url: https://deepgram.com/company/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepgram
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.deepgram.com/developer-tools/cli/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.deepgram.com/home
- group: company
  title: ''
  type: Blog
  url: https://deepgram.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.deepgram.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/deepgram/security/deepgram-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deepgram-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/deepgram/rate-limits/deepgram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepgram-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepgram/finops/deepgram-finops.yml
  title: ''
  type: FinOps
  url: finops/deepgram-finops.yml
- group: commercial
  href: https://artifacts.apis.io/deepgram/plans/deepgram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepgram-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deepgram/capabilities/deepgram-capability-edges.yml
  title: Deepgram Business Capability Map
  type: CapabilityMap
  url: capabilities/deepgram-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deepgram/agentic-access/deepgram-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepgram-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepgram/security/deepgram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepgram-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepgram/authentication/deepgram-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepgram-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/deepgram/overview
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-audit-project-usage-workflow.yml
  title: Deepgram Audit Project Usage and Billing
  type: Arazzo
  url: arazzo/deepgram-audit-project-usage-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-balance-gated-transcription-workflow.yml
  title: Deepgram Balance-Gated Transcription
  type: Arazzo
  url: arazzo/deepgram-balance-gated-transcription-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-diarized-transcript-intelligence-workflow.yml
  title: Deepgram Diarized Transcript Intelligence
  type: Arazzo
  url: arazzo/deepgram-diarized-transcript-intelligence-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-invite-and-confirm-member-workflow.yml
  title: Deepgram Invite and Confirm a Project Member
  type: Arazzo
  url: arazzo/deepgram-invite-and-confirm-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-provision-project-key-workflow.yml
  title: Deepgram Provision a Project API Key
  type: Arazzo
  url: arazzo/deepgram-provision-project-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-rotate-project-key-workflow.yml
  title: Deepgram Rotate a Project API Key
  type: Arazzo
  url: arazzo/deepgram-rotate-project-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-select-model-and-transcribe-workflow.yml
  title: Deepgram Select a Model and Transcribe
  type: Arazzo
  url: arazzo/deepgram-select-model-and-transcribe-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-transcribe-analyze-synthesize-workflow.yml
  title: Deepgram Transcribe, Analyze, and Synthesize
  type: Arazzo
  url: arazzo/deepgram-transcribe-analyze-synthesize-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-transcribe-and-track-usage-workflow.yml
  title: Deepgram Transcribe Audio and Track Usage
  type: Arazzo
  url: arazzo/deepgram-transcribe-and-track-usage-workflow.yml
- group: design
  href: https://artifacts.apis.io/deepgram/arazzo/deepgram-update-member-scopes-workflow.yml
  title: Deepgram Update a Member's Scopes
  type: Arazzo
  url: arazzo/deepgram-update-member-scopes-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepgram
- group: docs
  title: Developer Portal
  type: Documentation
  url: https://developers.deepgram.com/home
- group: docs
  title: API Reference
  type: Documentation
  url: https://developers.deepgram.com/reference/deepgram-api-overview
- group: commercial
  title: Pricing
  type: Pricing
  url: https://deepgram.com/pricing
- group: auth
  title: Authentication
  type: Authentication
  url: https://developers.deepgram.com/docs/authenticating
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://developers.deepgram.com/changelog
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/deepgram/deepgram-python-sdk
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/deepgram/deepgram-js-sdk
- group: company
  title: Deepgram
  type: Website
  url: https://deepgram.com/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://deepgram.com/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://deepgram.com/tos
- group: design
  href: https://artifacts.apis.io/deepgram/json-ld/deepgram-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepgram-context.jsonld
- group: docs
  href: https://artifacts.apis.io/deepgram/json-schema/deepgram-transcript-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deepgram-transcript-schema.json
- group: design
  href: https://artifacts.apis.io/deepgram/vocabulary/deepgram-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepgram-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://deepgram.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://deepgram.com/llms.txt
- group: other
  href: https://artifacts.apis.io/deepgram/privacy/deepgram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepgram-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepgram/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepgram/deepgram-go-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepgram/deepgram-dotnet-sdk
coverage:
  checked: '2026-12-08'
  detail: Deepgram's API specifications are already present in the repository; no additional contracts discovered.
  evidence:
  - status: 200
    url: https://developers.deepgram.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-20'
description: Deepgram is an enterprise voice AI platform that provides speech-to-text, text-to-speech, and voice agent APIs powered by advanced AI models. The platform offers real-time and batch transcription through its Nova model family, natural-sounding speech synthesis through its Aura model family, and an end-to-end Voice Agent API that combines STT, LLM orchestration, and TTS into a single real-time interface.
features:
- 'Nova-3 STT: $0.0048/min mono, $0.0058/min multilingual'
- 'Flux STT: $0.0065/min English, $0.0078/min multilingual'
- Aura-1 TTS at $0.015/1k characters
- Aura-2 TTS at $0.030/1k characters with studio quality
- Streaming and pre-recorded transcription
- Speaker diarization, smart formatting
- Default 50 streaming concurrent (PAYG), 100 pre-recorded
- Voice cloning on Aura models
- Voice agents combining STT + LLM + TTS
- 30+ language support on multilingual models
- WebSocket streaming for real-time STT
- REST API for pre-recorded files
- 'Audio Intelligence: summarization, topics, sentiment, entities'
- Custom model training (Enterprise)
- Self-hosted on-prem option (Enterprise)
- OAuth 2.0 + API keys
finops:
- has_sources: true
  method: derived
  name: Deepgram Finops
  primary_unit: minute
  service_category: ''
  slug: deepgram-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepgram.png
json_schemas:
- name: AgentConfigurationV1
  property_count: 5
  slug: deepgram-agent-configuration-v1
- name: AgentThinkModelsV1Response
  property_count: 1
  slug: deepgram-agent-think-models-v1-response
- name: AgentVariableV1
  property_count: 5
  slug: deepgram-agent-variable-v1
- name: Alternative
  property_count: 4
  slug: deepgram-alternative
- name: AudioUrlRequest
  property_count: 1
  slug: deepgram-audiourlrequest
- name: Balance
  property_count: 4
  slug: deepgram-balance
- name: BalanceList
  property_count: 1
  slug: deepgram-balancelist
- name: BillingBreakdownV1Response
  property_count: 4
  slug: deepgram-billing-breakdown-v1-response
- name: Channel
  property_count: 3
  slug: deepgram-channel
- name: CreateAgentConfigurationV1Request
  property_count: 3
  slug: deepgram-create-agent-configuration-v1-request
- name: CreateAgentConfigurationV1Response
  property_count: 3
  slug: deepgram-create-agent-configuration-v1-response
- name: CreateAgentVariableV1Request
  property_count: 3
  slug: deepgram-create-agent-variable-v1-request
- name: CreateKeyV1Request
  property_count: 0
  slug: deepgram-create-key-v1-request
- name: CreateKeyV1Response
  property_count: 6
  slug: deepgram-create-key-v1-response
- name: CreateProjectDistributionCredentialsV1Request
  property_count: 1
  slug: deepgram-create-project-distribution-credentials-v1-request
- name: CreateProjectDistributionCredentialsV1Response
  property_count: 2
  slug: deepgram-create-project-distribution-credentials-v1-response
- name: CreateProjectInviteV1Request
  property_count: 2
  slug: deepgram-create-project-invite-v1-request
- name: CreateProjectInviteV1Response
  property_count: 1
  slug: deepgram-create-project-invite-v1-response
- name: DeleteAgentConfigurationV1Response
  property_count: 0
  slug: deepgram-delete-agent-configuration-v1-response
- name: DeleteAgentVariableV1Response
  property_count: 0
  slug: deepgram-delete-agent-variable-v1-response
- name: DeleteProjectInviteV1Response
  property_count: 1
  slug: deepgram-delete-project-invite-v1-response
- name: DeleteProjectKeyV1Response
  property_count: 1
  slug: deepgram-delete-project-key-v1-response
- name: DeleteProjectMemberV1Response
  property_count: 1
  slug: deepgram-delete-project-member-v1-response
- name: DeleteProjectV1Response
  property_count: 1
  slug: deepgram-delete-project-v1-response
- name: Error
  property_count: 3
  slug: deepgram-error
- name: GetModelV1Response
  property_count: 0
  slug: deepgram-get-model-v1-response
- name: GetProjectBalanceV1Response
  property_count: 4
  slug: deepgram-get-project-balance-v1-response
- name: GetProjectDistributionCredentialsV1Response
  property_count: 2
  slug: deepgram-get-project-distribution-credentials-v1-response
- name: GetProjectKeyV1Response
  property_count: 1
  slug: deepgram-get-project-key-v1-response
- name: GetProjectRequestV1Response
  property_count: 1
  slug: deepgram-get-project-request-v1-response
- name: GetProjectV1Response
  property_count: 3
  slug: deepgram-get-project-v1-response
- name: GrantV1Request
  property_count: 1
  slug: deepgram-grant-v1-request
- name: GrantV1Response
  property_count: 2
  slug: deepgram-grant-v1-response
- name: Intent
  property_count: 2
  slug: deepgram-intent
- name: IntentResults
  property_count: 1
  slug: deepgram-intentresults
- name: IntentSegment
  property_count: 4
  slug: deepgram-intentsegment
- name: Invitation
  property_count: 2
  slug: deepgram-invitation
- name: InvitationCreate
  property_count: 2
  slug: deepgram-invitationcreate
- name: InvitationList
  property_count: 1
  slug: deepgram-invitationlist
- name: Key
  property_count: 6
  slug: deepgram-key
- name: KeyCreate
  property_count: 4
  slug: deepgram-keycreate
- name: KeyList
  property_count: 1
  slug: deepgram-keylist
- name: KeyWithSecret
  property_count: 5
  slug: deepgram-keywithsecret
- name: LeaveProjectV1Response
  property_count: 1
  slug: deepgram-leave-project-v1-response
- name: ListAgentConfigurationsV1Response
  property_count: 1
  slug: deepgram-list-agent-configurations-v1-response
- name: ListAgentVariablesV1Response
  property_count: 1
  slug: deepgram-list-agent-variables-v1-response
- name: ListBillingFieldsV1Response
  property_count: 4
  slug: deepgram-list-billing-fields-v1-response
- name: ListModelsV1Response
  property_count: 2
  slug: deepgram-list-models-v1-response
- name: ListProjectBalancesV1Response
  property_count: 1
  slug: deepgram-list-project-balances-v1-response
- name: ListProjectDistributionCredentialsV1Response
  property_count: 1
  slug: deepgram-list-project-distribution-credentials-v1-response
- name: ListProjectInvitesV1Response
  property_count: 1
  slug: deepgram-list-project-invites-v1-response
- name: ListProjectKeysV1Response
  property_count: 1
  slug: deepgram-list-project-keys-v1-response
- name: ListProjectMemberScopesV1Response
  property_count: 1
  slug: deepgram-list-project-member-scopes-v1-response
- name: ListProjectMembersV1Response
  property_count: 1
  slug: deepgram-list-project-members-v1-response
- name: ListProjectPurchasesV1Response
  property_count: 1
  slug: deepgram-list-project-purchases-v1-response
- name: ListProjectRequestsV1Response
  property_count: 3
  slug: deepgram-list-project-requests-v1-response
- name: ListProjectsV1Response
  property_count: 1
  slug: deepgram-list-projects-v1-response
- name: listen_v1_media_transcribe_Response_200
  property_count: 0
  slug: deepgram-listen-v1-media-transcribe-response-200
- name: ListenV1RequestUrl
  property_count: 1
  slug: deepgram-listen-v1-request-url
- name: Member
  property_count: 5
  slug: deepgram-member
- name: MemberList
  property_count: 1
  slug: deepgram-memberlist
- name: Metadata
  property_count: 8
  slug: deepgram-metadata
- name: Model
  property_count: 7
  slug: deepgram-model
- name: ModelInfo
  property_count: 3
  slug: deepgram-modelinfo
- name: ModelList
  property_count: 2
  slug: deepgram-modellist
- name: Paragraph
  property_count: 5
  slug: deepgram-paragraph
- name: ParagraphGroup
  property_count: 2
  slug: deepgram-paragraphgroup
- name: Project
  property_count: 3
  slug: deepgram-project
- name: ProjectList
  property_count: 1
  slug: deepgram-projectlist
- name: ProjectUpdate
  property_count: 2
  slug: deepgram-projectupdate
- name: ReadV1Request
  property_count: 0
  slug: deepgram-read-v1-request
- name: ReadV1Response
  property_count: 2
  slug: deepgram-read-v1-response
- name: RequestList
  property_count: 3
  slug: deepgram-requestlist
- name: Results
  property_count: 6
  slug: deepgram-results
- name: ScopeList
  property_count: 1
  slug: deepgram-scopelist
- name: ScopeUpdate
  property_count: 1
  slug: deepgram-scopeupdate
- name: Sentence
  property_count: 3
  slug: deepgram-sentence
- name: SentimentAverage
  property_count: 2
  slug: deepgram-sentimentaverage
- name: SentimentResults
  property_count: 2
  slug: deepgram-sentimentresults
- name: SentimentSegment
  property_count: 5
  slug: deepgram-sentimentsegment
- name: speak_v1_audio_generate_Response_200
  property_count: 0
  slug: deepgram-speak-v1-audio-generate-response-200
- name: SpeakV1Request
  property_count: 1
  slug: deepgram-speak-v1-request
- name: SpeakV2AcceptedResponse
  property_count: 1
  slug: deepgram-speak-v2-accepted-response
- name: SpeakV2Request
  property_count: 1
  slug: deepgram-speak-v2-request
- name: SpeakRequest
  property_count: 1
  slug: deepgram-speakrequest
- name: Summary
  property_count: 1
  slug: deepgram-summary
- name: TextAnalysisRequest
  property_count: 2
  slug: deepgram-textanalysisrequest
- name: TextAnalysisResponse
  property_count: 2
  slug: deepgram-textanalysisresponse
- name: Topic
  property_count: 2
  slug: deepgram-topic
- name: TopicResults
  property_count: 1
  slug: deepgram-topicresults
- name: TopicSegment
  property_count: 4
  slug: deepgram-topicsegment
- name: Deepgram Transcript
  property_count: 2
  slug: deepgram-transcript
- name: TranscriptionResponse
  property_count: 2
  slug: deepgram-transcriptionresponse
- name: UpdateAgentMetadataV1Request
  property_count: 1
  slug: deepgram-update-agent-metadata-v1-request
- name: UpdateAgentVariableV1Request
  property_count: 1
  slug: deepgram-update-agent-variable-v1-request
- name: UpdateProjectMemberScopesV1Request
  property_count: 1
  slug: deepgram-update-project-member-scopes-v1-request
- name: UpdateProjectMemberScopesV1Response
  property_count: 1
  slug: deepgram-update-project-member-scopes-v1-response
- name: UpdateProjectV1Request
  property_count: 1
  slug: deepgram-update-project-v1-request
- name: UpdateProjectV1Response
  property_count: 1
  slug: deepgram-update-project-v1-response
- name: UsageBreakdownV1Response
  property_count: 4
  slug: deepgram-usage-breakdown-v1-response
- name: UsageFieldsV1Response
  property_count: 4
  slug: deepgram-usage-fields-v1-response
- name: UsageV1Response
  property_count: 3
  slug: deepgram-usage-v1-response
- name: UsageSummary
  property_count: 4
  slug: deepgram-usagesummary
- name: Utterance
  property_count: 8
  slug: deepgram-utterance
- name: Word
  property_count: 8
  slug: deepgram-word
json_structures:
- name: Deepgram Structure
  property_count: 0
  slug: deepgram-structure
jsonld:
- class_count: 0
  name: Deepgram Context
  property_count: 11
  slug: deepgram-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.deepgram.com over HTTP.
  name: Deepgram MCP Server
  slug: deepgram
modified: '2026-05-19'
name: Deepgram
nav: Providers
network: true
overview: 'Deepgram publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Voice Agent API, Balances API, Keys API, and 21 more. Tagged areas include Artificial Intelligence, Speech-to-Text, Text-to-Speech, Transcription, and Voice AI.


  The Deepgram catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 6 Spectral governance rulesets.


  Deepgram''s developer surface includes changelog, support, signup flow, getting-started guide, engineering blog, API reference, authentication, and 64 more developer resources.'
plans:
- name: Deepgram Plans Pricing
  plan_count: 15
  slug: deepgram-plans-pricing
- name: Deepgram Price Estimates
  plan_count: 0
  slug: deepgram-price-estimates
random_paper: 37
rate_limits:
- limit_count: 4
  name: Deepgram Rate Limits
  slug: deepgram-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Deepgram — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: deepgram-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Deepgram — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: deepgram-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Deepgram — management api rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 4
  slug: deepgram-management-api-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Deepgram API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 14
  slug: deepgram-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Deepgram — speech to text api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: deepgram-speech-to-text-api-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Deepgram — text to speech api rules
  rule_count: 4
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 2
  slug: deepgram-text-to-speech-api-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.91
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 75.6
    developer_ergonomics: 65.7
    discoverability: 91.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deepgram/deepgram-2026-06-20T175821.png
security:
- kind: authentication
  name: Deepgram Authentication
  slug: deepgram-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Deepgram Domain Security
  slug: deepgram-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deepgram Vulnerability Disclosure
  slug: deepgram-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: deepgram-audio-generate-speech
  slug: deepgram-audio-generate-speech
  url: https://artifacts.apis.io/deepgram/skills/deepgram-audio-generate-speech.md
- name: deepgram-audio-generate
  slug: deepgram-audio-generate
  url: https://artifacts.apis.io/deepgram/skills/deepgram-audio-generate.md
- name: deepgram-configurations-manage
  slug: deepgram-configurations-manage
  url: https://artifacts.apis.io/deepgram/skills/deepgram-configurations-manage.md
- name: deepgram-manage-keys
  slug: deepgram-manage-keys
  url: https://artifacts.apis.io/deepgram/skills/deepgram-manage-keys.md
slug: deepgram
tags:
- Artificial Intelligence
- Speech-to-Text
- Text-to-Speech
- Transcription
- Voice AI
- Voice
- Real-Time
website: https://deepgram.com/
---
