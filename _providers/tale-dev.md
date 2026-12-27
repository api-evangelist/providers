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
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 5
  name: Tale Agentic Access
  operation_count: 143
  slug: tale-dev-agentic-access
  summary_line: 143 operations · 78 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Agents belonging to one project.
  name: Tale Agents API
  phrasing_intents:
  - id: listProjectAgents
    intent: List the agents in a project
    question: Which agents are set up in my project?
  - id: createProjectAgent
    intent: Create an agent in a project
    question: How do I add a new agent to a project?
  - id: getProjectAgent
    intent: Get a project agent's configuration
    question: What model, skills and connectors does a project agent use?
  - id: updateProjectAgent
    intent: Update a project agent
    question: How do I change an agent's model or skills?
  - id: deleteProjectAgent
    intent: Delete a project agent
    question: How do I remove an agent from a project?
  phrasing_ops: 5
  slug: tale-dev-agents-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: 'Versioned automations, their runs and triggers — list, read, install, bind, run, cancel and delete. Authoring (save, validate, test, deploy) is not on this surface: it lives on `POST /api/v1/mcp` (`sa'
  name: Tale Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List all organization automations
    question: Which automation definitions are installed in my organization?
  - id: getAutomation
    intent: Get one automation's version
    question: What inputs does a saved version of an automation expect?
  - id: deleteAutomation
    intent: Delete an automation
    question: How do I retire an automation and its trigger?
  - id: listAutomationVersions
    intent: List an automation's version history
    question: What versions has an automation had?
  - id: listProjectAutomations
    intent: List automations installed in a project
    question: Which automations are installed in a particular project?
  - id: unbindAutomationProject
    intent: Uninstall an automation from a project
    question: How do I uninstall an automation from a project?
  - id: bindAutomationProject
    intent: Install an automation in a project
    question: How do I install an automation into a project?
  - id: listAutomationRuns
    intent: List an automation's organization runs
    question: What runs have been started on an automation without a project?
  phrasing_ops: 16
  slug: tale-dev-automations-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: The warmed browser-session pool behind video-link ingestion.
  name: Tale Browser sessions API
  phrasing_intents:
  - id: listBrowserSessions
    intent: List warmed browser sessions
    question: Which warmed browser sessions are in my organization's pool?
  - id: importBrowserSession
    intent: Import a warmed browser session
    question: How do I add a warmed cookie jar to the browser session pool?
  - id: deleteBrowserSession
    intent: Revoke a browser session
    question: How do I remove a browser session from the pool?
  phrasing_ops: 3
  slug: tale-dev-browser-sessions-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Contact records.
  name: Tale Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which contacts have been updated most recently?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to Tale?
  - id: bulkCreateContacts
    intent: Create contacts in bulk
    question: Can I import many contacts in one call?
  - id: restoreContact
    intent: Restore a trashed contact
    question: How do I bring back a contact I deleted?
  - id: getContact
    intent: Get a contact
    question: What are the details of one contact?
  - id: patchContact
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: deleteContact
    intent: Delete a contact
    question: How do I delete a contact?
  phrasing_ops: 7
  slug: tale-dev-contacts-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Mirroring external conversations into Inbox — versioned snapshots, reply claims, delivery receipts and staged uploads.
  name: Tale Conversations API
  phrasing_intents:
  - id: getConversationSourceState
    intent: Read a source's conversation state
    question: What is the current source revision and contact status of a mirrored conversation?
  - id: synchronizeConversationSource
    intent: Apply a native Inbox snapshot
    question: How do I create an Inbox conversation linked to an existing contact?
  - id: assignConversationTeam
    intent: Queue a mirrored conversation to a team
    question: How do I route a conversation I mirrored to a team?
  - id: listConversations
    intent: List mirrored conversations
    question: Which conversations have I mirrored from a source?
  - id: listConversationDeliveries
    intent: Peek at the mirrored delivery queue
    question: What replies are queued for a source I mirrored?
  - id: retryConversationDelivery
    intent: Retry a dead-lettered message delivery
    question: How do I get a message that dead-lettered back into the processing queue?
  - id: claimConversationDeliveries
    intent: Poll queued mirrored replies
    question: How do I claim queued replies for a source I mirrored?
  - id: failConversationDelivery
    intent: Fail a conversation delivery with a reason
    question: How do I report that a delivered message was refused or interrupted?
  phrasing_ops: 11
  slug: tale-dev-conversations-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Documents in the knowledge base.
  name: Tale Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List knowledge-hub documents
    question: Which documents are in our knowledge hub?
  - id: createDocument
    intent: Create a knowledge-hub document
    question: How do I add a document to the knowledge hub?
  - id: getDocument
    intent: Get a knowledge-hub document
    question: What is the title and indexing state of a document?
  - id: updateDocument
    intent: Update a knowledge-hub document
    question: How do I rename a knowledge-hub document?
  - id: deleteDocument
    intent: Delete a knowledge-hub document
    question: How do I permanently delete a knowledge-hub document?
  - id: retryDocumentIndexing
    intent: Re-queue a document for RAG indexing
    question: How do I re-queue a document that failed to index?
  - id: downloadDocument
    intent: Download a Knowledge Hub document
    question: Can I download the full file behind a Knowledge Hub document?
  phrasing_ops: 7
  slug: tale-dev-documents-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Knowledge entries and semantic search.
  name: Tale Knowledge API
  phrasing_intents:
  - id: listKnowledgeEntries
    intent: List knowledge entries
    question: How do I list the knowledge entries in my organization?
  - id: createKnowledgeEntry
    intent: Add a knowledge entry
    question: How do I add a fact to the knowledge base?
  - id: getKnowledgeEntry
    intent: Get a knowledge entry
    question: How do I read one knowledge entry by ID?
  - id: updateKnowledgeEntry
    intent: Supersede a knowledge entry
    question: How do I correct a fact in the knowledge base?
  - id: deleteKnowledgeEntry
    intent: Delete a knowledge entry
    question: How do I retire a topic by deleting its active knowledge entry?
  - id: listKnowledgeEntryVersions
    intent: List a knowledge entry's versions
    question: How do I see the full version history of a knowledge entry?
  - id: searchKnowledge
    intent: Search the knowledge base and websites
    question: How do I search the knowledge base and my organization's websites?
  - id: searchProjectKnowledge
    intent: Search a project's indexed files
    question: How do I search only the files attached to a project?
  phrasing_ops: 8
  slug: tale-dev-knowledge-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: The platform MCP endpoint (JSON-RPC over HTTP).
  name: Tale MCP API
  phrasing_intents:
  - id: mcp
    intent: Send an MCP JSON-RPC request
    question: How do I call the Tale platform's MCP endpoint over HTTP?
  phrasing_ops: 1
  slug: tale-dev-mcp-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: The organization’s approved models over two vendor wires — OpenAI Chat Completions under `/api/v1/openai` and Anthropic Messages under `/api/v1/anthropic` — for the OpenAI and Anthropic SDKs, opencode
  name: Tale Model endpoints API
  phrasing_intents:
  - id: createOpenAiChatCompletion
    intent: Send a chat completion to an OpenAI-compatible model
    question: Can I send a chat request to the model provider through a compatible endpoint?
  - id: listOpenAiModels
    intent: List OpenAI-compatible models available to a key
    question: Which OpenAI-compatible models can my API key call?
  - id: createAnthropicMessage
    intent: Send a message to an Anthropic model
    question: How do I send a message to an Anthropic model through the platform?
  phrasing_ops: 3
  slug: tale-dev-model-endpoints-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Read-only, recipient-scoped notification exports for connected applications.
  name: Tale Notifications API
  phrasing_intents:
  - id: listNotificationsForSync
    intent: Mirror a member's notifications for sync
    question: How do I mirror a member's personal notifications for one-way sync?
  phrasing_ops: 1
  slug: tale-dev-notifications-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: The key holder and the organizations it may act in — where a multi-organization client learns the slug to send.
  name: Tale Organization API
  phrasing_intents:
  - id: getMe
    intent: Who does this API key act as?
    question: Which organization and capabilities does my API key belong to?
  - id: listTeams
    intent: List the organization's teams
    question: Which teams exist in my organization?
  phrasing_ops: 2
  slug: tale-dev-organization-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Product catalog entries.
  name: Tale Products API
  phrasing_intents:
  - id: listProducts
    intent: List products in the catalog
    question: Which products are in my Tale catalog?
  - id: createProduct
    intent: Add a product to the catalog
    question: How do I add a new product to the catalog?
  - id: getProduct
    intent: Get a product by id
    question: What are the details of one product?
  - id: updateProduct
    intent: Update a product's fields
    question: Can I change a product's price or stock?
  - id: deleteProduct
    intent: Delete a product permanently
    question: How do I remove a product from the catalog?
  phrasing_ops: 5
  slug: tale-dev-products-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Projects, their folders, and their files — the machine door for external systems that mirror client work into the platform. Multi-org keys must send X-Organization-Slug on every call.
  name: Tale Projects API
  phrasing_intents:
  - id: listProjects
    intent: List or look up projects
    question: How do I find a project by its external item id?
  - id: createProject
    intent: Create a project
    question: How do I create a project with a custom external item id?
  - id: getProject
    intent: Get a project
    question: What are the details of a project?
  - id: setProjectArchived
    intent: Archive or restore a project
    question: How do I archive a project?
  - id: deleteProject
    intent: Delete a project
    question: How do I permanently delete a project?
  - id: listProjectFolders
    intent: List a project's folders
    question: What folders are in a project?
  - id: getOrCreateProjectFolder
    intent: Get or create a folder in a project
    question: How do I create a folder in a project?
  - id: getProjectFolder
    intent: Get a project folder
    question: What is the parent of a folder in a project?
  phrasing_ops: 16
  slug: tale-dev-projects-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Durable automation runs.
  name: Tale Runs API
  phrasing_intents:
  - id: listRuns
    intent: List organization runs
    question: Which runs has my API key seen across the organization?
  - id: listProjectRuns
    intent: List a project's runs
    question: What runs belong to a particular project?
  - id: getRun
    intent: Read an organization run
    question: How do I read a run that has no project?
  - id: deleteRun
    intent: Delete an organization run
    question: How do I delete a finished run that has no project?
  - id: getRunAsk
    intent: Read what an organization run is waiting on
    question: What question is an organization run waiting on?
  - id: answerRunAsk
    intent: Answer an organization run's pending question
    question: How do I answer the question a run is waiting on?
  - id: requestLegacyRunStop
    intent: Request stopping a quarantined legacy run
    question: How do I stop a legacy run that is quarantined?
  - id: cancelRun
    intent: Stop an organization run at its next node
    question: How do I stop an organization run before it finishes?
  phrasing_ops: 14
  slug: tale-dev-runs-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: The organization’s skills.
  name: Tale Skills API
  phrasing_intents:
  - id: listSkills
    intent: List all skills
    question: Which skills can I see in Tale?
  - id: getSkill
    intent: Get a skill bundle
    question: What does a skill bundle contain?
  - id: saveSkill
    intent: Create or update a skill
    question: How do I create a new skill bundle?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I delete a skill bundle?
  - id: downloadSkillFile
    intent: Download a skill file
    question: How do I download one file from a skill bundle?
  phrasing_ops: 5
  slug: tale-dev-skills-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Tasks on the project boards — the machine door for external workers that materialize items as tasks, start their workflows, and report back. Multi-org keys must send X-Organization-Slug on every call.
  name: Tale Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task from an external item
    question: How do I create a task in a Tale project from an external issue tracker item?
  - id: getTask
    intent: Read a project task
    question: What title and description does a task have in a Tale project?
  - id: setTaskArchived
    intent: Archive or restore a project task
    question: How do I archive a task in a Tale project?
  - id: getTaskStatus
    intent: Get a task's lifecycle and source status
    question: What is the current status and archival state of a task?
  - id: projectExternalTaskStatus
    intent: Project a custom source lifecycle on a task
    question: How do I mirror a custom source's lifecycle status on a Tale task?
  - id: listTaskComments
    intent: List a task's discussion comments
    question: What comments have been posted on a project task?
  - id: addTaskComment
    intent: Comment on a project task
    question: How do I comment on a task in a Tale project?
  - id: startTaskWorkflow
    intent: Start a workflow on a task
    question: How do I start a deployed workflow on a task?
  phrasing_ops: 10
  slug: tale-dev-tasks-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Chat threads of the key holder.
  name: Tale Threads API
  phrasing_intents:
  - id: listChatModels
    intent: List the chat models available to me
    question: Which AI models can I use for chat in my Tale organization?
  - id: listThreads
    intent: List my personal chat threads
    question: What personal chats have I started outside a project?
  - id: createThread
    intent: Start a personal chat with the assistant
    question: How do I open a new chat with the built-in assistant?
  - id: getThread
    intent: Read a personal chat thread
    question: What is in one of my personal chats?
  - id: updateThread
    intent: Archive, restore or rename a personal chat
    question: Can I archive a personal chat without deleting it?
  - id: deleteThread
    intent: Delete a personal chat thread
    question: How do I delete a personal chat I no longer need?
  - id: listMessages
    intent: Read the messages in a personal chat
    question: What did we say in one of my personal chats?
  - id: postMessage
    intent: Send a message to a personal chat
    question: How do I ask the assistant a question in a personal chat?
  phrasing_ops: 21
  slug: tale-dev-threads-api
