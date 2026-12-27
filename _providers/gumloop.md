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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Gumloop Agentic Access
  operation_count: 49
  slug: gumloop-agentic-access
  summary_line: 49 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Agents API from Gumloop — 5 operation(s) for agents.
  name: Gumloop Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Which agents do I have access to?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent with a system prompt?
  - id: retrieveAgent
    intent: Get an agent
    question: What model and tools does a specific agent use?
  - id: updateAgent
    intent: Update an agent
    question: How do I rename an existing agent?
  - id: updateAgentSkills
    intent: Attach or detach an agent's skills
    question: How do I give an agent a new skill?
  - id: listAgentMcpServers
    intent: List an agent's MCP servers
    question: Which connectors are attached to an agent?
  - id: attachAgentMcpServer
    intent: Attach an MCP server to an agent
    question: How do I connect an agent to a connector?
  - id: detachAgentMcpServer
    intent: Detach an MCP server from an agent
    question: How do I disconnect a connector from an agent?
  phrasing_ops: 8
  slug: gumloop-agents-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Artifacts API from Gumloop — 2 operation(s) for artifacts.
  name: Gumloop Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List an agent's produced artifacts
    question: Which files did an agent produce in a session?
  - id: downloadArtifact
    intent: Download an artifact
    question: How do I download a file an agent produced?
  phrasing_ops: 2
  slug: gumloop-artifacts-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Brain API from Gumloop — 1 operation(s) for brain.
  name: Gumloop Brain API
  phrasing_intents:
  - id: searchBrain
    intent: Search Company Brain for answers
    question: How do I find the most relevant snippets from my company's knowledge sources?
  phrasing_ops: 1
  slug: gumloop-brain-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Chat completions API from Gumloop — 1 operation(s) for chat completions.
  name: Gumloop Chat completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Get a chat completion
    question: How do I send a chat message to a model and get a reply?
  phrasing_ops: 1
  slug: gumloop-chat-completions-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Data Access API from Gumloop — 5 operation(s) for data access.
  name: Gumloop Data Access API
  phrasing_intents:
  - id: getAutomationRun
    intent: Check a flow run's status and outputs
    question: How do I poll a flow run until it finishes and get its final outputs?
  - id: listWorkbooks
    intent: List workbooks and their saved flows
    question: Which workbooks exist and what flows are saved in each?
  - id: listSavedAutomations
    intent: List saved flows
    question: What flows have I saved to my account?
  - id: getInputs
    intent: Get the input schema of a saved flow
    question: What inputs does a saved flow expect?
  - id: getAutomationRunHistory
    intent: List recent runs of a workbook or saved flow
    question: What are the 10 most recent runs of a workbook?
  phrasing_ops: 5
  slug: gumloop-data-access-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Evaluations API from Gumloop — 4 operation(s) for evaluations.
  name: Gumloop Evaluations API
  phrasing_intents:
  - id: listEvaluations
    intent: List an agent's evaluation results
    question: What grades have my agent's evaluations received?
  - id: getEvaluationMetrics
    intent: Get an agent's evaluation metrics
    question: What is my agent's average grade over the last 30 days?
  - id: retrieveEvaluation
    intent: Retrieve one evaluation result
    question: What did my agent score on a specific evaluation?
  - id: getEvaluationConfig
    intent: Get an agent's evaluation configuration
    question: What criteria, tags and data points does my agent get evaluated on?
  - id: updateEvaluationConfig
    intent: Update an agent's evaluation configuration
    question: Can I change the evaluation criteria my agent is scored on?
  phrasing_ops: 5
  slug: gumloop-evaluations-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Execution API from Gumloop — 2 operation(s) for execution.
  name: Gumloop Execution API
  phrasing_intents:
  - id: startFlow
    intent: Start a flow run
    question: How do I trigger a flow run through the API?
  - id: killPipeline
    intent: Kill a flow run
    question: How do I stop a running flow run and all its subflows?
  phrasing_ops: 2
  slug: gumloop-execution-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The File Handling API from Gumloop — 4 operation(s) for file handling.
  name: Gumloop File Handling API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file
    question: How do I download a single file from a flow run?
  - id: downloadFiles
    intent: Download several files
    question: Can I download multiple files from a run at once?
  - id: uploadFile
    intent: Upload a file
    question: How do I upload a single file to a project?
  - id: uploadFiles
    intent: Upload several files
    question: Can I upload multiple files to a project in one request?
  phrasing_ops: 4
  slug: gumloop-file-handling-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The MCP API from Gumloop — 4 operation(s) for mcp.
  name: Gumloop MCP API
  phrasing_intents:
  - id: listMcpServers
    intent: List MCP servers
    question: Which MCP servers can I connect to?
  - id: retrieveMcpServer
    intent: Get an MCP server
    question: What tools can I call on a specific MCP server?
  - id: listMcpServerTools
    intent: List tools on an MCP server
    question: Which tools does an MCP server expose?
  - id: callMcpTools
    intent: Call MCP tools
    question: How do I run several MCP tools in one request?
  phrasing_ops: 4
  slug: gumloop-mcp-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Models API from Gumloop — 1 operation(s) for models.
  name: Gumloop Models API
  phrasing_intents:
  - id: listModels
    intent: List available LLMs and model chains
    question: Which language models and preset model chains can I pick from?
  phrasing_ops: 1
  slug: gumloop-models-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Organization API from Gumloop — 5 operation(s) for organization.
  name: Gumloop Organization API
  phrasing_intents:
  - id: getOrganizationAuditLogs
    intent: Get audit logs for an organization
    question: Who changed what in my organization over a time period?
  - id: manageProjectUsers
    intent: Add or remove users from a workspace
    question: How do I add a teammate to a workspace?
  - id: managePermissionGroupUsers
    intent: Add or remove users from a custom role
    question: How do I give a teammate a custom role?
  - id: exportData
    intent: Export organization data
    question: How do I export all workflow runs and agent data for an audit?
  - id: exportStatus
    intent: Check a data export job
    question: Has my data export finished?
  phrasing_ops: 5
  slug: gumloop-organization-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Sessions API from Gumloop — 4 operation(s) for sessions.
  name: Gumloop Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List an agent's sessions
    question: What conversations has my agent had?
  - id: createSession
    intent: Start a new agent session
    question: How do I start a new conversation with my agent?
  - id: retrieveSession
    intent: Get an agent session
    question: What messages and state does a particular session have?
  - id: sendMessage
    intent: Send a message to an agent session
    question: How do I continue a conversation with my agent?
  - id: cancelSession
    intent: Cancel an in-progress agent session
    question: How do I stop an agent session that is still processing?
  phrasing_ops: 5
  slug: gumloop-sessions-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Skills API from Gumloop — 3 operation(s) for skills.
  name: Gumloop Skills API
  phrasing_intents:
  - id: listSkills
    intent: List my skills
    question: Which skills do I have access to?
  - id: createSkill
    intent: Upload a new skill
    question: How do I upload a skill package?
  - id: updateSkill
    intent: Replace a skill's files
    question: How do I replace the files of an existing skill?
  - id: deleteSkill
    intent: Delete a skill
    question: Can I permanently remove a skill?
  - id: downloadSkill
    intent: Download a skill as a ZIP archive
    question: Can I download a skill as a ZIP archive?
  phrasing_ops: 5
  slug: gumloop-skills-api
