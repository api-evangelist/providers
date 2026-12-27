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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: partial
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
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 2
  name: Replicas Agentic Access
  operation_count: 99
  slug: replicas-agentic-access
  summary_line: 99 operations · 56 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: 'Read aggregated activity and usage metrics for your organization: compute minutes, workspaces created by source, and pull request throughput over a time range.'
  name: Replicas Analytics API
  phrasing_intents:
  - id: getAnalyticsOverview
    intent: Get an organization activity overview
    question: How many workspaces were created and pull requests opened, merged and closed in my organization this month?
  phrasing_ops: 1
  slug: replicas-analytics-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: The API Keys API from Replicas — 2 operation(s) for api keys.
  name: Replicas API Keys API
  phrasing_intents:
  - id: createPersonalApiKey
    intent: Create a personal API key
    question: How do I generate a personal API key for my own use?
  - id: listPersonalApiKeys
    intent: List my personal API keys
    question: Which personal API keys have I created?
  - id: deletePersonalApiKey
    intent: Delete a personal API key
    question: Can I revoke a personal API key I no longer use?
  phrasing_ops: 3
  slug: replicas-api-keys-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Create and manage automations that trigger replicas on a schedule or in response to events
  name: Replicas Automation API
  phrasing_intents:
  - id: listAutomations
    intent: List automations
    question: Which automations are set up in my organization?
  - id: createAutomation
    intent: Create an automation
    question: How do I set up an automation that runs on a cron schedule?
  - id: getAutomation
    intent: Get an automation
    question: What triggers and prompt does a specific automation use?
  - id: updateAutomation
    intent: Update an automation
    question: Can I change the triggers or prompt of an existing automation?
  - id: deleteAutomation
    intent: Delete an automation
    question: How do I remove an automation I no longer need?
  - id: triggerAutomation
    intent: Manually trigger an automation
    question: How do I run an automation on demand instead of waiting for its trigger?
  - id: listAutomationExecutions
    intent: List an automation's execution history
    question: What has happened in past runs of an automation?
  - id: fireCustomWebhookAutomation
    intent: Fire a custom webhook automation
    question: How do I trigger an automation from a custom webhook URL?
  phrasing_ops: 8
  slug: replicas-automation-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Manage coding-agent credentials for an organization or the authenticated user
  name: Replicas Credentials API
  phrasing_intents:
  - id: getOpenCodeGoOrganizationCredentials
    intent: Check the OpenCode Go API key status for my org
    question: Has my organization already set an OpenCode Go API key?
  - id: setOpenCodeGoOrganizationCredentials
    intent: Set the organization's OpenCode Go API key
    question: How do I give my organization an OpenCode Go API key?
  - id: deleteOpenCodeGoOrganizationCredentials
    intent: Delete the organization's OpenCode Go API key
    question: How do I remove the OpenCode Go API key from my organization?
  - id: getOpenCodeGoUserCredentials
    intent: Check the OpenCode Go API key status for my user
    question: Has my personal account already set an OpenCode Go API key?
  - id: setOpenCodeGoUserCredentials
    intent: Set my personal OpenCode Go API key
    question: How do I set my own OpenCode Go API key?
  - id: deleteOpenCodeGoUserCredentials
    intent: Delete my personal OpenCode Go API key
    question: How do I remove the OpenCode Go API key from my user account?
  phrasing_ops: 6
  slug: replicas-credentials-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Download Replicas applications
  name: Replicas Downloads API
  phrasing_intents:
  - id: downloadMacDesktopApp
    intent: Download the macOS Replicas app
    question: Where do I download the signed macOS DMG for Replicas?
  - id: getMacDesktopUpdate
    intent: Check for a macOS Replicas update
    question: Is there a newer macOS version of Replicas than the one I have?
  phrasing_ops: 2
  slug: replicas-downloads-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Manage environments — the primitive that workspaces are created from. Variables, files, skills, MCPs, warm-hooks, and warm-pools are all scoped to an environment. Every organization has a singleton Gl
  name: Replicas Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in an org
    question: Which team and personal environments exist in my organization?
  - id: createEnvironment
    intent: Create a team or personal environment
    question: How do I create a new team environment for my agents?
  - id: getEnvironment
    intent: Get an environment
    question: What variables, files and skills are attached to a given environment?
  - id: updateEnvironment
    intent: Update an environment's settings
    question: Can I change the system prompt on an environment?
  - id: deleteEnvironment
    intent: Delete an environment
    question: How do I delete an environment I no longer use?
  - id: listEnvironmentVariables
    intent: List an environment's variables
    question: What environment variables are set on an environment?
  - id: createEnvironmentVariable
    intent: Add a variable to an environment
    question: How do I add a new environment variable to an environment?
  - id: updateEnvironmentVariable
    intent: Update an environment variable
    question: Can I change the value of an existing environment variable?
  phrasing_ops: 36
  slug: replicas-environments-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Read Search Console properties, performance, sitemaps, and URL inspection results through a connected Google account
  name: Replicas Google Search Console API
  phrasing_intents:
  - id: listSearchConsoleSites
    intent: List Search Console properties
    question: Which Google Search Console properties does my connected account have access to?
  - id: getSearchConsoleSite
    intent: Check my Search Console permission level
    question: What permission level do I have for a given Search Console property?
  - id: querySearchConsoleAnalytics
    intent: Query Search Console performance
    question: How many clicks and impressions did my site get in Search Console?
  - id: listSearchConsoleSitemaps
    intent: List sitemaps submitted to Search Console
    question: Which sitemaps have I submitted for a site?
  - id: getSearchConsoleSitemap
    intent: Get a sitemap's status and counts
    question: How many URLs does a submitted sitemap contain?
  - id: inspectSearchConsoleUrl
    intent: Inspect a URL in the index
    question: Is a particular page on my site actually in Google's index?
  phrasing_ops: 6
  slug: replicas-google-search-console-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Manage public preview URLs for workspace ports
  name: Replicas Preview API
  phrasing_intents:
  - id: deleteAgentPreview
    intent: Unregister an agent preview port
    question: How do I free up an agent preview port?
  - id: deleteWorkspacePreview
    intent: Unregister a workspace preview port
    question: How do I stop a preview on a workspace in my organization?
  phrasing_ops: 2
  slug: replicas-preview-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Read and update the authenticated user's profile
  name: Replicas Profile API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my user profile
    question: What display name and email are on my Replica account?
  - id: updateUserProfile
    intent: Update my user profile
    question: How do I change my display name on Replica?
  phrasing_ops: 2
  slug: replicas-profile-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Manage replicas (workspaces) for AI agents
  name: Replicas Replica API
  phrasing_intents:
  - id: createReplica
    intent: Create a coding agent replica
    question: How do I spin up a new AI coding agent replica?
  - id: listReplicas
    intent: List all coding agent replicas
    question: Which AI coding agent replicas exist in my organization?
  - id: getReplica
    intent: Get a coding agent replica
    question: What are the details of one coding agent replica?
  - id: deleteReplica
    intent: Delete a coding agent replica
    question: How do I delete a coding agent replica?
  - id: sendReplicaMessage
    intent: Send a message to a coding agent replica
    question: How do I ask a coding agent replica a question?
  - id: listReplicaChats
    intent: List chats on a coding agent replica
    question: What chat sessions exist on a coding agent replica?
  - id: createReplicaChat
    intent: Create a chat on a coding agent replica
    question: How do I start a new chat session on a coding agent replica?
  - id: deleteReplicaChat
    intent: Delete a chat from a coding agent replica
    question: How do I delete a chat session from a coding agent replica?
  phrasing_ops: 24
  slug: replicas-replica-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Read repositories and repository sets connected to your organization. Repositories are the underlying GitHub-connection layer; bind them to an environment to use them in workspaces.
  name: Replicas Repository API
  phrasing_intents:
  - id: listRepositories
    intent: List repositories available to my org
    question: Which repositories can my organization access?
  - id: listRepositorySets
    intent: List repository sets
    question: Which repository sets are available to my organization?
  phrasing_ops: 2
  slug: replicas-repository-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Route Slack threads to Replicas workspaces
  name: Replicas Slack API
  phrasing_intents:
  - id: attachSlackThread
    intent: Route a Slack thread to a workspace
    question: How do I bring a Slack thread into my Replica workspace?
  phrasing_ops: 1
  slug: replicas-slack-api
