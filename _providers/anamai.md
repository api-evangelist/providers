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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 71.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 1
  name: Anam.ai Agentic Access
  operation_count: 74
  slug: anamai-agentic-access
  summary_line: 74 operations · 42 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Avatars API from Anam.ai — 2 operation(s) for avatars.
  name: Anam.ai Avatars API
  phrasing_intents:
  - id: listAvatars
    intent: List my saved avatars
    question: Which custom avatars have I saved?
  - id: createAvatar
    intent: Create a custom avatar from an image
    question: How do I turn a photo into a custom avatar?
  - id: getAvatar
    intent: Get a saved avatar
    question: What are the details of one of my saved avatars?
  - id: updateAvatar
    intent: Rename a saved avatar
    question: Can I change the display name of an avatar I already saved?
  - id: deleteAvatar
    intent: Delete a saved avatar
    question: How do I delete an avatar I no longer need?
  phrasing_ops: 5
  slug: anamai-avatars-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Engine API from Anam.ai — 1 operation(s) for engine.
  name: Anam.ai Engine API
  phrasing_intents:
  - id: createEngineSession
    intent: Start a live persona session
    question: How do I start a live persona session for a user?
  phrasing_ops: 1
  slug: anamai-engine-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Knowledge API from Anam.ai — 6 operation(s) for knowledge.
  name: Anam.ai Knowledge API
  phrasing_intents:
  - id: listKnowledgeGroups
    intent: List knowledge groups
    question: Which knowledge groups exist in my organization?
  - id: createKnowledgeGroup
    intent: Create a knowledge group
    question: How do I create a new knowledge group for my RAG agents?
  - id: getKnowledgeGroup
    intent: Get a knowledge group
    question: What chunk size and overlap does a particular knowledge group use?
  - id: updateKnowledgeGroup
    intent: Update a knowledge group
    question: How do I change the chunk size of an existing knowledge group?
  - id: deleteKnowledgeGroup
    intent: Delete a knowledge group
    question: How do I delete a knowledge group I no longer use?
  - id: searchKnowledgeGroup
    intent: Search a knowledge group
    question: How do I find similar content in a knowledge group?
  - id: listKnowledgeGroupDocuments
    intent: List documents in a knowledge group
    question: Which documents are in a particular knowledge group?
  - id: uploadKnowledgeGroupDocument
    intent: Upload a document to a knowledge group
    question: How do I add a PDF or DOCX file to a knowledge group?
  phrasing_ops: 12
  slug: anamai-knowledge-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Meetings API from Anam.ai — 2 operation(s) for meetings.
  name: Anam.ai Meetings API
  phrasing_intents:
  - id: listMeetingInvites
    intent: List meeting invites
    question: Which AI meeting invites have I sent out recently?
  - id: createMeetingInvite
    intent: Invite a persona to a meeting
    question: How do I invite an AI persona to a Google Meet or Zoom?
  - id: getMeetingInvite
    intent: Get a meeting invite
    question: What are the details of one meeting invite?
  - id: cancelMeetingInvite
    intent: Cancel a pending meeting invite
    question: How do I cancel a meeting invite that hasn't happened yet?
  phrasing_ops: 4
  slug: anamai-meetings-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Personas API from Anam.ai — 2 operation(s) for personas.
  name: Anam.ai Personas API
  phrasing_intents:
  - id: listPersonas
    intent: List personas
    question: Which personas have I created?
  - id: createPersona
    intent: Create a persona
    question: How do I create a persona with a custom avatar and voice?
  - id: getPersona
    intent: Get a persona
    question: What avatar and voice does a given persona use?
  - id: updatePersona
    intent: Update a persona
    question: How do I change the avatar or voice of an existing persona?
  - id: deletePersona
    intent: Delete a persona
    question: How do I delete a persona I no longer need?
  - id: getPersonaWidget
    intent: Get a persona's widget config
    question: What does a persona's widget display look like?
  phrasing_ops: 6
  slug: anamai-personas-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Sessions API from Anam.ai — 9 operation(s) for sessions.
  name: Anam.ai Sessions API
  phrasing_intents:
  - id: createSessionToken
    intent: Create a session token for the SDK
    question: How do I get a session token to start an Anam session in my app?
  - id: createWidgetSessionToken
    intent: Create a widget session token
    question: How do I generate a session token for a widget hosted on my site?
  - id: listSessions
    intent: List sessions in the organization
    question: Which sessions has my organization started?
  - id: getSessionConcurrency
    intent: Check concurrent session limits
    question: How many concurrent sessions can my organization start right now?
  - id: getAggregatedSessionAnalytics
    intent: Get aggregated session latency analytics
    question: What are the average and 99th-percentile latencies across my sessions?
  - id: getSession
    intent: Get a session and its tool calls
    question: What tool calls were made during a finished session?
  - id: deleteSession
    intent: Permanently delete a session's data
    question: How do I permanently wipe all customer information from a session?
  - id: getSessionTranscript
    intent: Get a session's conversation transcript
    question: Can I read the full conversation transcript of a session?
  phrasing_ops: 13
  slug: anamai-sessions-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Share Links API from Anam.ai — 2 operation(s) for share links.
  name: Anam.ai Share Links API
  phrasing_intents:
  - id: listShareLinks
    intent: List share links
    question: Which share links exist in my organization?
  - id: createShareLink
    intent: Create a share link
    question: How do I generate a share link for a persona?
  - id: getShareLink
    intent: Get a share link
    question: What expiry and usage limit does a share link have?
  - id: updateShareLink
    intent: Update a share link
    question: Can I extend the expiry of an existing share link?
  - id: deleteShareLink
    intent: Delete a share link
    question: How do I remove a share link I no longer need?
  phrasing_ops: 5
  slug: anamai-share-links-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Tools API from Anam.ai — 2 operation(s) for tools.
  name: Anam.ai Tools API
  phrasing_intents:
  - id: listTools
    intent: List the organization's tools
    question: Which tools are available for function calling in my Anam AI organization?
  - id: createTool
    intent: Create a tool for function calling
    question: How do I add a new tool that the LLM can call during persona sessions?
  - id: getTool
    intent: Get a tool by ID
    question: What type and configuration does a specific tool have?
  - id: updateTool
    intent: Update an existing tool
    question: Can I rename an existing tool or change its description?
  - id: deleteTool
    intent: Delete a tool
    question: How do I remove a tool from my organization?
  phrasing_ops: 5
  slug: anamai-tools-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Voices API from Anam.ai — 3 operation(s) for voices.
  name: Anam.ai Voices API
  phrasing_intents:
  - id: createVoiceImport
    intent: Import a provider voice
    question: How do I import an ElevenLabs or Cartesia voice into Anam?
  - id: listVoices
    intent: List my voices
    question: Which voices have I imported into Anam?
  - id: createVoice
    intent: Clone a voice from audio
    question: How do I clone a voice from a short audio clip?
  - id: createVoicePresignedUpload
    intent: Get a presigned URL for a large voice clip
    question: How do I upload a voice-clone clip larger than 4.5MB?
  - id: getVoice
    intent: Get a voice
    question: What model and gender does one of my voices use?
  - id: updateVoice
    intent: Rename or re-model a voice
    question: How do I rename a voice I already created?
  - id: deleteVoice
    intent: Delete a voice
    question: How do I delete a voice I no longer use?
  phrasing_ops: 7
  slug: anamai-voices-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The LLMs API from Anam.ai — 2 operation(s) for llms.
  name: Anam.ai LL Ms API
  phrasing_intents:
  - id: listLlms
    intent: List LLMs available to my org
    question: Which LLMs can my organization use?
  - id: createLlm
    intent: Add a new LLM configuration
    question: How do I add a custom LLM endpoint for my personas?
  - id: getLlm
    intent: Get an LLM configuration
    question: What URLs and model does a particular LLM use?
  - id: updateLlm
    intent: Update an LLM configuration
    question: Can I change the URL or model of an existing LLM?
  - id: deleteLlm
    intent: Delete an LLM configuration
    question: Why can't I delete an LLM that a persona still uses?
  phrasing_ops: 5
  slug: anamai-llms-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Avatar Videos API from Anam.ai — 4 operation(s) for avatar videos.
  name: Anam.ai Avatar Videos API
  phrasing_intents:
  - id: createAvatarVideo
    intent: Render an avatar video from a script
    question: How do I turn a script into an avatar video?
  - id: listAvatarVideos
    intent: List avatar videos
    question: Which avatar videos have I created?
  - id: getAvatarVideo
    intent: Get an avatar video's status and replay URL
    question: Is my avatar video ready to watch?
  - id: cancelAvatarVideo
    intent: Cancel an avatar video render
    question: Can I cancel an avatar video that's still rendering?
  - id: retryAvatarVideo
    intent: Retry an avatar video
    question: Can I retry an avatar video that failed?
  phrasing_ops: 5
  slug: anamai-avatar-videos-api
