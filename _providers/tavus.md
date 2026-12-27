---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Tavus Agentic Access
  operation_count: 54
  slug: tavus-agentic-access
  summary_line: 54 operations · 31 acting
api_count: 2
apis:
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Conversations API from Tavus — 3 operation(s) for conversations.
  name: Tavus Conversations API
  phrasing_intents:
  - id: createConversation
    intent: Start a video conversation with an AI replica
    question: How do I start a video chat with my AI replica?
  - id: listConversations
    intent: List my AI video conversations
    question: Which AI video conversations have I started?
  - id: getConversation
    intent: Get an AI video conversation
    question: What are the details of one of my AI video conversations?
  - id: deleteConversation
    intent: Permanently delete an AI video conversation
    question: How do I permanently delete an AI video conversation and its assets?
  - id: endConversation
    intent: End an AI video conversation
    question: How do I end an AI video conversation early?
  - id: sendAppMessage
    intent: Send an interaction event to a live conversation
    question: How do I send an interaction event to a live conversation from my server?
  - id: recordCanvasInteraction
    intent: Record a Magic Canvas interaction during a conversation
    question: How do I record a submit or skip interaction on a Magic Canvas card?
  - id: listCanvasInteractions
    intent: List Magic Canvas interactions in a conversation
    question: What Magic Canvas interactions were recorded in a conversation?
  phrasing_ops: 8
  slug: tavus-conversations-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Documents API from Tavus — 3 operation(s) for documents.
  name: Tavus Documents API
  phrasing_intents:
  - id: createDocument
    intent: Upload a document to the knowledge base
    question: How do I add a PDF or website to my knowledge base?
  - id: listDocuments
    intent: List knowledge base documents
    question: Which documents have I uploaded to my knowledge base?
  - id: getDocument
    intent: Get a knowledge base document
    question: What is the status of a specific document?
  - id: deleteDocument
    intent: Delete a knowledge base document
    question: How do I remove a document from my knowledge base?
  - id: patchDocument
    intent: Rename or retag a knowledge base document
    question: Can I rename a document already in the knowledge base?
  - id: recrawlDocument
    intent: Refresh a website document's content
    question: How do I fetch fresh content from a website document?
  phrasing_ops: 6
  slug: tavus-documents-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Guardrails API from Tavus — 2 operation(s) for guardrails.
  name: Tavus Guardrails API
  phrasing_intents:
  - id: createGuardrails
    intent: Create a set of guardrails
    question: How do I add a new set of guardrails to a persona?
  - id: getGuardrails
    intent: List sets of guardrails
    question: What guardrail sets are available for a persona?
  - id: getGuardrail
    intent: Get a guardrail set
    question: How do I look up one guardrail set by its ID?
  - id: patchGuardrails
    intent: Update fields of a guardrail set
    question: Can I change just some fields of a guardrail set?
  - id: deleteGuardrails
    intent: Delete a guardrail set
    question: How do I remove a whole guardrail set?
  - id: listGuardrailTags
    intent: List tags on guardrail sets
    question: Which tags are attached to my guardrail sets?
  - id: getV2GuardrailsByGuardrailId
    intent: Get one guardrail
    question: How do I fetch a single guardrail by its ID?
  - id: patchV2GuardrailsByGuardrailId
    intent: Update fields of a guardrail
    question: Can I change only certain fields of a guardrail?
  phrasing_ops: 9
  slug: tavus-guardrails-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Objectives API from Tavus — 2 operation(s) for objectives.
  name: Tavus Objectives API
  phrasing_intents:
  - id: createObjectives
    intent: Create conversation objectives
    question: How do I give a persona a goal to achieve in a conversation?
  - id: getObjectives
    intent: List conversation objectives
    question: What objectives are set for a persona's conversations?
  - id: getObjective
    intent: Get one conversation objective
    question: What does a specific objective say?
  - id: patchObjective
    intent: Update fields of an objective
    question: Can I change just the text of an objective without resending it?
  - id: deleteObjective
    intent: Delete a conversation objective
    question: Can I remove an objective a persona no longer needs?
  phrasing_ops: 5
  slug: tavus-objectives-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Personas API from Tavus — 2 operation(s) for personas.
  name: Tavus Personas API
  phrasing_intents:
  - id: createPersona
    intent: Create a persona
    question: How do I create a persona that uses a system prompt?
  - id: listPersonas
    intent: List personas
    question: Which personas have I created?
  - id: getPersona
    intent: Get a persona
    question: What system prompt and objectives does a persona have?
  - id: deletePersona
    intent: Delete a persona
    question: How do I delete a persona I no longer use?
  - id: patchPersona
    intent: Update a persona
    question: How do I change the system prompt on an existing persona?
  phrasing_ops: 5
  slug: tavus-personas-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Pronunciation Dictionaries API from Tavus — 2 operation(s) for pronunciation dictionaries.
  name: Tavus Pronunciation Dictionaries API
  phrasing_intents:
  - id: createPronunciationDictionary
    intent: Create a pronunciation dictionary
    question: How do I add custom pronunciation rules so my AI voice says words the way I want?
  - id: listPronunciationDictionaries
    intent: List pronunciation dictionaries
    question: Which pronunciation dictionaries have I created for my TTS personas?
  - id: getPronunciationDictionary
    intent: Get a pronunciation dictionary
    question: What rules are in a particular pronunciation dictionary?
  - id: patchPronunciationDictionary
    intent: Update a pronunciation dictionary
    question: Can I change the name of an existing pronunciation dictionary?
  - id: deletePronunciationDictionary
    intent: Delete a pronunciation dictionary
    question: How do I permanently remove a pronunciation dictionary from all my personas?
  phrasing_ops: 5
  slug: tavus-pronunciation-dictionaries-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Replacements API from Tavus — 2 operation(s) for replacements.
  name: Tavus Replacements API
  phrasing_intents:
  - id: createReplacement
    intent: Replace words in a video
    question: How do I replace specific words in a video?
  - id: listReplacements
    intent: List word replacement jobs
    question: Which word replacement jobs have I created?
  - id: getReplacement
    intent: Get a word replacement job
    question: What's the status of one word replacement job?
  - id: deleteReplacement
    intent: Delete a word replacement job
    question: Can I delete a word replacement job I no longer need?
  phrasing_ops: 4
  slug: tavus-replacements-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Replicas API from Tavus — 3 operation(s) for replicas.
  name: Tavus Replicas API
  phrasing_intents:
  - id: listReplicas
    intent: List my replicas
    question: Which replicas have I created with my API key?
  - id: createReplica
    intent: Create a replica from a video or image
    question: How do I create a replica from a training video URL?
  - id: getReplica
    intent: Get a replica's details
    question: What are the details of one of my replicas?
  - id: deleteReplica
    intent: Delete a replica
    question: How do I delete a replica I no longer use?
  - id: renameReplica
    intent: Rename a replica
    question: How do I rename an existing replica?
  phrasing_ops: 5
  slug: tavus-replicas-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Transcriptions API from Tavus — 2 operation(s) for transcriptions.
  name: Tavus Transcriptions API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe a video to text
    question: How do I turn the speech in a video into text?
  - id: listTranscriptions
    intent: List speech-to-text transcriptions
    question: Which speech-to-text transcriptions have I created?
  - id: getTranscription
    intent: Get a transcription
    question: What text did a transcription produce?
  - id: deleteTranscription
    intent: Delete a transcription
    question: Can I delete a transcription I no longer need?
  phrasing_ops: 4
  slug: tavus-transcriptions-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Videos API from Tavus — 3 operation(s) for videos.
  name: Tavus Videos API
  phrasing_intents:
  - id: listVideos
    intent: List my generated videos
    question: Which videos have I generated with my API key?
  - id: generateVideo
    intent: Generate a video from a script
    question: How do I turn a script into a video with a replica?
  - id: getVideo
    intent: Get a generated video
    question: What are the details of one video I generated?
  - id: deleteVideo
    intent: Delete a generated video
    question: How do I delete a video I no longer need?
  - id: renameVideo
    intent: Rename a generated video
    question: Can I change the name of a video I already generated?
  phrasing_ops: 5
  slug: tavus-videos-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Voices API from Tavus — 1 operation(s) for voices.
  name: Tavus Voices API
  phrasing_intents:
  - id: getVoices
    intent: List available voices
    question: Which voice names can I clone a replica from?
  - id: createVoice
    intent: Clone a voice from audio
    question: How do I clone a new voice from a sample of audio?
  - id: getVoice
    intent: Get a voice's status
    question: Is my cloned voice ready to use yet?
  - id: updateVoice
    intent: Rename or retag a voice
    question: Can I rename a voice I already created?
  - id: deleteVoice
    intent: Delete a voice
    question: How do I delete a voice I no longer need?
  phrasing_ops: 5
  slug: tavus-voices-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Connectors API from Tavus, for connectors.
  name: Tavus Connectors API
  phrasing_intents:
  - id: createConnector
    intent: Register an MCP server connector
    question: How do I register my MCP server so agents can call it?
  - id: listConnectors
    intent: List my MCP connectors
    question: Which MCP servers have I registered?
  - id: getConnector
    intent: Get a connector's details
    question: Is my connector usable, and what's its OAuth status?
  - id: updateConnector
    intent: Update a connector's name, URL or auth
    question: Can I change the endpoint or auth config of an existing connector?
  - id: deleteConnector
    intent: Delete a connector
    question: How do I stop agents from calling an MCP server?
  - id: previewConnector
    intent: Preview a connector's tools
    question: What tools does my connector expose before I import any?
  - id: runtimeCheckConnector
    intent: Check a connector's server is reachable
    question: Is my connector's server reachable right now?
  - id: reconnectConnectorOauth
    intent: Re-authorize an OAuth connector
    question: What do I do when an OAuth connector's refresh token stops working?
  phrasing_ops: 8
  slug: tavus-connectors-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Content Verification API from Tavus, for content verification.
  name: Tavus Content Verification API
  phrasing_intents:
  - id: createContentVerification
    intent: Start a watermark verification on a file
    question: How do I check a video for the invisible watermark Tavus embeds in every frame?
  - id: startContentVerification
    intent: Start the watermark check on an uploaded file
    question: How do I kick off the watermark verification once my file is uploaded?
  - id: getContentVerification
    intent: Get a watermark verification's status and result
    question: Has the watermark check finished, and did it detect a watermark?
  phrasing_ops: 3
  slug: tavus-content-verification-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Deployments API from Tavus, for deployments.
  name: Tavus Deployments API
  phrasing_intents:
  - id: createDeployment
    intent: Create a widget, embed or landing-page deployment
    question: How do I publish a widget deployment for a PAL?
  - id: listDeployments
    intent: List my agent deployments
    question: Which PALs have deployments on my account?
  - id: getDeployment
    intent: Get a deployment
    question: What status and channel does a deployment have?
  - id: patchDeployment
    intent: Apply a JSON patch to a deployment
    question: How do I update a deployment with a JSON patch?
  - id: deleteDeployment
    intent: Delete a deployment
    question: How do I remove a deployment I no longer need?
  phrasing_ops: 5
  slug: tavus-deployments-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Faces API from Tavus, for faces.
  name: Tavus Faces API
  phrasing_intents:
  - id: listFaces
    intent: List my custom and stock faces
    question: Which custom faces have I created?
  - id: createFace
    intent: Train a new face from a video or image
    question: How do I create a custom face from a training video?
  - id: validateFaceImage
    intent: Check an image before training a face
    question: Will this image pass the face training requirements?
  - id: getFace
    intent: Get a face's details
    question: What model and voice is a particular face trained on?
  - id: deleteFace
    intent: Delete a face
    question: How do I delete a face I no longer use?
  - id: updateFace
    intent: Change a face's name or default voice
    question: Can I change which voice a face speaks with?
  - id: renameReplica
    intent: Rename a face (legacy endpoint)
    question: Is there an older endpoint that only renames a face?
  phrasing_ops: 7
  slug: tavus-faces-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Memory Stores API from Tavus, for memory stores.
  name: Tavus Memory Stores API
  phrasing_intents:
  - id: createMemoryStore
    intent: Create a memory store for a PAL and participant
    question: How do I create a memory store for a PAL before the participant's first conversation?
  - id: listMemoryStores
    intent: List memory stores
    question: Which memory stores do I own?
  - id: getMemoryStore
    intent: Get a memory store's pinned and learned memories
    question: What pinned and learned memories does a memory store hold?
  - id: deleteMemoryStore
    intent: Delete a memory store
    question: How do I delete a memory store so it can't be used again?
  - id: createPinnedMemory
    intent: Add a static fact to a memory store
    question: How do I add a fact that a PAL must always know?
  - id: listPinnedMemories
    intent: List the pinned facts in a memory store
    question: What pinned facts are in a memory store?
  - id: updatePinnedMemory
    intent: Replace a pinned fact in a memory store
    question: How do I correct a fact that's already pinned in a memory store?
  - id: deletePinnedMemory
    intent: Delete one pinned fact from a memory store
    question: How do I remove a single pinned fact from a memory store?
  phrasing_ops: 11
  slug: tavus-memory-stores-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The PAL Tools API from Tavus, for pal tools.
  name: Tavus PAL Tools API
  phrasing_intents:
  - id: attachToolsToPersona
    intent: Attach tools to a PAL
    question: How do I give my PAL access to a new tool?
  - id: listPersonaTools
    intent: List tools attached to a PAL
    question: Which standalone tools are attached to my PAL?
  - id: detachToolFromPersona
    intent: Detach a tool from a PAL
    question: How do I remove a tool from a PAL without deleting the tool?
  phrasing_ops: 3
  slug: tavus-pal-tools-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The PALs API from Tavus, for pals.
  name: Tavus PALs API
  phrasing_intents:
  - id: createPal
    intent: Create a PAL
    question: How do I create a PAL that speaks a particular greeting in every conversation?
  - id: listPersonas
    intent: List PALs
    question: Which PALs have I created?
  - id: checkConferencingUsername
    intent: Check a conferencing username
    question: Is a Google Meet or Zoom username available?
  - id: getPal
    intent: Get a PAL
    question: How do I look up one PAL by ID?
  - id: deletePal
    intent: Delete a PAL
    question: How do I delete a PAL?
  - id: patchPal
    intent: Update specific fields of a PAL
    question: Can I change just one field of an existing PAL without resending the whole thing?
  - id: publishPal
    intent: Publish a PAL
    question: How do I make a PAL Builder draft live?
  phrasing_ops: 7
  slug: tavus-pals-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Skills API from Tavus, for skills.
  name: Tavus Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills in the registry
    question: Which pre-built skills are available to attach to a PAL?
  - id: getSkill
    intent: Get a skill's metadata
    question: What metadata is stored for a skill in the registry?
  - id: listPersonaSkills
    intent: List a PAL's attached skills
    question: Which skills are attached to a PAL?
  - id: replacePersonaSkills
    intent: Replace a PAL's skill set
    question: Can I replace a PAL's entire skill set in one call?
  - id: getPersonaSkill
    intent: Get one skill on a PAL
    question: How do I check the configuration of a single skill on a PAL?
  - id: attachSkillToPersona
    intent: Attach a skill to a PAL
    question: How do I attach a skill to a PAL?
  - id: updatePersonaSkill
    intent: Update a skill's config on a PAL
    question: Can I change only the configuration of a skill already attached to a PAL?
  - id: detachSkillFromPersona
    intent: Detach a skill from a PAL
    question: How do I stop a skill from applying to a PAL's future conversations?
  phrasing_ops: 8
  slug: tavus-skills-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Tools API from Tavus, for tools.
  name: Tavus Tools API
  phrasing_intents:
  - id: createTool
    intent: Create a standalone tool
    question: How do I create a tool that runs during a conversation?
  - id: getTools
    intent: List tools
    question: Which tools have I created?
  - id: getTool
    intent: Get a tool
    question: What are the settings of one tool?
  - id: updateTool
    intent: Update a tool
    question: How do I rename an existing tool?
  - id: deleteTool
    intent: Delete a tool
    question: How do I delete a tool I no longer use?
  phrasing_ops: 5
  slug: tavus-tools-api
