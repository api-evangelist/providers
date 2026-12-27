---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Beam AI Agentic Access
  operation_count: 48
  slug: beam-ai-agentic-access
  summary_line: 48 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Context Files API from Beam AI — 3 operation(s) for agent context files.
  name: Beam AI Agent Context Files API
  phrasing_intents:
  - id: AgentContextFilesController_uploadFile
    intent: Upload a file to an agent's context
    question: How do I give an agent a file to read when it runs?
  - id: AgentContextFilesController_getFileDownloadLink
    intent: Get a download link for an agent context file
    question: How do I download a file an agent has in its context?
  - id: AgentContextFilesController_deleteFile
    intent: Delete a file from an agent's context
    question: How do I remove a file from an agent's context?
  phrasing_ops: 3
  slug: beam-ai-agent-context-files-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Graph API from Beam AI — 12 operation(s) for agent graph.
  name: Beam AI Agent Graph API
  phrasing_intents:
  - id: AgentGraphController_addNode
    intent: Add a node to an agent graph
    question: How do I add a new step to an agent's workflow graph?
  - id: AgentGraphController_addEdge
    intent: Connect two nodes in an agent graph
    question: How do I connect two nodes in an agent workflow graph?
  - id: AgentGraphController_updateEdge
    intent: Update an edge in an agent workflow graph
    question: How do I change the condition on an edge in my agent's workflow graph?
  - id: AgentGraphController_testTool
    intent: Test a node in an agent graph
    question: How do I test a single node in an agent workflow graph?
  - id: AgentGraphController_updateNode
    intent: Update a node in an agent graph
    question: How do I change the configuration of an existing node in an agent graph?
  - id: AgentGraphController_getAgentGraphLite
    intent: Get an agent graph's nodes without config
    question: How do I get just the nodes of an agent graph without their configuration?
  - id: AgentGraphController_getNodeById
    intent: Get one node's details in an agent graph
    question: How do I see the tool configuration and input/output of one node?
  - id: AgentGraphController_updateNodeParams
    intent: Update a node's input and output parameters
    question: How do I change which inputs a node tool takes or which outputs it returns?
  phrasing_ops: 12
  slug: beam-ai-agent-graph-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Setup API from Beam AI — 6 operation(s) for agent setup.
  name: Beam AI Agent Setup API
  phrasing_intents:
  - id: AgentSetupController_session
    intent: Get an agent's setup session state
    question: What configuration and progress has an agent setup session reached?
  - id: BeamAgentController_processInformation
    intent: Process agent setup steps
    question: How do I generate Standard Operating Procedures for a new agent?
  - id: BeamAgentController_addIntroductionFeedback
    intent: Submit feedback on agent setup context
    question: Can I give feedback on the context suggested for a new agent?
  - id: BeamAgentController_addStepFeedback
    intent: Give feedback on a setup step
    question: Can I give feedback on one specific setup step?
  - id: BeamAgentController_uploadFiles
    intent: Upload context files during setup
    question: How do I upload documents or images to give context during agent setup?
  - id: BeamAgentController_uploadFile
    intent: Add context files to an existing agent
    question: Can I add documents or images to an agent that already exists?
  phrasing_ops: 6
  slug: beam-ai-agent-setup-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Skills API from Beam AI — 1 operation(s) for agent skills.
  name: Beam AI Agent Skills API
  phrasing_intents:
  - id: AgentSkillController_importSkill
    intent: Import a skill into an agent from a zip
    question: How do I add a skill to an agent by uploading a zip file?
  phrasing_ops: 1
  slug: beam-ai-agent-skills-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Task API from Beam AI — 12 operation(s) for agent task.
  name: Beam AI Agent Task API
  phrasing_intents:
  - id: AgentTaskController_getSseUpdates
    intent: Subscribe to real-time task updates
    question: How do I get live updates as an agent task runs?
  - id: AgentTaskController_createTaskSession
    intent: Create an agent task
    question: How do I queue a new task for an agent to execute?
  - id: AgentTaskController_allTasks
    intent: List agent tasks
    question: Which agent tasks have been run in my workspace?
  - id: AgentTaskController_agentAnalyticsDetail
    intent: Get agent task analytics
    question: What are the success rates and performance metrics for an agent's tasks?
  - id: AgentTaskController_submitUserInput
    intent: Submit user input to a task
    question: How do I give the agent user input it needs to continue a task?
  - id: AgentTaskController_submitUserRejection
    intent: Reject a task that needs consent
    question: How do I stop an agent task that requires user consent?
  - id: AgentTaskController_submitUserConsent
    intent: Approve a task that needs consent
    question: How do I approve an agent task that paused for user consent?
  - id: AgentTaskController_getLatestExecutions
    intent: Get recent task executions
    question: What were the most recent task executions in my workspace?
  phrasing_ops: 13
  slug: beam-ai-agent-task-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agent Views API from Beam AI — 4 operation(s) for agent views.
  name: Beam AI Agent Views API
  phrasing_intents:
  - id: AgentViewController_listViews
    intent: List agent views
    question: Which agent views exist in my workspace?
  - id: AgentViewController_getView
    intent: Get an agent view
    question: What is the definition of a particular agent view?
  - id: AgentViewController_listRecords
    intent: List records in an agent view
    question: How do I see the data records in an agent view?
  - id: AgentViewController_listLinkedRecords
    intent: List records linked to a record
    question: Which records are linked to a given record in a link column?
  phrasing_ops: 4
  slug: beam-ai-agent-views-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Agents API from Beam AI — 2 operation(s) for agents.
  name: Beam AI Agents API
  phrasing_intents:
  - id: AgentController_findMany
    intent: List agents in the workspace
    question: Which agents are available in my workspace?
  - id: AgentController_updateAgent
    intent: Update an agent
    question: How do I rename or change an agent's instructions?
  phrasing_ops: 2
  slug: beam-ai-agents-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Complete Agent Graph API from Beam AI — 2 operation(s) for complete agent graph.
  name: Beam AI Complete Agent Graph API
  phrasing_intents:
  - id: CompleteAgentGraphController_updateAgentGraph
    intent: Update an agent's draft graph
    question: How do I replace the draft graph of an existing agent?
  - id: CompleteAgentGraphController_createAgentGraph
    intent: Create an agent with a complete graph
    question: How do I create a new agent with its full graph and tool configurations?
  phrasing_ops: 2
  slug: beam-ai-complete-agent-graph-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Custom Tool API from Beam AI — 1 operation(s) for custom tool.
  name: Beam AI Custom Tool API
  phrasing_intents:
  - id: CustomToolController_fetchPreferredModels
    intent: List preferred models for a custom tool
    question: Which models does my custom tool prefer to use?
  phrasing_ops: 1
  slug: beam-ai-custom-tool-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The Tool API from Beam AI — 3 operation(s) for tool.
  name: Beam AI Tool API
  phrasing_intents:
  - id: ToolController_getActiveTools
    intent: List active tools in a workspace
    question: Which tools are currently active in my workspace?
  - id: ToolController_optimizeTool
    intent: Optimize a tool's performance
    question: How do I improve a tool's performance based on usage?
  - id: ToolController_getToolOptimizationStatus
    intent: Check a tool optimization's status
    question: Has my tool optimization finished?
  phrasing_ops: 3
  slug: beam-ai-tool-api