- baseURL: https://api.anam.ai/v1/
  baseurl_source: declared
  description: The Pronunciation Dictionaries API from Anam.ai — 3 operation(s) for pronunciation dictionaries.
  name: Anam.ai Pronunciation Dictionaries API
  phrasing_intents:
  - id: listPronunciationDictionaries
    intent: List pronunciation dictionaries
    question: Which pronunciation dictionaries exist in my organization?
  - id: createPronunciationDictionary
    intent: Create a pronunciation dictionary
    question: How do I add a custom pronunciation dictionary for my voices?
  - id: importPronunciationDictionary
    intent: Import a pronunciation dictionary from a file
    question: Can I import a Cartesia pronunciation dictionary file?
  - id: getPronunciationDictionary
    intent: Get a pronunciation dictionary with its entries
    question: What entries are in a particular pronunciation dictionary?
  - id: updatePronunciationDictionary
    intent: Update a pronunciation dictionary
    question: How do I change the entries in an existing pronunciation dictionary?
  - id: deletePronunciationDictionary
    intent: Archive a pronunciation dictionary
    question: How do I archive a pronunciation dictionary so it can't be selected?
  phrasing_ops: 6
  slug: anamai-pronunciation-dictionaries-api
artifact_total: 76
collections:
- collection_type: postman
  name: Anam AI Avatars API
  slug: postman-anamai-avatars-api