- baseURL: https://tavusapi.com
  baseurl_source: declared
  description: The Lip Sync API from Tavus, for lip sync.
  name: Tavus Lip Sync API
  phrasing_intents:
  - id: createLipsync
    intent: Create a lip-sync video
    question: How do I sync a speaker's mouth movements to a new audio track?
  - id: listLipsyncs
    intent: List lip-sync videos
    question: Which lip-sync videos has my account created?
  - id: getLipsync
    intent: Get a lip-sync video
    question: Has my lip-sync finished processing?
  - id: deleteLipsync
    intent: Delete a lip-sync video
    question: Can I delete a lip-sync video I no longer need?
  phrasing_ops: 4
  slug: tavus-lip-sync-api
artifact_total: 64
asyncapis:
- description: ''
  name: Tavus Webhooks
  slug: tavus-webhooks
collections:
- collection_type: open
  name: Tavus Developer API Collection Conversations API
  slug: open-tavus-conversations-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Documents API
  slug: open-tavus-documents-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Guardrails API
  slug: open-tavus-guardrails-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Lipsync API
  slug: open-tavus-lipsync-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Objectives API
  slug: open-tavus-objectives-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Personas API
  slug: open-tavus-personas-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Pronunciation Dictionaries API
  slug: open-tavus-pronunciation-dictionaries-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Replacements API
  slug: open-tavus-replacements-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Replicas API
  slug: open-tavus-replicas-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Transcriptions API
  slug: open-tavus-transcriptions-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Videos API
  slug: open-tavus-videos-api
