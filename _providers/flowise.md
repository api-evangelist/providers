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
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Flowise Agentic Access
  operation_count: 46
  slug: flowise-agentic-access
  summary_line: 46 operations · 29 acting
api_count: 1
apis:
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The assistants API from Flowise — 2 operation(s) for assistants.
  name: Flowise Assistants API
  phrasing_intents:
  - id: createAssistant
    intent: Create an assistant
    question: How do I create a new assistant with a custom icon?
  - id: listAssistants
    intent: List all assistants
    question: Which assistants have I created in Flowise?
  - id: getAssistantById
    intent: Get an assistant
    question: How do I view one assistant's details?
  - id: updateAssistant
    intent: Update an assistant
    question: Can I change an existing assistant's details?
  - id: deleteAssistant
    intent: Delete an assistant
    question: How do I delete an assistant I no longer use?
  phrasing_ops: 5
  slug: flowise-assistants-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The attachments API from Flowise — 1 operation(s) for attachments.
  name: Flowise Attachments API
  phrasing_intents:
  - id: createAttachment
    intent: Upload files to a chat
    question: How do I attach files to a chat in a Flowise chatflow?
  phrasing_ops: 1
  slug: flowise-attachments-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The chatflows API from Flowise — 3 operation(s) for chatflows.
  name: Flowise Chatflows API
  phrasing_intents:
  - id: createChatflow
    intent: Create a chatflow
    question: How do I create a new chatbot flow?
  - id: listChatflows
    intent: List chatflows
    question: Which chatflows are available in my Flowise instance?
  - id: getChatflowById
    intent: Get a chatflow by ID
    question: How do I fetch one chatflow by its ID?
  - id: updateChatflow
    intent: Update a chatflow
    question: How do I change the flow data of an existing chatflow?
  - id: deleteChatflow
    intent: Delete a chatflow
    question: How do I delete a chatflow?
  - id: getChatflowByApiKey
    intent: Get a chatflow by API key
    question: How do I find the chatflow that uses a given API key?
  phrasing_ops: 6
  slug: flowise-chatflows-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The chatmessage API from Flowise — 1 operation(s) for chatmessage.
  name: Flowise Chatmessage API
  phrasing_intents:
  - id: getAllChatMessages
    intent: List chat messages in a chatflow
    question: How do I see all chat messages from a chatflow?
  - id: removeAllChatMessages
    intent: Delete all chat messages in a chatflow
    question: How do I clear every chat message from a chatflow?
  phrasing_ops: 2
  slug: flowise-chatmessage-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The document-store API from Flowise — 9 operation(s) for document-store.
  name: Flowise Document Store API
  phrasing_intents:
  - id: createDocumentStore
    intent: Create a document store
    question: How do I create a new document store for my vector store?
  - id: getAllDocumentStores
    intent: List document stores
    question: Which document stores exist in my Flowise instance?
  - id: getDocumentStoreById
    intent: Get a document store
    question: What loaders and embedding config does a document store have?
  - id: updateDocumentStore
    intent: Update a document store
    question: How do I change the embedding config of an existing document store?
  - id: deleteDocumentStore
    intent: Delete a document store
    question: How do I delete a document store I no longer use?
  - id: upsertDocument
    intent: Add or replace documents in a store
    question: How do I load new files into an existing document store?
  - id: refreshDocument
    intent: Re-process all documents in a store
    question: How do I re-process every document in a document store?
  - id: queryVectorStore
    intent: Search a document store's chunks
    question: How do I find the chunks in a document store that match a query?
  phrasing_ops: 13
  slug: flowise-document-store-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The feedback API from Flowise — 2 operation(s) for feedback.
  name: Flowise Feedback API
  phrasing_intents:
  - id: createChatMessageFeedbackForChatflow
    intent: Give feedback on a chat message
    question: How do I rate a specific message in a chatflow?
  - id: getAllChatMessageFeedback
    intent: List feedback on a chatflow's messages
    question: What feedback have users given on a chatflow?
  - id: updateChatMessageFeedbackForChatflow
    intent: Update chat message feedback
    question: Can I change a rating I already gave on a chat message?
  phrasing_ops: 3
  slug: flowise-feedback-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The leads API from Flowise — 2 operation(s) for leads.
  name: Flowise Leads API
  phrasing_intents:
  - id: createLead
    intent: Create a lead in a chatflow
    question: How do I add a new lead to a chatflow?
  - id: getAllLeadsForChatflow
    intent: List leads in a chatflow
    question: Which leads have been captured in a chatflow?
  phrasing_ops: 2
  slug: flowise-leads-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The ping API from Flowise — 1 operation(s) for ping.
  name: Flowise Ping API
  phrasing_intents:
  - id: pingServer
    intent: Ping the Flowise server
    question: Is the Flowise server up and running?
  phrasing_ops: 1
  slug: flowise-ping-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The prediction API from Flowise — 1 operation(s) for prediction.
  name: Flowise Prediction API
  phrasing_intents:
  - id: createPrediction
    intent: Ask a flow a question and get an AI response
    question: How do I send a message to a flow and get an AI answer back?
  phrasing_ops: 1
  slug: flowise-prediction-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The tools API from Flowise — 2 operation(s) for tools.
  name: Flowise Tools API
  phrasing_intents:
  - id: createTool
    intent: Create a tool
    question: How do I add a new tool to Flowise?
  - id: getAllTools
    intent: List all tools
    question: Which tools are available in my Flowise instance?
  - id: getToolById
    intent: Get a tool by ID
    question: How do I look up one tool by its ID?
  - id: updateTool
    intent: Update a tool by ID
    question: Can I change a tool's description or icon after creating it?
  - id: deleteTool
    intent: Delete a tool by ID
    question: How do I remove a tool I no longer use?
  phrasing_ops: 5
  slug: flowise-tools-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The upsert-history API from Flowise — 1 operation(s) for upsert-history.
  name: Flowise Upsert History API
  phrasing_intents:
  - id: getAllUpsertHistory
    intent: List upsert history records
    question: What changes have been made to a chatflow over time?
  - id: patchDeleteUpsertHistory
    intent: Delete upsert history records
    question: How do I remove old upsert history entries?
  phrasing_ops: 2
  slug: flowise-upsert-history-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The variables API from Flowise — 2 operation(s) for variables.
  name: Flowise Variables API
  phrasing_intents:
  - id: createVariable
    intent: Create a variable
    question: How do I add a new variable to store a value?
  - id: getAllVariables
    intent: List all variables
    question: What variables are defined in my Flowise instance?
  - id: updateVariable
    intent: Update a variable by ID
    question: How do I change the value of an existing variable?
  - id: deleteVariable
    intent: Delete a variable by ID
    question: How do I remove a variable I no longer need?
  phrasing_ops: 4
  slug: flowise-variables-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: The vector API from Flowise — 1 operation(s) for vector.
  name: Flowise Vector API
  phrasing_intents:
  - id: vectorUpsert
    intent: Upsert vector embeddings into a chatflow
    question: How do I add document embeddings to a chatflow?
  phrasing_ops: 1
  slug: flowise-vector-api