- baseURL: https://api.tryreplicas.com
  baseurl_source: declared
  description: Manage interactive terminal sessions in active workspaces
  name: Replicas Terminal API
  phrasing_intents:
  - id: listWorkspaceTerminalSessions
    intent: List a workspace's terminal sessions
    question: Which terminal sessions are running in my workspace?
  - id: createWorkspaceTerminalSession
    intent: Open a terminal session in a workspace
    question: How do I open a new terminal in my workspace?
  - id: writeWorkspaceTerminalSession
    intent: Send input to a running terminal session
    question: How do I type a command into a terminal that's already open?
  - id: resizeWorkspaceTerminalSession
    intent: Resize a running terminal session
    question: How do I change the size of a terminal I already opened?
  - id: deleteWorkspaceTerminalSession
    intent: Close and delete a terminal session
    question: How do I close a terminal session I no longer need?
  - id: streamWorkspaceTerminalSession
    intent: Stream output from a terminal session
    question: How do I see the output of a terminal session in real time?
  phrasing_ops: 6
  slug: replicas-terminal-api
artifact_total: 38
asyncapis:
- description: ''
  name: Replicas Webhooks
  slug: replicas-webhooks
collections:
- collection_type: open
  name: Replica Analytics API
  slug: open-replicas-analytics-api