- collection_type: open
  name: Tavus Developer API Collection Conversations Voices API
  slug: open-tavus-voices-api
- collection_type: open
  name: Tavus Developer API Collection
  slug: open-tavus
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tavus.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tavus.io/privacy-policy
- group: design
  href: https://artifacts.apis.io/tavus/rules/tavus-rules.yml
  title: ''
  type: Spectral
  url: rules/tavus-rules.yml
- group: design
  href: https://artifacts.apis.io/tavus/json-ld/tavus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tavus-context.jsonld
- group: design
  href: https://artifacts.apis.io/tavus/vocabulary/tavus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tavus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tavus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tavus/asyncapi/tavus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tavus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tavus/data-model/tavus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tavus-data-model.yml
- group: build
  href: https://artifacts.apis.io/tavus/cli/tavus-cli.yml
  title: ''
  type: CLI
  url: cli/tavus-cli.yml
- group: operate
  href: https://artifacts.apis.io/tavus/changelog/tavus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tavus-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tavus.io/
- group: design
  href: https://artifacts.apis.io/tavus/errors/tavus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tavus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tavus/conformance/tavus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tavus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tavus/llms/tavus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tavus-llms.txt
- group: other
  href: https://artifacts.apis.io/tavus/a2a/tavus-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tavus-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tavus/mcp/tavus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tavus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tavus/well-known/tavus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tavus-well-known.yml