- baseURL: https://api.beamstudio.ai
  baseurl_source: declared
  description: The User API from Beam AI — 1 operation(s) for user.
  name: Beam AI User API
  phrasing_intents:
  - id: UserController_findCurrentUser
    intent: Get my own user profile
    question: Which workspaces do I belong to?
  phrasing_ops: 1
  slug: beam-ai-user-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/beam-ai/capabilities/beam-ai-capability-edges.yml
  title: Beam AI Business Capability Map
  type: CapabilityMap
  url: capabilities/beam-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beam-ai/agentic-access/beam-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beam-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/beam-ai/rules/beam-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/beam-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/beam-ai/json-ld/beam-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beam-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/beam-ai/vocabulary/beam-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beam-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beam-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beam-ai/data-model/beam-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beam-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/beam-ai/changelog/beam-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beam-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/beam-ai/authentication/beam-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beam-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/beam-ai/errors/beam-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beam-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beam-ai/conformance/beam-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beam-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beam-ai/llms/beam-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beam-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/beam-ai/a2a/beam-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/beam-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/beam-ai/well-known/beam-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beam-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/beam-ai/hosts/beam-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beam-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/beam-ai/vendors/beam-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beam-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://beam.ai/integrations/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beam.ai/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://beam.ai/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beam.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://beam.ai/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://beam.ai/resources/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beam.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/beam-ai/security/beam-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beam-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beam.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.beam.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beam.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.beam.ai/01-getting-started/welcome/welcome