- baseURL: https://your-host.example.com/api/v1
  baseurl_source: declared
  description: Crawled website sources.
  name: Tale Websites API
  phrasing_intents:
  - id: listWebsites
    intent: List websites registered for crawling
    question: Which websites have I registered for crawling?
  - id: createWebsite
    intent: Register a website for crawling
    question: How do I get a new website crawled?
  - id: getWebsite
    intent: Get a registered website's crawl status
    question: What is the crawl status of one of my websites?
  - id: updateWebsite
    intent: Change a website's scan interval or details
    question: Can I change how often a website is scanned?
  - id: deleteWebsite
    intent: Deregister a website
    question: How do I stop crawling a website and remove it?
  - id: listWebsitePages
    intent: List the crawled pages of a website
    question: What pages has the crawler fetched from my website?
  - id: syncWebsite
    intent: Trigger a per-site corpus → row status sync
    question: Can I force a website's corpus status to sync with the row now?
  - id: searchWebsite
    intent: Search a website's crawled content
    question: How do I search the content a website has been crawled?
  phrasing_ops: 8
  slug: tale-dev-websites-api
artifact_total: 71
common:
- group: other
  href: https://artifacts.apis.io/tale-dev/capabilities/tale-dev-capability-edges.yml
  title: Tale Business Capability Map
  type: CapabilityMap
  url: capabilities/tale-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tale-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tale-dev/agentic-access/tale-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tale-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tale-dev/rate-limits/tale-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tale-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tale-dev/plans/tale-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tale-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/rules/tale-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tale-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/json-ld/tale-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tale-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tale-dev/vocabulary/tale-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tale-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/data-model/tale-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tale-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/conventions/tale-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tale-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/conventions/tale-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tale-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/errors/tale-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tale-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tale-dev/conformance/tale-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tale-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tale-dev/llms/tale-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tale-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/tale-dev/mcp/tale-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tale-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tale-dev/mcp/tale-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tale-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/tale-dev/hosts/tale-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tale-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tale-dev/vendors/tale-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tale-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tale-dev/authentication/tale-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tale-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tale-dev/security/tale-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tale-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tale.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tale.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tale.dev/develop/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tale.dev/get-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://tale.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://tale.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tale.dev/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tale.dev/legal/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tale-project