- group: other
  href: https://artifacts.apis.io/tavus/hosts/tavus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tavus-hosts.yml
- group: build
  href: https://artifacts.apis.io/tavus/integrations/tavus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tavus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tavus/vendors/tavus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tavus-vendors.yml
- group: build
  href: https://artifacts.apis.io/tavus/packages/tavus-packages.yml
  title: ''
  type: Packages
  url: packages/tavus-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.tavus.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tavus.io
- group: start
  title: ''
  type: Login
  url: https://maker.tavus.io/auth/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tavus.io/sections/onboarding-guide/pal-strategies
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tavus.io\
- group: other
  href: https://artifacts.apis.io/tavus/capabilities/tavus-capability-edges.yml
  title: Tavus Business Capability Map
  type: CapabilityMap
  url: capabilities/tavus-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tavus/plans/tavus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tavus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tavus/rate-limits/tavus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tavus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tavus/finops/tavus-finops.yml
  title: ''
  type: FinOps
  url: finops/tavus-finops.yml
- group: agent
  href: https://artifacts.apis.io/tavus/agentic-access/tavus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tavus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tavus/security/tavus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tavus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tavus/security/tavus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tavus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tavus/authentication/tavus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tavus-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tavus.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tavus.io
- group: company
  title: ''
  type: Blog
  url: https://www.tavus.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tavus-Engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tavus.io/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tavus.io/llms.txt
