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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 2
  name: Nagent Agentic Access
  operation_count: 90
  slug: nagent-ai-agentic-access
  summary_line: 90 operations · 54 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: 'Hosted Streamable HTTP MCP server for a Nagent workspace: each agent the key reaches is a run tool, plus tools to list agents, read and wait on runs, decide approvals, search and add knowledge, manage'
  name: Nagent MCP Server
  slug: nagent-mcp-server
- description: 'Public, no-sign-in MCP servers on agentready.nagent.ai: the agent readiness scanner (scan, score, compare and find sites and products, plan a purchase), the agent index (search agents and jobs), launc'
  name: Nagent Agent Readiness MCP Servers
  slug: agent-readiness-mcp-servers
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Approvals API from Nagent, for approvals.
  name: Nagent Approvals API
  slug: nagent-ai-approvals-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Audit API from Nagent, for audit.
  name: Nagent Audit API
  slug: nagent-ai-audit-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Conformance API from Nagent, for conformance.
  name: Nagent Conformance API
  slug: nagent-ai-conformance-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Contact-centre assist API from Nagent, for contact-centre assist.
  name: Nagent Contact-centre assist API
  slug: nagent-ai-contact-centre-assist-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Conversions API from Nagent, for conversions.
  name: Nagent Conversions API
  slug: nagent-ai-conversions-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The End users API from Nagent, for end users.
  name: Nagent End users API
  slug: nagent-ai-end-users-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Integrations API from Nagent, for integrations.
  name: Nagent Integrations API
  slug: nagent-ai-integrations-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Knowledge API from Nagent, for knowledge.
  name: Nagent Knowledge API
  slug: nagent-ai-knowledge-api
- baseURL: https://nagent.ai/api/public/agent-readiness
  baseurl_source: declared
  description: Where a score would rank.
  name: Nagent Leaderboard API
  slug: nagent-ai-leaderboard-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Leads API from Nagent, for leads.
  name: Nagent Leads API
  slug: nagent-ai-leads-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Messages API from Nagent, for messages.
  name: Nagent Messages API
  slug: nagent-ai-messages-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Model API from Nagent, for model.
  name: Nagent Model API
  slug: nagent-ai-model-api
- baseURL: https://nagent.ai/api/public/agent-readiness
  baseurl_source: declared
  description: Actions on an unlocked report.
  name: Nagent Report API
  slug: nagent-ai-report-api
- baseURL: https://agentready.nagent.ai/api/public/agent-readiness/v1
  baseurl_source: declared
  description: Figures across every scanned site.
  name: Nagent Research API
  slug: nagent-ai-research-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Retail API from Nagent, for retail.
  name: Nagent Retail API
  slug: nagent-ai-retail-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Runs API from Nagent, for runs.
  name: Nagent Runs API
  slug: nagent-ai-runs-api
- baseURL: https://agentready.nagent.ai/api/public/agent-readiness/v1
  baseurl_source: declared
  description: Sample answers for testing a client. Nothing is scanned or stored.
  name: Nagent Sandbox API
  slug: nagent-ai-sandbox-api
- baseURL: https://nagent.ai/api/public/agent-readiness
  baseurl_source: declared
  description: Start and read scans.
  name: Nagent Scans API
  slug: nagent-ai-scans-api
- baseURL: https://agentready.nagent.ai/api/public/agent-readiness/v1
  baseurl_source: declared
  description: Find sites an agent can use, by what they let an agent do.
  name: Nagent Search API
  slug: nagent-ai-search-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Servicing API from Nagent, for servicing.
  name: Nagent Servicing API
  slug: nagent-ai-servicing-api
- baseURL: https://nagent.ai/api/launch/v1
  baseurl_source: declared
  description: The Sessions API from Nagent, for sessions.
  name: Nagent Sessions API
  slug: nagent-ai-sessions-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Tool connectors API from Nagent, for tool connectors.
  name: Nagent Tool connectors API
  slug: nagent-ai-tool-connectors-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Triggers API from Nagent, for triggers.
  name: Nagent Triggers API
  slug: nagent-ai-triggers-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Nagent, for webhooks.
  name: Nagent Webhooks API
  slug: nagent-ai-webhooks-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Website bot API from Nagent, for website bot.
  name: Nagent Website bot API
  slug: nagent-ai-website-bot-api
- baseURL: https://nagent.ai/api/v1
  baseurl_source: declared
  description: The Agents API from Nagent, for agents.
  name: Nagent Agents API
  slug: nagent-ai-agents-api
artifact_total: 61
asyncapis:
- description: ''
  name: Nagent Ai Webhooks
  slug: nagent-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nagent-ai/agentic-access/nagent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nagent-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nagent-ai/rate-limits/nagent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nagent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nagent-ai/plans/nagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nagent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/rules/nagent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nagent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/json-ld/nagent-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nagent-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nagent-ai/vocabulary/nagent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nagent-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nagent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/asyncapi/nagent-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nagent-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/data-model/nagent-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nagent-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/nagent-ai/cli/nagent-ai-cli.yml
  title: ''
  type: CLI
  url: cli/nagent-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/nagent-ai/changelog/nagent-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nagent-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/conventions/nagent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nagent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/conventions/nagent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nagent-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/nagent-ai/sandbox/nagent-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nagent-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nagent.ai/platform/security
- group: operate
  title: ''
  type: Deprecation
  url: https://nagent.ai/developers
- group: design
  href: https://artifacts.apis.io/nagent-ai/lifecycle/nagent-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nagent-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/errors/nagent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nagent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nagent-ai/conformance/nagent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nagent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nagent-ai/llms/nagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nagent-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nagent-ai/a2a/nagent-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nagent-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/nagent-ai/mcp/nagent-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nagent-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nagent-ai/mcp/nagent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nagent-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nagent-ai/well-known/nagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nagent-ai/hosts/nagent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nagent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/nagent-ai/integrations/nagent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nagent-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nagent-ai/packages/nagent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/nagent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/nagent-ai/packages/nagent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/nagent-ai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nagent.ai/industries/media
