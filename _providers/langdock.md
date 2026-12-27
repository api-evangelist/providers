---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Agent API from Langdock — 2 operation(s) for agent.
  name: Langdock Agent API
  phrasing_intents:
  - id: postAgentV1ChatCompletions
    intent: Chat with an agent
    question: How do I send a chat message to an agent and get a response?
  - id: getAgentV1Models
    intent: List models available to agents
    question: Which models can I use with the agent?
  phrasing_ops: 2
  slug: langdock-agent-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Agent Build API from Langdock — 4 operation(s) for agent build.
  name: Langdock Agent Build API
  phrasing_intents:
  - id: createAgentV2
    intent: Create an agent or assistant
    question: How do I create a new agent with a system prompt and model?
  - id: updateAgentV2
    intent: Update an existing agent's draft
    question: How do I change the system prompt on an agent I already created?
  - id: publishAgentV2
    intent: Publish an agent's draft as a new version
    question: How do I publish my agent's draft so it goes live?
  - id: getAgentV2
    intent: Get an agent's current settings
    question: What model and actions is my agent currently using?
  phrasing_ops: 4
  slug: langdock-agent-build-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Attachments API from Langdock — 2 operation(s) for attachments.
  name: Langdock Attachments API
  phrasing_intents:
  - id: uploadAttachment
    intent: Upload a file for Agent conversations
    question: How do I upload a file so Agents can reference it in conversations?
  - id: deleteAttachment
    intent: Delete an attachment
    question: How do I remove an attachment I uploaded?
  phrasing_ops: 2
  slug: langdock-attachments-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Audit Logs API from Langdock — 1 operation(s) for audit logs.
  name: Langdock Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List audit log entries
    question: Who changed what in my workspace recently?
  phrasing_ops: 1
  slug: langdock-audit-logs-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Embeddings API from Langdock — 1 operation(s) for embeddings.
  name: Langdock Embeddings API
  phrasing_intents:
  - id: postOpenaiByRegionV1Embeddings
    intent: Create embeddings for text
    question: How do I get vector embeddings for a sentence or list of sentences?
  phrasing_ops: 1
  slug: langdock-embeddings-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The fim API from Langdock — 1 operation(s) for fim.
  name: Langdock Fim API
  phrasing_intents:
  - id: fim_completion_v1_fim_completions_post
    intent: Complete a prompt with a model
    question: How do I get a model to finish a code prompt in a region?
  phrasing_ops: 1
  slug: langdock-fim-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Google API from Langdock — 1 operation(s) for google.
  name: Langdock Google API
  phrasing_intents:
  - id: google_generate_content_post
    intent: Generate content with Gemini
    question: How do I send a prompt to Gemini and get a generated response?
  phrasing_ops: 1
  slug: langdock-google-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Knowledge API from Langdock — 4 operation(s) for knowledge.
  name: Langdock Knowledge API
  phrasing_intents:
  - id: getKnowledge
    intent: List my knowledge bases
    question: Which knowledge bases can my API key access?
  - id: postKnowledgeByFolderIdAccess
    intent: Grant someone access to a knowledge base
    question: How do I share a knowledge base with a teammate?
  - id: patchKnowledgeByFolderIdAccess
    intent: Change someone's access to a knowledge base
    question: Can I change a teammate's role on a knowledge base?
  - id: deleteKnowledgeByFolderIdAccess
    intent: Revoke someone's access to a knowledge base
    question: How do I stop a teammate from seeing a knowledge base?
  - id: patchKnowledgeByFolderIdFolder
    intent: Rename or redescribe a knowledge base
    question: How do I rename a knowledge base?
  - id: postKnowledgeSearch
    intent: Search my knowledge bases
    question: How do I search all files in knowledge bases I can access?
  - id: postKnowledgeByFolderId
    intent: Upload a file to a knowledge base
    question: How do I add a PDF to a knowledge base?
  - id: patchKnowledgeByFolderId
    intent: Replace a file in a knowledge base
    question: How do I replace an outdated file in a knowledge base?
  phrasing_ops: 10
  slug: langdock-knowledge-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Messages API from Langdock — 1 operation(s) for messages.
  name: Langdock Messages API
  phrasing_intents:
  - id: messages_post
    intent: Send a message to Claude and get a reply
    question: How do I send a text or image message to Claude and get a reply?
  phrasing_ops: 1
  slug: langdock-messages-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Skills API from Langdock — 3 operation(s) for skills.
  name: Langdock Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills in my workspace
    question: Which skills are available in my workspace?
  - id: createSkill
    intent: Create a skill
    question: How do I create a new skill with instructions?
  - id: getSkill
    intent: Get a skill by ID
    question: How do I look up a skill's instructions and metadata by its ID?
  - id: updateSkill
    intent: Update a skill
    question: How do I change the instructions of an existing skill?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I permanently delete a skill?
  - id: getSkillFile
    intent: Get a file stored in a skill
    question: How do I read a file that was stored inside a skill?
  - id: importSkill
    intent: Import a skill from a file
    question: How do I import a skill from a SKILL.md or zip file?
  phrasing_ops: 7
  slug: langdock-skills-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Usage Export API from Langdock — 5 operation(s) for usage export.
  name: Langdock Usage Export API
  phrasing_intents:
  - id: postExportAgents
    intent: Export agent usage data
    question: How much did each agent in my workspace use over a date range?
  - id: postExportUsers
    intent: Export user usage data
    question: How much did each user in my workspace use, subject to privacy?
  - id: postExportProjects
    intent: Export project usage data
    question: How much usage did each project in my workspace generate?
  - id: postExportModels
    intent: Export model usage data
    question: Which AI models did my workspace use, and how much?
  - id: postExportWorkflows
    intent: Export workflow usage data
    question: How much did each workflow cost and run, and how close are they to their monthly cap?
  - id: postExportApiKeys
    intent: Export API key usage data
    question: How much did each API key in my workspace use?
  phrasing_ops: 6
  slug: langdock-usage-export-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The User Management API from Langdock — 2 operation(s) for user management.
  name: Langdock User Management API
  phrasing_intents:
  - id: postUserManagementV1Invite
    intent: Invite users to the workspace
    question: How do I invite several people to my Langdock workspace by email?
  - id: postUserManagementV1DeactivateUser
    intent: Remove a user from the workspace
    question: How do I remove someone from the workspace but keep their data?
  - id: postUserManagementV1UpdateUserRole
    intent: Change a member's workspace role
    question: How do I make someone an admin or editor in the workspace?
  phrasing_ops: 3
  slug: langdock-user-management-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Images API from Langdock — 1 operation(s) for images.
  name: Langdock Images API
  phrasing_intents:
  - id: createImage
    intent: Generate a standard-resolution image from a prompt
    question: How do I generate a single image from a text description?
  phrasing_ops: 1
  slug: langdock-images-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Prompts API from Langdock — 4 operation(s) for prompts.
  name: Langdock Prompts API
  phrasing_intents:
  - id: listPrompts
    intent: List prompts in my workspace
    question: Which prompts do I have access to in my workspace?
  - id: createPrompt
    intent: Create a prompt
    question: How do I save a new prompt in my workspace?
  - id: getPrompt
    intent: Get a prompt
    question: What is the content of a specific prompt?
  - id: updatePrompt
    intent: Update a prompt
    question: Can I rename an existing prompt?
  - id: deletePrompt
    intent: Delete a prompt
    question: How do I permanently delete a prompt?
  - id: listPromptFolders
    intent: List prompt folders
    question: What prompt folders exist in my workspace?
  - id: createPromptFolder
    intent: Create a prompt folder
    question: How do I organize prompts into folders?
  - id: getPromptFolder
    intent: Get a prompt folder
    question: Can I look up one prompt folder by its ID?
  phrasing_ops: 10
  slug: langdock-prompts-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Responses API from Langdock — 1 operation(s) for responses.
  name: Langdock Responses API
  phrasing_intents:
  - id: createResponse
    intent: Generate a stateless OpenAI-compatible response
    question: How do I get a model to generate text in a region without storing the response?
  phrasing_ops: 1
  slug: langdock-responses-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Scheduled Tasks API from Langdock — 5 operation(s) for scheduled tasks.
  name: Langdock Scheduled Tasks API
  phrasing_intents:
  - id: listScheduledTasks
    intent: List my scheduled tasks
    question: Which scheduled tasks have I created in Langdock?
  - id: createScheduledTask
    intent: Schedule a recurring task
    question: How do I schedule a prompt to run every day at a set time?
  - id: getScheduledTask
    intent: Get a scheduled task
    question: How many times has a scheduled task run?
  - id: updateScheduledTask
    intent: Change a scheduled task's schedule
    question: Can I change the frequency of a scheduled task?
  - id: deleteScheduledTask
    intent: Delete a scheduled task
    question: How do I permanently remove a scheduled task?
  - id: pauseScheduledTask
    intent: Pause a scheduled task
    question: How do I stop a scheduled task from running without deleting it?
  - id: resumeScheduledTask
    intent: Resume a paused scheduled task
    question: How do I restart a scheduled task I paused?
  - id: runScheduledTask
    intent: Run a scheduled task now
    question: Can I trigger a scheduled task immediately instead of waiting for its schedule?
  phrasing_ops: 8
  slug: langdock-scheduled-tasks-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Workflow Run Export API from Langdock — 1 operation(s) for workflow run export.
  name: Langdock Workflow Run Export API
  phrasing_intents:
  - id: exportWorkflowRunData
    intent: Export workflow run data for a date range
    question: Can I export the run data of a workflow for a date range?
  phrasing_ops: 1
  slug: langdock-workflow-run-export-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Workflows API from Langdock — 7 operation(s) for workflows.
  name: Langdock Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List my workflows
    question: Which workflows do I own?
  - id: createWorkflow
    intent: Create a workflow draft
    question: How do I create a new workflow?
  - id: getWorkflow
    intent: Get a workflow's draft and version history
    question: What does a workflow's draft graph look like?
  - id: updateWorkflow
    intent: Update a workflow's draft or metadata
    question: How do I rename a workflow?
  - id: publishWorkflow
    intent: Publish a workflow's draft
    question: How do I publish my workflow's draft as a new version?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I permanently delete a workflow?
  - id: listWorkflowRuns
    intent: List a workflow's runs
    question: Which runs have happened on a workflow?
  phrasing_ops: 7
  slug: langdock-workflows-api