- group: other
  href: https://artifacts.apis.io/tavus/compliance/tavus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tavus-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tavus-engineering/tavus-skills
created: '2026-05-23'
description: Tavus builds the Conversational Video Interface (CVI), an end‑to‑end platform that combines advanced AI behavior with lifelike digital humans to enable real‑time, face‑to‑face video conversations. Developers can create personal AI replicas from a short video or a single image using the Phoenix‑4 model or image‑to‑replica technology, generate asynchronous personalized videos, and run live conversational sessions backed by configurable personas, custom large language models, tool integrations, and document knowledge bases. The service targets product teams looking to embed human‑like AI into sales, support, healthcare, education, and recruiting experiences, offering usage‑based developer pricing and enterprise contracts for scalable deployment across industries.
finops:
- has_sources: true
  method: derived
  name: Tavus Finops
  primary_unit: minute
  service_category: ''
  slug: tavus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tavus.png
json_schemas:
- name: canvasInteractionRequest
  property_count: 7
  slug: tavus-canvas-interaction-request
- name: conferencingLayer
  property_count: 2
  slug: tavus-conferencing-layer
- name: conferencingUsernameCheck
  property_count: 2
  slug: tavus-conferencing-username-check
- name: connector
  property_count: 15
  slug: tavus-connector