- baseURL: https://api.gumloop.com/api/v1
  baseurl_source: declared
  description: The Teams API from Gumloop — 1 operation(s) for teams.
  name: Gumloop Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams I belong to
    question: Which teams am I a member of?
  phrasing_ops: 1
  slug: gumloop-teams-api
artifact_total: 42
asyncapis:
- description: ''
  name: Gumloop Webhooks
  slug: gumloop-webhooks
collections:
- collection_type: open
  name: Public Agents API
  slug: open-gumloop-agents-api
- collection_type: open
  name: Public Agents Artifacts API
  slug: open-gumloop-artifacts-api
- collection_type: open
  name: Public Agents Brain API
  slug: open-gumloop-brain-api
- collection_type: open
  name: Public Agents Chat completions API
  slug: open-gumloop-chat-completions-api
- collection_type: open
  name: Public Agents Data Access API
  slug: open-gumloop-data-access-api
- collection_type: open
  name: Public Agents Evaluations API
  slug: open-gumloop-evaluations-api
- collection_type: open
  name: Public Agents Execution API
  slug: open-gumloop-execution-api
- collection_type: open
  name: Public Agents File Handling API
  slug: open-gumloop-file-handling-api
- collection_type: open
  name: Public Agents MCP API
  slug: open-gumloop-mcp-api
- collection_type: open
  name: Public Agents Models API
  slug: open-gumloop-models-api
- collection_type: open
  name: Public Agents Organization API
  slug: open-gumloop-organization-api
- collection_type: open
  name: Public Agents Sessions API
  slug: open-gumloop-sessions-api
- collection_type: open
  name: Public Agents Skills API
  slug: open-gumloop-skills-api
- collection_type: open
  name: Public Agents Teams API
  slug: open-gumloop-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/gumloop/plans/gumloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gumloop-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gumloop/capabilities/gumloop-capability-edges.yml
  title: Gumloop Business Capability Map
  type: CapabilityMap
  url: capabilities/gumloop-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gumloop/overlays/gumloop-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gumloop-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gumloop.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gumloop.com/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gumloop.com/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gumloop.com/api-reference/getting-started
- group: auth
  href: https://artifacts.apis.io/gumloop/authentication/gumloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gumloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gumloop/scopes/gumloop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gumloop-scopes.yml
- group: build
  href: https://artifacts.apis.io/gumloop/packages/gumloop-packages.yml
  title: ''
  type: Packages
  url: packages/gumloop-packages.yml