- baseURL: https://api.langdock.com
  baseurl_source: declared
  description: The Chat Completions API from Langdock — 1 operation(s) for chat completions.
  name: Langdock Chat Completions API
  phrasing_intents:
  - id: postOpenaiByRegionV1ChatCompletions
    intent: Send a chat message to a model
    question: How do I send a chat conversation to a model in a specific region?
  phrasing_ops: 1
  slug: langdock-chat-completions-api
artifact_total: 64
asyncapis:
- description: ''
  name: Langdock Webhooks
  slug: langdock-webhooks
collections:
- collection_type: postman
  name: Langdock Agent API
  slug: postman-langdock-agent-api
- collection_type: postman
  name: Langdock Agent Agent Build API
  slug: postman-langdock-agent-build-api
- collection_type: postman
  name: Langdock Agent Assistant API
  slug: postman-langdock-assistant-api
- collection_type: postman
  name: Langdock Agent Assistant Build API
  slug: postman-langdock-assistant-build-api
- collection_type: postman
  name: Langdock Agent Attachments API
  slug: postman-langdock-attachments-api
- collection_type: postman
  name: Langdock Agent Audit Logs API
  slug: postman-langdock-audit-logs-api
- collection_type: postman
  name: Langdock Agent Chat API
  slug: postman-langdock-chat-api