- collection_type: postman
  name: Anam AI Avatars Engine API
  slug: postman-anamai-engine-api
- collection_type: postman
  name: Anam AI Avatars Knowledge API
  slug: postman-anamai-knowledge-api
- collection_type: postman
  name: Anam AI Avatars LLMs API
  slug: postman-anamai-llms-api
- collection_type: postman
  name: Anam AI Avatars Meetings API
  slug: postman-anamai-meetings-api
- collection_type: postman
  name: Anam AI Avatars Personas API
  slug: postman-anamai-personas-api
- collection_type: postman
  name: Anam AI Avatars Sessions API
  slug: postman-anamai-sessions-api
- collection_type: postman
  name: Anam AI Avatars Share Links API
  slug: postman-anamai-share-links-api
- collection_type: postman
  name: Anam AI Avatars Tools API
  slug: postman-anamai-tools-api
- collection_type: postman
  name: Anam AI Avatars Voices API
  slug: postman-anamai-voices-api
- collection_type: open
  name: Anam AI Avatars API
  slug: open-anamai-avatars-api
- collection_type: open
  name: Anam AI Avatars Engine API
  slug: open-anamai-engine-api
- collection_type: open
  name: Anam AI Avatars Knowledge API
  slug: open-anamai-knowledge-api
- collection_type: open
  name: Anam AI Avatars LLMs API
  slug: open-anamai-llms-api
- collection_type: open
  name: Anam AI Avatars Meetings API
  slug: open-anamai-meetings-api
- collection_type: open
  name: Anam AI Avatars Personas API
  slug: open-anamai-personas-api
- collection_type: open
  name: Anam AI Avatars Sessions API
  slug: open-anamai-sessions-api
- collection_type: open
  name: Anam AI Avatars Share Links API
  slug: open-anamai-share-links-api
- collection_type: open
  name: Anam AI Avatars Tools API
  slug: open-anamai-tools-api
- collection_type: open
  name: Anam AI Avatars Voices API
  slug: open-anamai-voices-api
common:
- group: build
  href: https://artifacts.apis.io/anamai/mcp/anamai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anamai-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/anamai/finops/anamai-finops.yml
  title: ''
  type: FinOps
  url: finops/anamai-finops.yml
- group: design
  href: https://artifacts.apis.io/anamai/rules/anamai-rules.yml
  title: ''
  type: Spectral
  url: rules/anamai-rules.yml
- group: design
  href: https://artifacts.apis.io/anamai/json-ld/anamai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anamai-context.jsonld
