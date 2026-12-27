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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: The Agents API from Beyond Presence — 2 operation(s) for agents.
  name: Beyond Presence Agents API
  phrasing_intents:
  - id: create_agent_v1_agents_post
    intent: Create an agent
    question: How do I create a new agent?
  - id: list_agents_v1_agents_get
    intent: List my agents
    question: Which agents do I own?
  - id: update_agent_v1_agents__id__patch
    intent: Update an agent
    question: Can I change an agent's system prompt or greeting?
  - id: get_agent_v1_agents__id__get
    intent: Get an agent
    question: What system prompt and avatar does an agent use?
  - id: delete_agent_v1_agents__id__delete
    intent: Delete an agent
    question: How do I permanently remove an agent?
  phrasing_ops: 5
  slug: beyond-presence-agents-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: The Authentication API from Beyond Presence — 1 operation(s) for authentication.
  name: Beyond Presence Authentication API
  phrasing_intents:
  - id: verify_v1_auth_verify_get
    intent: Check that my API key is valid
    question: Is my API key still valid?
  phrasing_ops: 1
  slug: beyond-presence-authentication-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: The Avatars API from Beyond Presence — 2 operation(s) for avatars.
  name: Beyond Presence Avatars API
  phrasing_intents:
  - id: list_avatars_v1_avatars_get
    intent: List avatars I can use in agents
    question: Which avatars can I use in my agent conversations?
  - id: get_avatar_v1_avatars__id__get
    intent: Get an avatar by ID
    question: How do I look up one avatar's details?
  phrasing_ops: 2
  slug: beyond-presence-avatars-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: Retrieve information about the conversations your Managed Agents have had, including their status, participants, and transcripts.
  name: Beyond Presence Agent Conversations API
  phrasing_intents:
  - id: list_conversations_v1_conversations_get
    intent: List managed agent conversations
    question: Which conversations are my agents managing right now?
  - id: get_conversation_v1_conversations__id__get
    intent: Get an agent conversation
    question: What is the status of a specific agent conversation?
  - id: list_messages_v1_conversations__id__messages_get
    intent: List messages in an agent conversation
    question: What did the user and agent say in a managed conversation?
  phrasing_ops: 3
  slug: beyond-presence-agent-conversations-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: Primitives for embedding a Managed Agent in your own application with advanced cusotmization. **Most integrations do not need these.**
  name: Beyond Presence Agent Integration API
  phrasing_intents:
  - id: create_livekit_room_v1_livekit_rooms_post
    intent: Get LiveKit room credentials for an agent
    question: How do I get room credentials so my app can drive a conversation with an agent?
  phrasing_ops: 1
  slug: beyond-presence-agent-integration-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: Manage the knowledge base documents your Managed Agents can draw on during a conversation.
  name: Beyond Presence Agent Knowledge Files API
  phrasing_intents:
  - id: list_knowledge_files_v1_knowledge_files_get
    intent: List my knowledge files
    question: Which knowledge files have I uploaded to my agents?
  - id: create_knowledge_file_v1_knowledge_files_post
    intent: Create a knowledge file
    question: How do I upload a text file so my agent can reference it?
  - id: get_knowledge_file_v1_knowledge_files__id__get
    intent: Retrieve a knowledge file
    question: Can I read the extracted text from a knowledge file?
  - id: delete_knowledge_file_v1_knowledge_files__id__delete
    intent: Delete a knowledge file
    question: How do I remove a knowledge file my agent still references?
  - id: upload_knowledge_file_chunk_v1_knowledge_files__id__upload_put
    intent: Upload a chunk of a PDF knowledge file
    question: How do I upload the chunks of a PDF knowledge file?
  - id: submit_knowledge_file_v1_knowledge_files__id__submit_post
    intent: Finalize a chunked knowledge file upload
    question: How do I finish uploading a PDF knowledge file?
  phrasing_ops: 6
  slug: beyond-presence-agent-knowledge-files-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: Store credentials for external services, such as an OpenAI-compatible LLM, so Managed Agents can reference them by ID.
  name: Beyond Presence Agents External APIs API
  phrasing_intents:
  - id: create_external_api_v1_external_apis_post
    intent: Store an external API configuration
    question: How do I store an LLM or ElevenLabs API key so my agents can use it?
  - id: list_external_apis_v1_external_apis_get
    intent: List external API configurations
    question: Which external API configurations have I stored for my agents?
  - id: get_external_api_v1_external_apis__id__get
    intent: Retrieve an external API configuration
    question: What does a stored external API configuration look like without its secret?
  - id: delete_external_api_v1_external_apis__id__delete
    intent: Delete an external API configuration
    question: How do I delete an external API configuration and its stored secret?
  phrasing_ops: 4
  slug: beyond-presence-agents-external-apis-api