artifact_total: 49
collections:
- collection_type: open
  name: Flowise APIs assistants API
  slug: open-flowise-assistants-api
- collection_type: open
  name: Flowise APIs assistants attachments API
  slug: open-flowise-attachments-api
- collection_type: open
  name: Flowise APIs assistants chatflows API
  slug: open-flowise-chatflows-api
- collection_type: open
  name: Flowise APIs assistants chatmessage API
  slug: open-flowise-chatmessage-api
- collection_type: open
  name: Flowise APIs assistants document-store API
  slug: open-flowise-document-store-api
- collection_type: open
  name: Flowise APIs assistants feedback API
  slug: open-flowise-feedback-api
- collection_type: open
  name: Flowise APIs assistants leads API
  slug: open-flowise-leads-api
- collection_type: open
  name: Flowise APIs assistants ping API
  slug: open-flowise-ping-api
- collection_type: open
  name: Flowise APIs assistants prediction API
  slug: open-flowise-prediction-api
- collection_type: open
  name: Flowise APIs assistants tools API
  slug: open-flowise-tools-api
- collection_type: open
  name: Flowise APIs assistants upsert-history API
  slug: open-flowise-upsert-history-api
- collection_type: open
  name: Flowise APIs assistants variables API
  slug: open-flowise-variables-api
- collection_type: open
  name: Flowise APIs assistants vector API
  slug: open-flowise-vector-api
- collection_type: open
  name: Flowise APIs
  slug: open-flowise
common:
- group: other
  href: https://artifacts.apis.io/flowise/capabilities/flowise-capability-edges.yml
  title: Flowise Business Capability Map
  type: CapabilityMap
  url: capabilities/flowise-capability-edges.yml
- group: other
  title: Workday
  type: ParentCompany
  url: https://apis.io/providers/workday/
- group: agent
  href: https://artifacts.apis.io/flowise/agentic-access/flowise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flowise/security/flowise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flowise/authentication/flowise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowise-authentication.yml
- group: company
  title: Website
  type: Website
  url: https://flowiseai.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.flowiseai.com/
- group: build
  title: GitHub
  type: GitHub
  url: https://github.com/FlowiseAI/Flowise
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/FlowiseAI
- group: commercial
  title: Pricing
  type: Pricing
  url: https://flowiseai.com/pricing
- group: start
  title: SignUp
  type: Signup
  url: https://flowiseai.com/
- group: commercial
  title: License
  type: License
  url: https://github.com/FlowiseAI/Flowise/blob/main/LICENSE.md