- group: design
  title: ''
  type: Webhooks
  url: https://docs.tale.dev/develop/webhooks
- group: commercial
  href: https://artifacts.apis.io/tale-dev/terms/tale-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tale-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tale-dev/privacy/tale-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tale-dev-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/tale-dev/ai-preferences/tale-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tale-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tale-dev/data-license/tale-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tale-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tale-project/tale
created: '2026-10-09'
description: Tale is an open-source (MIT) AI platform from Ruler GmbH (Spiez, Switzerland) for knowledge, chat, agents, skills and automations, self-hosted or run as Tale Enterprise in CH/EU clouds. Each deployment exposes the Tale Platform API (REST under /api/v1 with Bearer organization API keys), an MCP endpoint at /api/v1/mcp with 22 documented tools, webhook triggers and OpenAI/Anthropic-compatible model endpoints.
finops:
- has_sources: true
  method: derived
  name: Tale Finops
  primary_unit: seat
  service_category: ''
  slug: tale-dev-finops
  template: false
image: https://tale.dev/og.png
json_schemas:
- name: Actor
  property_count: 2
  slug: tale-dev-actor
- name: BrowserSessionImport
  property_count: 7
  slug: tale-dev-browser-session-import
- name: BrowserSession
  property_count: 8
  slug: tale-dev-browser-session