- group: build
  href: https://artifacts.apis.io/gumloop/packages/gumloop-packages.yml
  title: ''
  type: SDKs
  url: packages/gumloop-packages.yml
- group: build
  href: https://artifacts.apis.io/gumloop/cli/gumloop-cli.yml
  title: ''
  type: CLI
  url: cli/gumloop-cli.yml
- group: agent
  href: https://artifacts.apis.io/gumloop/mcp/gumloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gumloop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gumloop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gumloop/well-known/gumloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gumloop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gumloop/llms/gumloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gumloop-llms.txt
- group: design
  href: https://artifacts.apis.io/gumloop/conventions/gumloop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gumloop-conventions.yml
- group: design
  href: https://artifacts.apis.io/gumloop/errors/gumloop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gumloop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gumloop/data-model/gumloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gumloop-data-model.yml
- group: design
  href: https://artifacts.apis.io/gumloop/conformance/gumloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gumloop-conformance.yml
- group: design
  href: https://artifacts.apis.io/gumloop/lifecycle/gumloop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gumloop-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gumloop.com
- group: operate
  href: https://artifacts.apis.io/gumloop/changelog/gumloop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gumloop-changelog.yml
- group: design
  href: https://artifacts.apis.io/gumloop/asyncapi/gumloop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gumloop-webhooks.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gumloop.com
- group: auth
  href: https://artifacts.apis.io/gumloop/security/gumloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gumloop-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gumloop/agentic-access/gumloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gumloop-agentic-access.yml
- group: company
  title: ''
  type: Blog
  url: https://gumloop.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gumloop.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.gumloop.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@gumloop.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gumloop.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gumloop.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.gumloop.com
- group: commercial
  href: https://artifacts.apis.io/gumloop/terms/gumloop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gumloop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gumloop/privacy/gumloop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gumloop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gumloop/compliance/gumloop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gumloop-compliance.yml
- group: other
  href: https://artifacts.apis.io/gumloop/eligibility/gumloop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gumloop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gumloop/ai-preferences/gumloop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gumloop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gumloop/data-license/gumloop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gumloop-data-license.yml
created: '2026-07-17'
description: Gumloop is an AI-agent automation platform for building, deploying, and governing agents that automate real work — data analysis, customer support, CRM management, and back-office tasks — across tools like Slack, Microsoft Teams, and Gmail. Its public REST API (https://api.gumloop.com/api/v1) exposes 49 operations spanning flow execution, agents and sessions, an OpenAI-compatible chat/completions endpoint, Company Brain search, agent skills, artifacts, MCP server management, evaluations, file handling, teams, and organization administration. Gumloop ships first-party Python and JavaScript SDKs, a `gumloop` CLI, a hosted MCP server for Claude/Cursor/ VS Code, OAuth 2.0 with PKCE, webhook/schedule/event triggers, and enterprise controls (SSO/SAML/SCIM, audit logging, app policies).
finops:
- has_sources: true
  method: derived
  name: Gumloop Finops
  primary_unit: subscription
  service_category: ''
  slug: gumloop-finops
  template: false
image: https://gumloop.com/images/link-preview.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gumloop.com over SSE.
  name: Gumloop MCP Server
  slug: gumloop
modified: '2026-07-19'
name: Gumloop
nav: Providers
network: true
overview: 'Gumloop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agents API, Artifacts API, Brain API, and 11 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Workflow Automation.


  The Gumloop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gumloop''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, engineering blog, and 33 more developer resources.'
plans:
- name: Gumloop Plans Pricing
  plan_count: 2
  slug: gumloop-plans-pricing
- name: Gumloop Price Estimates
  plan_count: 0
  slug: gumloop-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Gumloop API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 7
  slug: gumloop-rules
scopes:
- name: Gumloop Scopes
  scope_count: 5
  slug: gumloop-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.4
  coverage:
    artifact_dirs: 43
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/gumloop/gumloop-2026-07-25T220434.png
security:
- kind: authentication
  name: Gumloop Authentication
  slug: gumloop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gumloop Domain Security
  slug: gumloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gumloop Trust Center
  slug: gumloop-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Create a Gumloop agent and run a session
  slug: gumloop-agent-session
  url: https://artifacts.apis.io/gumloop/skills/gumloop-agent-session.md
- name: Discover and call MCP tools through Gumloop
  slug: gumloop-call-mcp-tools
  url: https://artifacts.apis.io/gumloop/skills/gumloop-call-mcp-tools.md
- name: Run a Gumloop flow and collect its output
  slug: gumloop-run-a-flow
  url: https://artifacts.apis.io/gumloop/skills/gumloop-run-a-flow.md
slug: gumloop
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Workflow Automation
- Agent Platform
- MCP
- LLM
- No-Code
- Developer Tools
website: https://www.gumloop.com
---