- collection_type: open
  name: Replica Analytics API Keys API
  slug: open-replicas-api-keys-api
- collection_type: open
  name: Replica Analytics Automation API
  slug: open-replicas-automation-api
- collection_type: open
  name: Replica Analytics Credentials API
  slug: open-replicas-credentials-api
- collection_type: open
  name: Replica Analytics Downloads API
  slug: open-replicas-downloads-api
- collection_type: open
  name: Replica Analytics Environments API
  slug: open-replicas-environments-api
- collection_type: open
  name: Replica Analytics Google Search Console API
  slug: open-replicas-google-search-console-api
- collection_type: open
  name: Replica Analytics Profile API
  slug: open-replicas-profile-api
- collection_type: open
  name: Analytics Replica API
  slug: open-replicas-replica-api
- collection_type: open
  name: Replica Analytics Repository API
  slug: open-replicas-repository-api
- collection_type: open
  name: Replica Analytics Slack API
  slug: open-replicas-slack-api
- collection_type: open
  name: Replica Analytics Terminal API
  slug: open-replicas-terminal-api
common:
- group: commercial
  href: https://artifacts.apis.io/replicas/plans/replicas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replicas-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/replicas/capabilities/replicas-capability-edges.yml
  title: Replicas Business Capability Map
  type: CapabilityMap
  url: capabilities/replicas-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/replicas/overlays/replicas-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/replicas-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tryreplicas.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryreplicas.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tryreplicas.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryreplicas.com/features/api
- group: start
  title: ''
  type: SignUp
  url: https://tryreplicas.com/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://tryreplicas.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryreplicas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryreplicas.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://tryreplicas.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tryreplicas
- group: operate
  title: ''
  type: Support
  url: mailto:founders@replicas.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tryreplicas.com/changelog
- group: operate
  href: https://artifacts.apis.io/replicas/changelog/replicas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/replicas-changelog.yml
- group: agent
  href: https://artifacts.apis.io/replicas/llms/replicas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replicas-llms.txt
- group: agent
  href: https://artifacts.apis.io/replicas/mcp/replicas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/replicas-mcp.yml
- group: build
  href: https://artifacts.apis.io/replicas/cli/replicas-cli.yml
  title: ''
  type: CLI
  url: cli/replicas-cli.yml
- group: build
  href: https://artifacts.apis.io/replicas/packages/replicas-packages.yml
  title: ''
  type: Packages
  url: packages/replicas-packages.yml