- group: operate
  title: Discord
  type: Discord
  url: https://discord.gg/jbaHfsRVBW
- group: company
  title: X
  type: Twitter
  url: https://twitter.com/FlowiseAI
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@FlowiseAI
- group: other
  title: Marketplace
  type: Marketplace
  url: https://flowiseai.com/marketplace
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/FlowiseAI/FlowiseSDK
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/FlowiseAI/FlowisePy
- group: build
  title: Embed Widget
  type: SDKs
  url: https://github.com/FlowiseAI/FlowiseChatEmbed
- group: build
  title: React Embed Component
  type: SDKs
  url: https://github.com/FlowiseAI/FlowiseEmbedReact
- group: docs
  title: Docs Repository
  type: Documentation
  url: https://github.com/FlowiseAI/FlowiseDocs
- group: other
  title: Docker Image
  type: ContainerImage
  url: https://hub.docker.com/r/flowiseai/flowise
- group: build
  title: NPM Package
  type: Package
  url: https://www.npmjs.com/package/flowise
- group: commercial
  href: https://artifacts.apis.io/flowise/plans/flowise-plans-pricing.yml
  title: Pricing Plans
  type: Plans
  url: plans/flowise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flowise/rate-limits/flowise-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/flowise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flowise/finops/flowise-finops.yml
  title: FinOps
  type: FinOps
  url: finops/flowise-finops.yml
- group: commercial
  href: https://artifacts.apis.io/flowise/terms/flowise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flowise-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/flowise/data-license/flowise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flowise-data-license.yml
created: '2026-05-24'
description: Flowise is an open-source, low-code visual builder for LangChain-based LLM workflows and AI agents. Built on Node.js and TypeScript as a pnpm/Turbo monorepo, Flowise lets developers and non-developers compose chatflows, multi-agent agentflows, RAG pipelines, tools, and assistants on a drag-and-drop canvas, then expose them as REST APIs, embeddable chat widgets, or programmatic SDK calls. The project ships a self-hostable server, a React admin UI, a third-party node component library, an auto-generated Swagger UI, official TypeScript and Python SDKs, an embed widget, and a managed Flowise Cloud offering with metered prediction quotas. Flowise was acquired by Workday in 2025.
examples:
- key_count: 2
  name: Flowise Create Chatflow Example
  slug: flowise-create-chatflow-example
- key_count: 2
  name: Flowise Create Prediction Example
  slug: flowise-create-prediction-example
- key_count: 2
  name: Flowise Upsert Document Example
  slug: flowise-upsert-document-example
- key_count: 2
  name: Flowise Vector Upsert Example
  slug: flowise-vector-upsert-example
finops:
- has_sources: false
  method: generated
  name: Flowise Finops
  primary_unit: prediction
  service_category: API
  slug: flowise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flowise.png
json_schemas:
- name: Assistant
  property_count: 7
  slug: flowise-assistant
- name: ChatMessage
  property_count: 15
  slug: flowise-chat-message
- name: Chatflow
  property_count: 14
  slug: flowise-chatflow
- name: DocumentStore
  property_count: 11
  slug: flowise-document-store
- name: Prediction
  property_count: 12
  slug: flowise-prediction
- name: Tool
  property_count: 9
  slug: flowise-tool
- name: Variable
  property_count: 6
  slug: flowise-variable
json_structures:
- name: Flowise Chatflow Structure
  property_count: 0
  slug: flowise-chatflow-structure
- name: Flowise Prediction Structure
  property_count: 0
  slug: flowise-prediction-structure
jsonld:
- class_count: 29
  name: Flowise Context
  property_count: 1
  slug: flowise-context
layout: provider
modified: '2026-05-24'
name: Flowise
nav: Providers
network: true
overview: 'Flowise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Assistants API, Attachments API, Chatflows API, and 10 more. Tagged areas include Agents, Agent Workflows, Artificial Intelligence, LLM, and Low-Code.


  The Flowise catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Flowise''s developer surface includes authentication, documentation, GitHub presence, pricing, signup flow, YouTube channel, and 22 more developer resources.'
plans:
- name: Flowise Plans Pricing
  plan_count: 4
  slug: flowise-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Flowise Rate Limits
  slug: flowise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flowise — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: flowise-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Flowise API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: flowise-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 17.9
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 63.8
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/flowise/flowise-2026-06-20T181334.png
security:
- kind: authentication
  name: Flowise Authentication
  slug: flowise-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Flowise Domain Security
  slug: flowise-domain-security
  summary_line: DMARC
slug: flowise
tags:
- Agents
- Agent Workflows
- Artificial Intelligence
- LLM
- Low-Code
- Visual Builder
- LangChain
- RAG
- Chatbots
- Open Source
- Node.js
- TypeScript
website: https://flowiseai.com/
---