- group: operate
  title: ''
  type: Support
  url: https://beam.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://beam.ai/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://beam.ai/roi-calculator
- group: commercial
  href: https://artifacts.apis.io/beam-ai/terms/beam-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beam-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beam-ai/privacy/beam-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beam-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beam-ai/eligibility/beam-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beam-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/beam-ai/data-license/beam-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beam-ai-data-license.yml
created: '2026-10-13'
description: Beam AI provides a leading platform for agentic automation and AI agents, enabling enterprises to create self‑learning AI agents that automate operations, reduce costs, and improve efficiency. Their solutions include AI‑driven workflows, integrations with databases and SaaS tools, and a suite of industry‑specific applications for finance, healthcare, and customer service. Beam AI serves Fortune 500 companies and scale‑ups, offering a no‑code interface, robust security, and customizable agents that can learn from SOPs and execute tasks autonomously.
image: https://framerusercontent.com/assets/K1wsaUBWV7twBiKRliuySFqiHE.png
json_schemas:
- name: AgentGraphCompleteDto
  property_count: 4
  slug: beam-ai-agent-graph-complete-dto
- name: AgentGraphNode
  property_count: 30
  slug: beam-ai-agent-graph-node
- name: AgentTaskWithUrlDto
  property_count: 25
  slug: beam-ai-agent-task-with-url-dto
- name: AgentToolConfigurationOutputParams
  property_count: 13
  slug: beam-ai-agent-tool-configuration-output-params
- name: CreateAgentGraphResponseDto
  property_count: 4
  slug: beam-ai-create-agent-graph-response-dto
- name: DownloadContextFileResponseDto
  property_count: 1
  slug: beam-ai-download-context-file-response-dto
- name: GptModel
  property_count: 11
  slug: beam-ai-gpt-model
- name: ImportSkillResponseDto
  property_count: 3
  slug: beam-ai-import-skill-response-dto
- name: ListRecordsResponseDto
  property_count: 2
  slug: beam-ai-list-records-response-dto
- name: MinimalAgentGraphNodeDto
  property_count: 26
  slug: beam-ai-minimal-agent-graph-node-dto
- name: MinimalAgentTaskDto
  property_count: 24
  slug: beam-ai-minimal-agent-task-dto
- name: OptimizedAgentListResponseDto
  property_count: 2
  slug: beam-ai-optimized-agent-list-response-dto
- name: SetupBeamAgentDTO
  property_count: 4
  slug: beam-ai-setup-beam-agent-dto
- name: UpdateAgentDto
  property_count: 20
  slug: beam-ai-update-agent-dto
- name: UpdateAgentGraphDto
  property_count: 4
  slug: beam-ai-update-agent-graph-dto
- name: UpdateAgentGraphResponseDto
  property_count: 3
  slug: beam-ai-update-agent-graph-response-dto
- name: UserResponseDto
  property_count: 11
  slug: beam-ai-user-response-dto
- name: ViewListResponseDto
  property_count: 2
  slug: beam-ai-view-list-response-dto
- name: ViewResponseDto
  property_count: 9
  slug: beam-ai-view-response-dto
jsonld:
- class_count: 120
  name: Beam Ai Context
  property_count: 380
  slug: beam-ai-context
layout: provider
modified: '2026-10-13'
name: Beam AI
nav: Providers
network: true
overview: 'Beam AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent Context Files API, Agent Graph API, Agent Setup API, and 8 more. Tagged areas include Company, Artificial Intelligence, Automation, Enterprise, and Platform.


  The Beam AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beam AI''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 28 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Beam AI API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 3
  slug: beam-ai-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 61.1
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beam-ai/beam-ai-2026-11-03T121622.png
security:
- kind: authentication
  name: Beam AI Authentication
  slug: beam-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Beam AI Domain Security
  slug: beam-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: beam-ai-add-node-edge-publish
  slug: beam-ai-add-node-edge-publish
  url: https://artifacts.apis.io/beam-ai/skills/beam-ai-add-node-edge-publish.md
- name: beam-ai-agent-context-files
  slug: beam-ai-agent-context-files
  url: https://artifacts.apis.io/beam-ai/skills/beam-ai-agent-context-files.md
slug: beam-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Enterprise
- Platform
website: https://beam.ai
---