- name: ContentVerification
  property_count: 5
  slug: tavus-content-verification
- name: deployment
  property_count: 16
  slug: tavus-deployment
- name: learnedMemory
  property_count: 2
  slug: tavus-learned-memory
- name: memoryStore
  property_count: 7
  slug: tavus-memory-store
- name: memoryStoreSummary
  property_count: 3
  slug: tavus-memory-store-summary
- name: pinnedMemory
  property_count: 4
  slug: tavus-pinned-memory
- name: recording_storage_config
  property_count: 13
  slug: tavus-recording-storage-config
- name: SkillAttachment
  property_count: 4
  slug: tavus-skill-attachment
- name: tool
  property_count: 14
  slug: tavus-tool
- name: Voice
  property_count: 8
  slug: tavus-voice
jsonld:
- class_count: 42
  name: Tavus Context
  property_count: 105
  slug: tavus-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tavus.io over HTTP.
  name: Tavus MCP Server
  slug: tavus
modified: '2026-05-23'
name: Tavus
nav: Providers
network: true
overview: 'Tavus publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Conversations API, Documents API, Guardrails API, and 18 more. Tagged areas include Artificial Intelligence, Generative AI, Video, Conversational AI, and Avatars.


  The Tavus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tavus'' developer surface includes CLI, changelog, support, getting-started guide, authentication, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: Tavus Plans Pricing
  plan_count: 13
  slug: tavus-plans-pricing
- name: Tavus Price Estimates
  plan_count: 0
  slug: tavus-price-estimates
random_paper: 3
rate_limits:
- limit_count: 2
  name: Tavus Rate Limits
  slug: tavus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Tavus API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 14
  slug: tavus-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.69
  coverage:
    artifact_dirs: 41
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tavus/tavus-2026-06-20T194933.png
security:
- kind: authentication
  name: Tavus Authentication
  slug: tavus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tavus Domain Security
  slug: tavus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tavus Trust Center
  slug: tavus-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: tavus-create-and-get-deployment
  slug: tavus-create-and-get-deployment
  url: https://artifacts.apis.io/tavus/skills/tavus-create-and-get-deployment.md
- name: tavus-create-get-list-delete-transcription
  slug: tavus-create-get-list-delete-transcription
  url: https://artifacts.apis.io/tavus/skills/tavus-create-get-list-delete-transcription.md
- name: tavus-create-retrieve-delete-lipsync
  slug: tavus-create-retrieve-delete-lipsync
  url: https://artifacts.apis.io/tavus/skills/tavus-create-retrieve-delete-lipsync.md
- name: tavus-voice-creation
  slug: tavus-voice-creation
  url: https://artifacts.apis.io/tavus/skills/tavus-voice-creation.md
slug: tavus
tags:
- Artificial Intelligence
- Generative AI
- Video
- Conversational AI
- Avatars
- Replicas
- Personalization
- Real-Time
- CVI
- Webhook
website: https://www.tavus.io
---