- collection_type: postman
  name: Langdock Agent Embeddings API
  slug: postman-langdock-embeddings-api
- collection_type: postman
  name: Langdock Agent fim API
  slug: postman-langdock-fim-api
- collection_type: postman
  name: Langdock Agent Google API
  slug: postman-langdock-google-api
- collection_type: postman
  name: Langdock Agent Knowledge API
  slug: postman-langdock-knowledge-api
- collection_type: postman
  name: Langdock Agent Messages API
  slug: postman-langdock-messages-api
- collection_type: postman
  name: Langdock Agent Skills API
  slug: postman-langdock-skills-api
- collection_type: postman
  name: Langdock Agent Usage Export API
  slug: postman-langdock-usage-export-api
- collection_type: postman
  name: Langdock Agent User Management API
  slug: postman-langdock-user-management-api
- collection_type: open
  name: Langdock Agent API
  slug: open-langdock-agent-api
- collection_type: open
  name: Langdock Agent Agent Build API
  slug: open-langdock-agent-build-api
- collection_type: open
  name: Langdock Agent Assistant API
  slug: open-langdock-assistant-api
- collection_type: open
  name: Langdock Agent Assistant Build API
  slug: open-langdock-assistant-build-api
- collection_type: open
  name: Langdock Agent Attachments API
  slug: open-langdock-attachments-api