- group: auth
  href: https://artifacts.apis.io/nagent-ai/scopes/nagent-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nagent-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nagent-ai/authentication/nagent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nagent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nagent-ai/security/nagent-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nagent-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nagent-ai/security/nagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nagent.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nagent.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nagent.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nagent.ai/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://nagent.ai/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://nagent.ai/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nagent.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nagent.ai/onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nagent.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nagent.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://nagent.ai/platform/security
- group: other
  title: ''
  type: Leadership
  url: https://nagent.ai/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PWIN-Technologies-Pvt-Ltd
- group: operate
  title: ''
  type: ChangeLog
  url: https://nagent.ai/docs/whats-new
- group: other
  title: ''
  type: Subprocessors
  url: https://nagent.ai/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nagent.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://nagent.ai/data-processing-agreement
- group: other
  title: ''
  type: ExitAssistance
  url: https://nagent.ai/data-processing-agreement
- group: other
  title: ''
  type: DataResidency
  url: https://nagent.ai/platform/security
- group: other
  title: ''
  type: AITransparency
  url: https://nagent.ai/agents/crea/alpha/ugc-video-ads
created: '2026-12-24'
description: 'Nagent (PWIN Technologies Pvt Ltd, founded in Bengaluru in 2024) builds a multiplayer AI growth organisation: people and AI agents working in one shared workspace, with an AI Chief of Staff running each team (MIRA for marketing, SERA for sales, CREA for content) under a single assistant called N. Every agent works at a named autonomy level and its actions are approved, logged and budgeted. Developers run Nagent agents from their own code through a versioned REST API, official TypeScript and Python SDKs, a CLI, signed Standard Webhooks and a hosted MCP server with OAuth sign-in; a separate Product API serves apps built on Nagent agents, and the free Agent Readiness scanner exposes a public REST API, MCP servers and an A2A agent card.'
image: https://nagent.ai/apple-icon.png
json_schemas:
- name: AgentPanelResult
  property_count: 1
  slug: nagent-ai-agent-panel-result
- name: AssistCall
  property_count: 10
  slug: nagent-ai-assist-call
- name: AssistSummary
  property_count: 11
  slug: nagent-ai-assist-summary
- name: AuditEvent
  property_count: 21
  slug: nagent-ai-audit-event
- name: ConversationReply
  property_count: 4
  slug: nagent-ai-conversation-reply
- name: HandoffView
  property_count: 12
  slug: nagent-ai-handoff-view
- name: Lead
  property_count: 16
  slug: nagent-ai-lead
- name: PurchasePlan
  property_count: 17
  slug: nagent-ai-purchase-plan
- name: RecheckResult
  property_count: 9
  slug: nagent-ai-recheck-result
- name: RetailFeed
  property_count: 18
  slug: nagent-ai-retail-feed
- name: RetailKioskEvent
  property_count: 5
  slug: nagent-ai-retail-kiosk-event
- name: Run
  property_count: 14
  slug: nagent-ai-run
- name: ScanView
  property_count: 25
  slug: nagent-ai-scan-view
- name: ServiceRequest
  property_count: 12
  slug: nagent-ai-service-request
- name: ShopperView
  property_count: 7
  slug: nagent-ai-shopper-view
- name: SiteHit
  property_count: 23
  slug: nagent-ai-site-hit
- name: SiteList
  property_count: 7
  slug: nagent-ai-site-list
- name: ToolConnectorRegistration
  property_count: 2
  slug: nagent-ai-tool-connector-registration
jsonld:
- class_count: 76
  name: Nagent Ai Context
  property_count: 362
  slug: nagent-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at nagent.ai requiring OAuth.
  name: Nagent MCP servers
  slug: nagent-mcp-servers
modified: '2026-12-24'
name: Nagent
nav: Providers
network: true
overview: 'Nagent publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Approvals API, Audit API, Conformance API, and 25 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Marketing Automation, and Sales Automation.


  The Nagent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nagent''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 46 more developer resources.'
plans:
- name: Nagent Plans Pricing
  plan_count: 4
  slug: nagent-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Nagent Rate Limits
  slug: nagent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Nagent API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 13
  slug: nagent-ai-rules
scopes:
- name: Nagent Scopes
  scope_count: 19
  slug: nagent-ai-scopes
  summary_line: 19 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.48
      facet: regulatory
      mean: 15.1
      score: 58.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.57
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 76.2
    discoverability: 93.3
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nagent Authentication
  slug: nagent-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Nagent Domain Security
  slug: nagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nagent Trust Center
  slug: nagent-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: nagent-ai-decide-approvals
  slug: nagent-ai-decide-approvals
  url: https://artifacts.apis.io/nagent-ai/skills/nagent-ai-decide-approvals.md
- name: nagent-ai-run-an-agent
  slug: nagent-ai-run-an-agent
  url: https://artifacts.apis.io/nagent-ai/skills/nagent-ai-run-an-agent.md
- name: nagent-ai-scan-site-agent-readiness
  slug: nagent-ai-scan-site-agent-readiness
  url: https://artifacts.apis.io/nagent-ai/skills/nagent-ai-scan-site-agent-readiness.md
- name: nagent-ai-sync-leads
  slug: nagent-ai-sync-leads
  url: https://artifacts.apis.io/nagent-ai/skills/nagent-ai-sync-leads.md
slug: nagent-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Marketing Automation
- Sales Automation
- MCP
- Agent Governance
- Webhook
- Agent Readiness
website: https://nagent.ai/
---