- group: design
  href: https://artifacts.apis.io/anamai/vocabulary/anamai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anamai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anamai/conventions/anamai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anamai-conventions.yml
- group: other
  href: https://artifacts.apis.io/anamai/a2a/anamai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anamai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/anamai/mcp/anamai-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anamai-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/anamai/hosts/anamai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anamai-hosts.yml
- group: build
  href: https://artifacts.apis.io/anamai/integrations/anamai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anamai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anamai/vendors/anamai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anamai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/anamai/mcp/anamai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/anamai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/anamai/plans/anamai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anamai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/anamai/capabilities/anamai-capability-edges.yml
  title: Anam.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/anamai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/anamai/overlays/anamai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anamai-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/anamai/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anam.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://anam.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anam.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://anam.ai/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://anam.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://anam.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://lab.anam.ai/register
- group: start
  title: ''
  type: Login
  url: https://lab.anam.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anam.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anam.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@anam.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anam-org
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anam.ai/
- group: operate
  href: https://artifacts.apis.io/anamai/changelog/anamai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anamai-changelog.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.anam.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.anam.ai/
- group: build
  href: https://artifacts.apis.io/anamai/packages/anamai-packages.yml
  title: ''
  type: Packages
  url: packages/anamai-packages.yml
- group: build
  href: https://artifacts.apis.io/anamai/packages/anamai-packages.yml
  title: ''
  type: SDKs
  url: packages/anamai-packages.yml
- group: agent
  href: https://artifacts.apis.io/anamai/mcp/anamai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/anamai-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://anam.ai/
- group: agent
  href: https://artifacts.apis.io/anamai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/anamai/llms/anamai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anamai-llms.txt
- group: agent
  href: https://artifacts.apis.io/anamai/well-known/anamai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anamai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anamai/well-known/anamai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anamai-security.txt
- group: auth
  title: ''
  type: Security
  url: https://anam.ai/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/anamai/conformance/anamai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anamai-conformance.yml
- group: design
  href: https://artifacts.apis.io/anamai/errors/anamai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anamai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anamai/lifecycle/anamai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anamai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anamai/conventions/anamai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anamai-conventions.yml
- group: design
  href: https://artifacts.apis.io/anamai/data-model/anamai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anamai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/anamai/rate-limits/anamai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anamai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/anamai/agentic-access/anamai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anamai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anamai/security/anamai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anamai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anamai/security/anamai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anamai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anamai/security/anamai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anamai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anamai/authentication/anamai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anamai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://anam.ai/
- group: commercial
  href: https://artifacts.apis.io/anamai/terms/anamai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anamai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anamai/privacy/anamai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anamai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anamai/compliance/anamai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anamai-compliance.yml
- group: other
  href: https://artifacts.apis.io/anamai/eligibility/anamai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anamai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anamai/ai-preferences/anamai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anamai-ai-preferences.yml