- collection_type: open
  name: Langdock Agent Audit Logs API
  slug: open-langdock-audit-logs-api
- collection_type: open
  name: Langdock Agent Chat API
  slug: open-langdock-chat-api
- collection_type: open
  name: Langdock Agent Embeddings API
  slug: open-langdock-embeddings-api
- collection_type: open
  name: Langdock Agent fim API
  slug: open-langdock-fim-api
- collection_type: open
  name: Langdock Agent Google API
  slug: open-langdock-google-api
- collection_type: open
  name: Langdock Agent Knowledge API
  slug: open-langdock-knowledge-api
- collection_type: open
  name: Langdock Agent Messages API
  slug: open-langdock-messages-api
- collection_type: open
  name: Langdock Agent Skills API
  slug: open-langdock-skills-api
- collection_type: open
  name: Langdock Agent Usage Export API
  slug: open-langdock-usage-export-api
- collection_type: open
  name: Langdock Agent User Management API
  slug: open-langdock-user-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/langdock/plans/langdock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langdock-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/langdock/capabilities/langdock-capability-edges.yml
  title: Langdock Business Capability Map
  type: CapabilityMap
  url: capabilities/langdock-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/langdock/overlays/langdock-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/langdock-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/langdock/overview
- group: auth
  href: https://artifacts.apis.io/langdock/security/langdock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/langdock-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.langdock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.langdock.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.langdock.com/en/developer/overview/api-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.langdock.com/en/developer/overview/api-introduction
- group: learn
  title: ''
  type: Cookbook
  url: https://docs.langdock.com/en/developer/overview/cookbook
- group: company
  title: ''
  type: Website
  url: https://www.langdock.com/
- group: company
  title: ''
  type: Blog
  url: https://www.langdock.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.langdock.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Langdock
- group: commercial
  title: ''
  type: Pricing
  url: https://www.langdock.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.langdock.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.langdock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.langdock.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.langdock.com/
- group: operate
  href: https://artifacts.apis.io/langdock/changelog/langdock-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/langdock-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.langdock.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.langdock.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/langdock/security/langdock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/langdock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/langdock/security/langdock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langdock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langdock/authentication/langdock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langdock-authentication.yml
- group: agent
  href: https://artifacts.apis.io/langdock/mcp/langdock-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/langdock-mcp.yml
- group: agent
  href: https://artifacts.apis.io/langdock/llms/langdock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/langdock-llms.txt
- group: build
  href: https://artifacts.apis.io/langdock/packages/langdock-packages.yml
  title: ''
  type: Packages
  url: packages/langdock-packages.yml
- group: design
  href: https://artifacts.apis.io/langdock/conventions/langdock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/langdock-conventions.yml
- group: operate
  href: https://artifacts.apis.io/langdock/rate-limits/langdock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langdock-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/langdock/errors/langdock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/langdock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/langdock/lifecycle/langdock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/langdock-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/langdock/lifecycle/langdock-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/langdock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/langdock/conformance/langdock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/langdock-conformance.yml
