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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 497
  human_in_the_loop: 42
  name: Reason Agentic Access
  operation_count: 844
  slug: reason-agentic-access
  summary_line: 844 operations · 497 acting · 42 human-in-the-loop
api_count: 2
apis:
- description: Reason's remote MCP server over Streamable HTTP gives Claude Code, Codex, ChatGPT and any MCP client the same operations as the Reason HTTP API, one tool per API operation named by its operationId, pl
  name: Reason MCP Server
  slug: reason-mcp-server
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Verify a key and resolve the organization it belongs to.
  name: Reason Account API
  slug: reason-account-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Agent Auth API from Reason, for agent auth.
  name: Reason Agent Auth API
  slug: reason-agent-auth-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Agent network API from Reason, for agent network.
  name: Reason Agent network API
  slug: reason-agent-network-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'The workspace''s API keys: list, create, reveal, rotate and delete. A key acts as the member who created it, and a calling credential never creates or reads a key that holds more than it does. REST and'
  name: Reason API keys API
  slug: reason-api-keys-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Files uploaded to the organization and shared with sessions, downloaded via short-lived signed URLs.
  name: Reason Attachments API
  slug: reason-attachments-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: An append-only record of changes made within the organization.
  name: Reason Audit Logs API
  slug: reason-audit-logs-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'The older form of Loops. Prefer the Loops under a Reason (listReasonLoops, createReasonLoop), which take every wake: schedule, webhook, GitHub, Slack. Use these for what Loops do not carry yet: a run'''
  name: Reason Automations API
  slug: reason-automations-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'The workspace''s plan, billing summary and invoices, saved payment methods, RCU balance, seats, and the settings that buy nothing: automatic top-up terms, app spend limits and seat tiers. Purchases, pl'
  name: Reason Billing API
  slug: reason-billing-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Capabilities API from Reason, for capabilities.
  name: Reason Capabilities API
  slug: reason-capabilities-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Automated senior-engineer reviews posted on pull requests and merge requests.
  name: Reason Change Request Reviews API
  slug: reason-change-request-reviews-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'A person''s private chats (the app''s Threads): people and a Reason in one thread. Reads need the opt-in chats:read scope and show only the chats the caller is in; writing, inviting and changing a chat '
  name: Reason Chats API
  slug: reason-chats-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Checkpoint artifacts API from Reason, for checkpoint artifacts.
  name: Reason Checkpoint artifacts API
  slug: reason-checkpoint-artifacts-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Keyless cloud sign-in for sessions: Reason''s OIDC issuer facts and the AWS, Google Cloud and Azure connections a workspace trusts, including which run triggers each one signs in.'
  name: Reason Cloud Access API
  slug: reason-cloud-access-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Computers API from Reason, for computers.
  name: Reason Computers API
  slug: reason-computers-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Connections API from Reason, for connections.
  name: Reason Connections API
  slug: reason-connections-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Billing-aligned usage: daily consumption and billing cycles.'
  name: Reason Consumption API
  slug: reason-consumption-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Owned Mac and headless Device identity, bounded enrollment and root grants.
  name: Reason Devices API
  slug: reason-devices-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Direct web API from Reason, for direct web.
  name: Reason Direct web API
  slug: reason-direct-web-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Execution contexts API from Reason, for execution contexts.
  name: Reason Execution contexts API
  slug: reason-execution-contexts-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Report problems with the API or these docs to the Reason team.
  name: Reason Feedback API
  slug: reason-feedback-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Linked source-control accounts and the repositories they expose.
  name: Reason Git Connections API
  slug: reason-git-connections-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Git Plugins API from Reason, for git plugins.
  name: Reason Git Plugins API
  slug: reason-git-plugins-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Jobs API from Reason, for jobs.
  name: Reason Jobs API
  slug: reason-jobs-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Standing work a Reason does, woken by a schedule or an event: a webhook, a GitHub event or a Slack message. Each wake opens or continues a Session of the Reason; webhook events that share a correlatio'
  name: Reason Loops API
  slug: reason-loops-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Named Workspace queues served by headless workers. Sessions target a Machine by name and wait for a free worker; more workers serve more Sessions concurrently.
  name: Reason Machines API
  slug: reason-machines-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Org-level Model Context Protocol servers exposed to the agent. Secret values are write-only.
  name: Reason MCP Servers API
  slug: reason-mcp-servers-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'A person''s private meeting notes, transcripts and questions about them, and the bots a Reason sends into a call. A meeting''s notes belong to one person and are read only with that person''s own Reason '
  name: Reason Meetings API
  slug: reason-meetings-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: People in an organization and their pending invites.
  name: Reason Members API
  slug: reason-members-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'What Reasons remember across Sessions. Each Session starts by reading MEMORY.md (a short index) and the list of topic notes, and reads a note when its topic comes up. `personal` memory belongs to one '
  name: Reason Memory API
  slug: reason-memory-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Aggregate analytics over sessions, change requests, and usage.
  name: Reason Metrics API
  slug: reason-metrics-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Network policy API from Reason, for network policy.
  name: Reason Network policy API
  slug: reason-network-policy-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Onboarding API from Reason, for onboarding.
  name: Reason Onboarding API
  slug: reason-onboarding-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The top-level tenant. Create, read, update, and delete organizations.
  name: Reason Organizations API
  slug: reason-organizations-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'The HTML pages Reasons make: charts, dashboards and reports a person reads in the chat, opens full size, shares and finds in a Reason''s Library. List and read the pages you may see, make one in a Reas'
  name: Reason Pages API
  slug: reason-pages-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'The plugin catalog (catalog connectors, custom MCP servers, native app connectors): install, browser OAuth sign-in, bundled skills and per-Reason settings. Never returns credentials.'
  name: Reason Plugins API
  slug: reason-plugins-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'What Reason does without asking and what it asks a person about first: the workspace''s permission rules, and the merge confirmation, questions and secret masking choices. REST and CLI only.'
  name: Reason Policies API
  slug: reason-policies-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Previews API from Reason, for previews.
  name: Reason Previews API
  slug: reason-previews-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Deprecated: a project is a Reason with the same id. Use the Reasons operations; these remain for existing clients.'
  name: Reason Projects API
  slug: reason-projects-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Configure Bring-Your-Own-Key (BYOK) API keys and subscription credentials for model providers. Secret values are write-only.
  name: Reason Provider credentials API
  slug: reason-provider-credentials-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Start here. A Reason is the long-running agent a person keeps: their main Reason and named ones, each with its own instructions, default model and repositories, conversation, Loops and Sessions. Give '
  name: Reason Reasons API
  slug: reason-reasons-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Connected repositories, their indexing state, and generated wikis.
  name: Reason Repositories API
  slug: reason-repositories-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Role assignments that govern what each member can do.
  name: Reason Roles API
  slug: reason-roles-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Encrypted credentials injected into the agent''s sandbox. Write-only: values can be set but never read back.'
  name: Reason Secrets API
  slug: reason-secrets-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'A Session is one run of work inside a Reason: every Reason message and Loop wake runs in one, and createSession starts one directly for a single unattended task with a pass/fail outcome. Its transcrip'
  name: Reason Sessions API
  slug: reason-sessions-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Organization configuration: namespaced settings and the run tag policy.'
  name: Reason Settings API
  slug: reason-settings-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: Reusable instruction bundles Reason selects semantically from their descriptions for matching agent tasks.
  name: Reason Skills API
  slug: reason-skills-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Tools API from Reason, for tools.
  name: Reason Tools API
  slug: reason-tools-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: The Transcription API from Reason, for transcription.
  name: Reason Transcription API
  slug: reason-transcription-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Set up the Vault''s connections: the workspace''s cloud secret stores (AWS Secrets Manager and SSM Parameter Store, Azure Key Vault, Google Cloud Secret Manager, HashiCorp Vault / OpenBao, CyberArk Conj'
  name: Reason Vault API
  slug: reason-vault-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Operate the Vault''s enterprise controls, as Settings › Vault does: freeze the Vault for the workspace, one Reason or one store (emergency kill-switch) and lift it; open and revoke time-boxed break-gla'
  name: Reason Vault controls API
  slug: reason-vault-controls-api
- baseURL: https://api.reason.bot
  baseurl_source: declared
  description: 'Follow a whole workspace without polling each Session. streamWorkspaceChanges is a Server-Sent Events stream of view revisions: when a topic''s revision moves, re-read that view. streamWorkspaceEvents '
  name: Reason Workspace events API
  slug: reason-workspace-events-api
artifact_total: 73
asyncapis:
- description: ''
  name: Reason Webhooks
  slug: reason-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/reason/agentic-access/reason-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reason-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reason/rate-limits/reason-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reason-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reason/plans/reason-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reason-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reason/rules/reason-rules.yml
  title: ''
  type: Spectral
  url: rules/reason-rules.yml
- group: design
  href: https://artifacts.apis.io/reason/json-ld/reason-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reason-context.jsonld
- group: design
  href: https://artifacts.apis.io/reason/vocabulary/reason-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reason-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reason/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reason/asyncapi/reason-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reason-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reason/data-model/reason-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reason-data-model.yml
- group: build
  href: https://artifacts.apis.io/reason/cli/reason-cli.yml
  title: ''
  type: CLI
  url: cli/reason-cli.yml
- group: operate
  href: https://artifacts.apis.io/reason/changelog/reason-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reason-changelog.yml
- group: design
  href: https://artifacts.apis.io/reason/conventions/reason-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reason-conventions.yml
- group: design
  href: https://artifacts.apis.io/reason/conventions/reason-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reason-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reason/scopes/reason-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reason-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.reason.bot/docs/api-overview
- group: design
  href: https://artifacts.apis.io/reason/lifecycle/reason-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reason-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reason/errors/reason-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reason-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reason/conformance/reason-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reason-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reason/llms/reason-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reason-llms.txt
- group: other
  href: https://artifacts.apis.io/reason/a2a/reason-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reason-a2a.yml
- group: build
  href: https://artifacts.apis.io/reason/mcp/reason-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/reason-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reason/mcp/reason-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reason-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reason/well-known/reason-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reason-security.txt
- group: agent
  href: https://artifacts.apis.io/reason/well-known/reason-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reason-well-known.yml
- group: other
  href: https://artifacts.apis.io/reason/hosts/reason-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reason-hosts.yml
- group: build
  href: https://artifacts.apis.io/reason/integrations/reason-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/reason-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reason/vendors/reason-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reason-vendors.yml
- group: build
  href: https://artifacts.apis.io/reason/packages/reason-packages.yml
  title: ''
  type: SDKs
  url: packages/reason-packages.yml
- group: build
  href: https://artifacts.apis.io/reason/packages/reason-packages.yml
  title: ''
  type: Packages
  url: packages/reason-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://reason.bot/business/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reason.bot\
- group: auth
  href: https://artifacts.apis.io/reason/authentication/reason-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reason-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reason/security/reason-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reason-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reason/security/reason-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reason-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reason.bot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reason.bot
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reason.bot/docs/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reason.bot/docs/guide
- group: company
  title: ''
  type: Blog
  url: https://reason.bot/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://reason.bot/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://reason.bot/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://reason.bot/roadmap
- group: start
  title: ''
  type: Login
  url: https://reason.bot/login
- group: start
  title: ''
  type: SignUp
  url: https://reason.bot/login
- group: operate
  title: ''
  type: Support
  url: https://reason.bot/business/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reason.bot/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reason.bot/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reason-machines
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reason.bot
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.reason.bot
- group: build
  title: ''
  type: CLI
  url: https://docs.reason.bot/docs/cli
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.reason.bot/llms.txt
- group: operate
  title: ''
  type: Contact
  url: https://reason.bot/contact
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/HvZqTfZ55P
- group: other
  title: ''
  type: X
  url: https://x.com/reasondotbot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reasonmachines
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://reason.bot/privacy-policy
created: '2026-12-23'
description: Reason (formerly Reason Machines; legal entity Ara Software, Inc., previously Ara) is a Y Combinator-backed company building Reason, an AI teammate and cloud software-engineering agent that edits code and runs commands on your repositories, your own computers and Reason cloud computers. Developers reach it through a desktop app, a CLI, Slack, an Agent Client Protocol (ACP) editor integration, a remote MCP server at mcp.reason.bot and the Reason HTTP API (v3), which opens Sessions against repositories, streams their events, and manages Reasons, Loops, automations, skills, memory, secrets, the Vault, computers and workspace event webhooks.
image: https://reason.bot/blog-covers/home-coding-agent-og.jpg
json_schemas:
- name: ComputerInspect
  property_count: 16
  slug: reason-computer-inspect
- name: ComputersList
  property_count: 6
  slug: reason-computers-list
- name: CreateSession
  property_count: 42
  slug: reason-create-session
- name: Deployment
  property_count: 22
  slug: reason-deployment
- name: ProviderOAuthLoginResponse
  property_count: 1
  slug: reason-provider-oauth-login-response
- name: Session
  property_count: 66
  slug: reason-session
jsonld:
- class_count: 120
  name: Reason Context
  property_count: 370
  slug: reason-context
layout: provider
mcp_servers:
- description: 'Reason''s one MCP server, over Streamable HTTP, exposing the same operations as the Reason HTTP API: one tool per API operation, named by the operationId, plus Reason Network tools with snake_case name'
  name: Reason MCP Server
  slug: reason-mcp-server
modified: '2026-12-23'
name: Reason
nav: Providers
network: true
overview: 'Reason publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Account API, Agent Auth API, Agent network API, and 49 more. Tagged areas include Company, AI Agents, Coding Agents, Software Engineering, and Developer Tools.


  The Reason catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reason''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 50 more developer resources.'
plans:
- name: Reason Plans Pricing
  plan_count: 21
  slug: reason-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Reason Rate Limits
  slug: reason-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Reason API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 17
  slug: reason-rules
scopes:
- name: Reason Scopes
  scope_count: 49
  slug: reason-scopes
  summary_line: 49 scopes
score:
  band: exemplar
  composite: 84.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 72.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 84.0
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 82.5
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 81.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 51
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Reason Authentication
  slug: reason-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Reason Domain Security
  slug: reason-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reason Vulnerability Disclosure
  slug: reason-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: reason-automations-and-loops
  slug: reason-automations-and-loops
  url: https://artifacts.apis.io/reason/skills/reason-automations-and-loops.md
- name: reason-event-webhooks
  slug: reason-event-webhooks
  url: https://artifacts.apis.io/reason/skills/reason-event-webhooks.md
- name: reason-invoke-connected-tool
  slug: reason-invoke-connected-tool
  url: https://artifacts.apis.io/reason/skills/reason-invoke-connected-tool.md
- name: reason-run-coding-session
  slug: reason-run-coding-session
  url: https://artifacts.apis.io/reason/skills/reason-run-coding-session.md
slug: reason
tags:
- Company
- AI Agents
- Coding Agents
- Software Engineering
- Developer Tools
- MCP
- Automation
- Cloud Computers
website: https://reason.bot
---