- name: BulkCreateResult
  property_count: 4
  slug: tale-dev-bulk-create-result
- name: ContactInput
  property_count: 10
  slug: tale-dev-contact-input
- name: ContactPatch
  property_count: 11
  slug: tale-dev-contact-patch
- name: Contact
  property_count: 15
  slug: tale-dev-contact
- name: ConversationDelivery
  property_count: 12
  slug: tale-dev-conversation-delivery
- name: ConversationMirror
  property_count: 10
  slug: tale-dev-conversation-mirror
- name: Document
  property_count: 16
  slug: tale-dev-document
- name: ExternalStatusWorkflow
  property_count: 1
  slug: tale-dev-external-status-workflow
- name: KnowledgeEntryCreated
  property_count: 2
  slug: tale-dev-knowledge-entry-created
- name: KnowledgeEntry
  property_count: 10
  slug: tale-dev-knowledge-entry
- name: KnowledgeSearchResult
  property_count: 2
  slug: tale-dev-knowledge-search-result
- name: Me
  property_count: 5
  slug: tale-dev-me
- name: Message
  property_count: 13
  slug: tale-dev-message
- name: ProductInput
  property_count: 11
  slug: tale-dev-product-input
- name: ProductPatch
  property_count: 12
  slug: tale-dev-product-patch