- group: auth
  href: https://artifacts.apis.io/replicas/authentication/replicas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replicas-authentication.yml
- group: design
  href: https://artifacts.apis.io/replicas/conventions/replicas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replicas-conventions.yml
- group: design
  href: https://artifacts.apis.io/replicas/errors/replicas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replicas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replicas/lifecycle/replicas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/replicas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/replicas/conformance/replicas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replicas-conformance.yml
- group: design
  href: https://artifacts.apis.io/replicas/data-model/replicas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replicas-data-model.yml
- group: design
  href: https://artifacts.apis.io/replicas/asyncapi/replicas-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/replicas-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/replicas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/replicas/agentic-access/replicas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replicas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/replicas/security/replicas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replicas-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/replicas/security/replicas-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replicas-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://tryreplicas.com/responsible-disclosure
- group: commercial
  href: https://artifacts.apis.io/replicas/terms/replicas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replicas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replicas/privacy/replicas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replicas-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/replicas/ai-preferences/replicas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replicas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/replicas/data-license/replicas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replicas-data-license.yml
created: '2026-07-17'
description: Replicas (tryreplicas.com), a Y Combinator (Spring 2026) company, runs end-to-end background coding agents in isolated cloud sandboxes. Teams delegate engineering tasks - from Slack, Linear, GitHub, GitLab, Sentry, the web dashboard, a CLI, or a native macOS app - to frontier coding agents (Claude Code, Codex, Cursor, OpenCode) that work in their own VM-backed workspaces with databases, environment variables, files, skills, and MCP servers, then open pull requests for review. The Replica API (OpenAPI 3.1, base https://api.tryreplicas.com/v1, bearer API-key auth) exposes environments, replicas/workspaces, chats, event streaming (SSE), repositories, automations (cron + webhook triggered), and Google Search Console tooling, plus an official hosted MCP server at api.tryreplicas.com/v1/mcp.
finops:
- has_sources: true
  method: derived
  name: Replicas Finops
  primary_unit: seat
  service_category: ''
  slug: replicas-finops
  template: false
image: https://tryreplicas.com/opengraph-image.png
layout: provider
mcp_servers:
- description: Official Replicas MCP server for managing cloud workspaces (replicas) for AI coding agents from MCP clients such as Claude Desktop, Claude Code, and Poke.
  name: Replicas MCP Server
  slug: replicas
modified: '2026-07-20'
name: Replicas
nav: Providers
network: true
overview: 'Replicas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Analytics API, API Keys API, Automation API, and 10 more. Tagged areas include Company, Artificial Intelligence, Coding Agents, Developer Tools, and Automation.


  The Replicas catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Replicas'' developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, GitHub presence, and 29 more developer resources.'
plans:
- name: Replicas Plans Pricing
  plan_count: 5
  slug: replicas-plans-pricing
- name: Replicas Price Estimates
  plan_count: 0
  slug: replicas-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Replicas API Rules
  rule_count: 66
  severity_counts:
    error: 42
    hint: 0
    info: 7
    warn: 17
  slug: replicas-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.36
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/replicas/replicas-2026-08-17T081523.png
security:
- kind: authentication
  name: Replicas Authentication
  slug: replicas-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Replicas Domain Security
  slug: replicas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Replicas Vulnerability Disclosure
  slug: replicas-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: Configure an environment (variables, files, skills, MCPs)
  slug: replicas-configure-environment
  url: https://artifacts.apis.io/replicas/skills/replicas-configure-environment.md
- name: Create a replica and drive it to a pull request
  slug: replicas-create-and-drive-replica
  url: https://artifacts.apis.io/replicas/skills/replicas-create-and-drive-replica.md
- name: Create and trigger an automation
  slug: replicas-schedule-automation
  url: https://artifacts.apis.io/replicas/skills/replicas-schedule-automation.md
slug: replicas
tags:
- Company
- Artificial Intelligence
- Coding Agents
- Developer Tools
- Automation
- Cloud Workspaces
- MCP
- DevOps
website: https://docs.tryreplicas.com
---