- baseURL: https://api.bey.dev
  baseurl_source: declared
  description: Attach an avatar to a voice agent you build and run yourself. Prefer using the [LiveKit Plugin](https://docs.bey.dev/integrations/voice-agents/livekit) over calling these endpoints directly.
  name: Beyond Presence Speech-to-Video Sessions API
  phrasing_intents:
  - id: create_session_v1_sessions_post
    intent: Create a speech-to-video session
    question: How do I start a speech-to-video session?
  - id: list_sessions_v1_sessions_get
    intent: List speech-to-video sessions
    question: What speech-to-video sessions have I created?
  - id: get_session_v1_sessions__id__get
    intent: Get a speech-to-video session
    question: What are the details of one speech-to-video session?
  phrasing_ops: 3
  slug: beyond-presence-speech-to-video-sessions-api
artifact_total: 32
asyncapis:
- description: ''
  name: Beyond Presence Webhooks
  slug: beyond-presence-webhooks
collections:
- collection_type: postman
  name: Fast Agents API
  slug: postman-beyond-presence-agents-api
- collection_type: postman
  name: Fast Agents Authentication API
  slug: postman-beyond-presence-authentication-api
- collection_type: postman
  name: Fast Agents Avatars API
  slug: postman-beyond-presence-avatars-api
- collection_type: postman
  name: Fast Agents Calls API
  slug: postman-beyond-presence-calls-api
- collection_type: postman
  name: Fast Agents External APIs API
  slug: postman-beyond-presence-external-apis-api
- collection_type: postman
  name: Fast Agents Knowledge Files API
  slug: postman-beyond-presence-knowledge-files-api
- collection_type: postman
  name: Fast Agents Sessions API
  slug: postman-beyond-presence-sessions-api
- collection_type: open
  name: Fast Agents API
  slug: open-beyond-presence-agents-api
- collection_type: open
  name: Fast Agents Authentication API
  slug: open-beyond-presence-authentication-api
- collection_type: open
  name: Fast Agents Avatars API
  slug: open-beyond-presence-avatars-api
- collection_type: open
  name: Fast Agents Calls API
  slug: open-beyond-presence-calls-api
- collection_type: open
  name: Fast Agents External APIs API
  slug: open-beyond-presence-external-apis-api
- collection_type: open
  name: Fast Agents Knowledge Files API
  slug: open-beyond-presence-knowledge-files-api
- collection_type: open
  name: Fast Agents Sessions API
  slug: open-beyond-presence-sessions-api
common:
- group: other
  href: https://artifacts.apis.io/beyond-presence/capabilities/beyond-presence-capability-edges.yml
  title: Beyond Presence Business Capability Map
  type: CapabilityMap
  url: capabilities/beyond-presence-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-presence/plans/beyond-presence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beyond-presence-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://bey.dev
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/beyond-presence/overview
- group: other
  href: https://artifacts.apis.io/beyond-presence/a2a/beyond-presence-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/beyond-presence-a2a.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bey.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bey.dev/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bey.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bey.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://beyondpresence.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://beyondpresence.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bey.chat/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beyondpresence.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beyondpresence.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/A3JTzk5aWa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bey-dev
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.bey.dev/learn/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bey.dev/
- group: operate
  href: https://artifacts.apis.io/beyond-presence/changelog/beyond-presence-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beyond-presence-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bey.dev/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bey.dev/
- group: agent
  href: https://artifacts.apis.io/beyond-presence/llms/beyond-presence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyond-presence-llms.txt
- group: build
  href: https://artifacts.apis.io/beyond-presence/packages/beyond-presence-packages.yml
  title: ''
  type: Packages
  url: packages/beyond-presence-packages.yml
- group: build
  href: https://artifacts.apis.io/beyond-presence/packages/beyond-presence-packages.yml
  title: ''
  type: SDKs
  url: packages/beyond-presence-packages.yml
- group: agent
  href: https://artifacts.apis.io/beyond-presence/mcp/beyond-presence-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/beyond-presence-mcp.yml
- group: auth
  href: https://artifacts.apis.io/beyond-presence/authentication/beyond-presence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyond-presence-authentication.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/conventions/beyond-presence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beyond-presence-conventions.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/errors/beyond-presence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyond-presence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/lifecycle/beyond-presence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beyond-presence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/conformance/beyond-presence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyond-presence-conformance.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/data-model/beyond-presence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyond-presence-data-model.yml
- group: design
  href: https://artifacts.apis.io/beyond-presence/components/beyond-presence-components.yml
  title: ''
  type: Components
  url: components/beyond-presence-components.yml
- group: auth
  href: https://artifacts.apis.io/beyond-presence/security/beyond-presence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyond-presence-domain-security.yml
- group: other
  href: https://artifacts.apis.io/beyond-presence/overlays/beyond-presence-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beyond-presence-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/beyond-presence/asyncapi/beyond-presence-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beyond-presence-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/beyond-presence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-presence/terms/beyond-presence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyond-presence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyond-presence/privacy/beyond-presence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyond-presence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyond-presence/compliance/beyond-presence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/beyond-presence-compliance.yml
- group: other
  href: https://artifacts.apis.io/beyond-presence/eligibility/beyond-presence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyond-presence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyond-presence/ai-preferences/beyond-presence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyond-presence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beyond-presence/data-license/beyond-presence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beyond-presence-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bey.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bey.dev/.well-known/skills/index.json
created: '2026-07-17'
description: 'Beyond Presence (brand "bey") is a Europe-based AI company building real-time conversational AI video agents and speech-to-video (S2V) technology. Its platform lets developers deploy hyper-realistic AI video avatars that respond in real time (sub-1.2s latency at up to 1080p) across HR, sales, support, and coaching use cases. Two products are exposed through one REST API at api.bey.dev: a Speech-to-Video API that turns audio streams into lifelike avatars over LiveKit, and a Managed Agents API that runs end-to-end conversational agents with knowledge files, external LLM/API configuration, and webhook events. Official Python and TypeScript SDKs, an OpenAPI spec, and GDPR / SOC 2 Type II compliance are published. Surfaced as an HV Capital portfolio company and enriched from its public developer surface.'
finops:
- has_sources: true
  method: derived
  name: Beyond Presence Finops
  primary_unit: 2k credits/month
  service_category: ''
  slug: beyond-presence-finops
  template: false
image: https://beyondpresence.ai/favicon.ico
layout: provider
modified: '2026-09-16'
name: Beyond Presence
nav: Providers
network: true
overview: 'Beyond Presence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agents API, Authentication API, Avatars API, and 5 more. Tagged areas include Company, Ai Enterprise Software, Artificial Intelligence, Avatars, and Video.


  The Beyond Presence catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Beyond Presence''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: Beyond Presence Plans Pricing
  plan_count: 5
  slug: beyond-presence-plans-pricing
- name: Beyond Presence Price Estimates
  plan_count: 0
  slug: beyond-presence-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Beyond Presence API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: beyond-presence-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 17.9
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.07
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 69.9
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 65.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beyond-presence/beyond-presence-2026-07-25T202842.png
security:
- kind: authentication
  name: Beyond Presence Authentication
  slug: beyond-presence-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Beyond Presence Domain Security
  slug: beyond-presence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Beyond Presence Trust Center
  slug: beyond-presence-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 2
skills:
- name: Ground an agent with a knowledge file
  slug: beyond-presence-ground-agent-with-knowledge
  url: https://artifacts.apis.io/beyond-presence/skills/beyond-presence-ground-agent-with-knowledge.md
- name: Create an agent and launch a call
  slug: beyond-presence-launch-agent-call
  url: https://artifacts.apis.io/beyond-presence/skills/beyond-presence-launch-agent-call.md
slug: beyond-presence
tags:
- Company
- Ai Enterprise Software
- Artificial Intelligence
- Avatars
- Video
- Conversational AI
- Agents
- Speech To Video
- Real-Time Communication
- A2A
website: https://bey.dev
---