- name: Product
  property_count: 16
  slug: tale-dev-product
- name: ProjectAgentInput
  property_count: 9
  slug: tale-dev-project-agent-input
- name: ProjectAgent
  property_count: 17
  slug: tale-dev-project-agent
- name: ProjectAgentUpdate
  property_count: 10
  slug: tale-dev-project-agent-update
- name: ProjectFile
  property_count: 7
  slug: tale-dev-project-file
- name: ProjectFolderResult
  property_count: 2
  slug: tale-dev-project-folder-result
- name: ProjectFolder
  property_count: 3
  slug: tale-dev-project-folder
- name: Project
  property_count: 9
  slug: tale-dev-project
- name: ProjectUploadHandoff
  property_count: 6
  slug: tale-dev-project-upload-handoff
- name: RetryIndexingResult
  property_count: 2
  slug: tale-dev-retry-indexing-result
- name: RunProjection
  property_count: 25
  slug: tale-dev-run-projection
- name: Run
  property_count: 25
  slug: tale-dev-run
- name: RunSummary
  property_count: 23
  slug: tale-dev-run-summary
- name: Skill
  property_count: 17
  slug: tale-dev-skill
- name: SkillSummary
  property_count: 15
  slug: tale-dev-skill-summary
- name: TaskReview
  property_count: 11
  slug: tale-dev-task-review
- name: Task
  property_count: 17
  slug: tale-dev-task
- name: TaskStatusSnapshot
  property_count: 7
  slug: tale-dev-task-status-snapshot
- name: TaskUpsertResult
  property_count: 3
  slug: tale-dev-task-upsert-result
- name: WebsiteInput
  property_count: 5
  slug: tale-dev-website-input
- name: WebsitePageList
  property_count: 6
  slug: tale-dev-website-page-list
- name: WebsitePatch
  property_count: 4
  slug: tale-dev-website-patch
- name: Website
  property_count: 15
  slug: tale-dev-website
- name: WebsiteSearchResults
  property_count: 2
  slug: tale-dev-website-search-results
jsonld:
- class_count: 68
  name: Tale Dev Context
  property_count: 260
  slug: tale-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at your-host.example.com requiring an API key; 22 tools listed.
  name: Tale Platform MCP Endpoint
  slug: tale-platform-mcp-endpoint
modified: '2026-10-09'
name: Tale
nav: Providers
network: true
overview: 'Tale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agents API, Automations API, Browser sessions API, and 15 more. Tagged areas include Company, Artificial Intelligence, Agents, Automation, and Knowledge Management.


  The Tale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tale''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, and 29 more developer resources.'
plans:
- name: Tale Plans Pricing
  plan_count: 2
  slug: tale-dev-plans-pricing
- name: Tale Price Estimates
  plan_count: 0
  slug: tale-dev-price-estimates
random_paper: 26
rate_limits:
- limit_count: 6
  name: Tale Rate Limits
  slug: tale-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Tale API Rules
  rule_count: 19
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 2
  slug: tale-dev-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.09
  coverage:
    artifact_dirs: 35
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.2
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 54.8
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/tale-dev/tale-dev-2026-10-11T130636.png
security:
- kind: authentication
  name: Tale Authentication
  slug: tale-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tale Domain Security
  slug: tale-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tale-run-automation
  slug: tale-dev-run-automation
  url: https://artifacts.apis.io/tale-dev/skills/tale-dev-run-automation.md
slug: tale-dev
tags:
- Company
- Artificial Intelligence
- Agents
- Automation
- Knowledge Management
- MCP
- Open Source
- Self-Hosted
website: https://tale.dev
---