- group: design
  href: https://artifacts.apis.io/langdock/data-model/langdock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/langdock-data-model.yml
- group: agent
  href: https://artifacts.apis.io/langdock/well-known/langdock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/langdock-well-known.yml
- group: design
  href: https://artifacts.apis.io/langdock/asyncapi/langdock-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/langdock-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/langdock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/langdock/terms/langdock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/langdock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/langdock/privacy/langdock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/langdock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/langdock/compliance/langdock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/langdock-compliance.yml
- group: other
  href: https://artifacts.apis.io/langdock/eligibility/langdock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/langdock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/langdock/ai-preferences/langdock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/langdock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/langdock/data-license/langdock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/langdock-data-license.yml
created: '2026-07-17'
description: Langdock is an enterprise AI platform — "The Platform for AI Adoption" — that lets organizations deploy model-agnostic AI across their workforce through Chat, Workflows, Agents, Skills, Integrations, and a public API. The platform is EU-hosted on Microsoft Azure with ISO 27001 and SOC 2 Type II certification and GDPR alignment, and supports multi-tenant SaaS, single-tenant SaaS, bring-your-own-cloud, and on-premise Kubernetes deployment. The Langdock API exposes provider-compatible completion and embedding endpoints for OpenAI, Anthropic, Google Gemini, and Mistral models across EU and US regions, alongside first-party Agents, Skills, Knowledge Folder, Integrations, Audit Logs, Usage Export, and User Management APIs, plus a hosted Model Context Protocol server that exposes workspace agents as MCP tools.
finops:
- has_sources: true
  method: derived
  name: Langdock Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: langdock-finops
  template: false
image: https://www.langdock.com/favicon.ico
layout: provider
mcp_servers:
- description: Langdock operates an official hosted Model Context Protocol server — the Langdock Agent MCP Server — that exposes the agents in a workspace as MCP tools to any MCP-compatible client. Authentication re
  name: Langdock MCP Server
  slug: langdock
modified: '2026-07-19'
name: Langdock
nav: Providers
network: true
overview: 'Langdock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agent API, Agent Build API, Attachments API, and 16 more. Tagged areas include Company, Artificial Intelligence, Enterprise AI, LLM, and Agents.


  The Langdock catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Langdock''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Langdock Plans Pricing
  plan_count: 18
  slug: langdock-plans-pricing
- name: Langdock Price Estimates
  plan_count: 0
  slug: langdock-price-estimates
random_paper: 35
rate_limits:
- limit_count: 2
  name: Langdock Rate Limits
  slug: langdock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Langdock API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 7
    warn: 12
  slug: langdock-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.85
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 21.5
    discoverability: 75.0
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 62.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/langdock/langdock-2026-07-25T224521.png
security:
- kind: authentication
  name: Langdock Authentication
  slug: langdock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Langdock Domain Security
  slug: langdock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Langdock Vulnerability Disclosure
  slug: langdock-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Langdock Trust Center
  slug: langdock-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
skill_count: 4
skills:
- name: Audit and usage reporting on a Langdock workspace
  slug: langdock-audit-and-usage-reporting
  url: https://artifacts.apis.io/langdock/skills/langdock-audit-and-usage-reporting.md
- name: Build and publish a Langdock agent
  slug: langdock-build-and-publish-agent
  url: https://artifacts.apis.io/langdock/skills/langdock-build-and-publish-agent.md
- name: Search and maintain Langdock knowledge bases
  slug: langdock-knowledge-search
  url: https://artifacts.apis.io/langdock/skills/langdock-knowledge-search.md
- name: Manage Langdock Skills
  slug: langdock-manage-skills
  url: https://artifacts.apis.io/langdock/skills/langdock-manage-skills.md
slug: langdock
tags:
- Company
- Artificial Intelligence
- Enterprise AI
- LLM
- Agents
- MCP
- Workflows
- Knowledge Management
- Germany
- Europe
website: https://www.langdock.com/
---