created: '2026-07-17'
description: Anam.ai is a real-time interactive AI avatar platform for building conversational video AI agents with photorealistic personas. Its proprietary CARA-4 avatar model streams over WebRTC with ultra-low latency (around 180ms) across 70+ languages, powering customer support, sales, tutoring, medical, and training use cases. The REST API (https://api.anam.ai/v1/) lets teams create and manage personas, avatars, voices, LLM configs, RAG knowledge groups, tools, share links, and sessions, and invite personas into Google Meet, Zoom, and Microsoft Teams calls via the Meetings API. Auth is a two-step Bearer flow (API key exchanged for a short-lived session token). Anam is HIPAA and SOC 2 certified. Surfaced as a Techstars portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Anam.ai Finops
  primary_unit: minute
  service_category: ''
  slug: anamai-finops
  template: false
image: https://framerusercontent.com/assets/cyASyHEg6g3WK5dCwQoOyyVbFZU.png
json_schemas:
- name: Avatar
  property_count: 17
  slug: anamai-avatar
- name: AvatarVideo
  property_count: 14
  slug: anamai-avatar-video
- name: Cartesia Sonic-3
  property_count: 3
  slug: anamai-cartesia-sonic3-voice-generation-options
- name: ConcurrencyStatus
  property_count: 4
  slug: anamai-concurrency-status
- name: CreateAvatarVideoRequest
  property_count: 12
  slug: anamai-create-avatar-video-request
- name: CreateMeetingInviteRequest
  property_count: 10
  slug: anamai-create-meeting-invite-request
- name: CreateVoiceImportRequest
  property_count: 9
  slug: anamai-create-voice-import-request
- name: ElevenLabs V1
  property_count: 3
  slug: anamai-eleven-labs-v1-voice-generation-options
- name: ElevenLabs V2
  property_count: 6
  slug: anamai-eleven-labs-v2-voice-generation-options
- name: KnowledgeDocument
  property_count: 13
  slug: anamai-knowledge-document
- name: KnowledgeGroup
  property_count: 8
  slug: anamai-knowledge-group
- name: KnowledgeSearchResult
  property_count: 6
  slug: anamai-knowledge-search-result
- name: LLM
  property_count: 21
  slug: anamai-llm
- name: MeetingInvite
  property_count: 12
  slug: anamai-meeting-invite
- name: Pagination
  property_count: 6
  slug: anamai-pagination
- name: Persona
  property_count: 23
  slug: anamai-persona
- name: PersonaShareLink
  property_count: 15
  slug: anamai-persona-share-link
- name: PersonaSummary
  property_count: 11
  slug: anamai-persona-summary
- name: PronunciationDictionary
  property_count: 6
  slug: anamai-pronunciation-dictionary
- name: PronunciationDictionarySummary
  property_count: 5
  slug: anamai-pronunciation-dictionary-summary
- name: PronunciationEntry
  property_count: 5
  slug: anamai-pronunciation-entry
- name: SessionAnalyticsTurn
  property_count: 25
  slug: anamai-session-analytics-turn
- name: SessionPronunciationDictionary
  property_count: 1
  slug: anamai-session-pronunciation-dictionary
- name: Session
  property_count: 16
  slug: anamai-session
- name: SessionToolCallDetail
  property_count: 14
  slug: anamai-session-tool-call-detail
- name: ShareLink
  property_count: 12
  slug: anamai-share-link
- name: Tool
  property_count: 9
  slug: anamai-tool
- name: VoiceDetectionOptions
  property_count: 6
  slug: anamai-voice-detection-options
- name: Voice
  property_count: 15
  slug: anamai-voice
jsonld:
- class_count: 44
  name: Anamai Context
  property_count: 210
  slug: anamai-context
layout: provider
mcp_servers:
- description: Remote MCP server at lab.anam.ai requiring OAuth.
  name: Anam.ai MCP Server
  slug: anamai-hosted-mcp-yml
modified: '2026-07-17'
name: Anam.ai
nav: Providers
network: true
overview: 'Anam.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Avatars API, Engine API, Knowledge API, and 9 more. Tagged areas include Company, AI Avatars, Conversational AI, Real-Time Video, and WebRTC.


  The Anam.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anam.ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 51 more developer resources.'
plans:
- name: Anam.ai Plans Pricing
  plan_count: 6
  slug: anamai-plans-pricing
- name: Anam.ai Price Estimates
  plan_count: 0
  slug: anamai-price-estimates
random_paper: 15
rate_limits:
- limit_count: 5
  name: Anam.ai Rate Limits
  slug: anamai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Anam.ai API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 13
  slug: anamai-rules
score:
  band: exemplar
  composite: 71.5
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
    base: 70.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.46
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 83.8
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/anamai/anamai-2026-07-25T200158.png
security:
- kind: authentication
  name: Anam.ai Authentication
  slug: anamai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Anam.ai Domain Security
  slug: anamai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anam.ai Vulnerability Disclosure
  slug: anamai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Anam.ai Trust Center
  slug: anamai-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: build-a-rag-knowledge-base-for-a-persona
  slug: anamai-build-knowledge-base
  url: https://artifacts.apis.io/anamai/skills/anamai-build-knowledge-base.md
- name: create-a-persona-and-start-a-live-avatar-session
  slug: anamai-create-persona-and-start-session
  url: https://artifacts.apis.io/anamai/skills/anamai-create-persona-and-start-session.md
- name: invite-a-persona-to-a-video-meeting
  slug: anamai-invite-persona-to-meeting
  url: https://artifacts.apis.io/anamai/skills/anamai-invite-persona-to-meeting.md
slug: anamai
tags:
- Company
- AI Avatars
- Conversational AI
- Real-Time Video
- WebRTC
- Digital Humans
- Generative AI
website: https://anam.ai/
---
