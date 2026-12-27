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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 79.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 19
  name: Orgo Agentic Access
  operation_count: 238
  slug: orgo-agentic-access
  summary_line: 238 operations · 150 acting · 19 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote MCP server at https://www.orgo.ai/mcp (OAuth, scope mcp:tools) exposing tools to create and drive Orgo computers and manage workflows and webhooks; also available as the local stdio pack
  name: Orgo MCP Server
  slug: orgo-mcp
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: 'Account capacity: how many computers an account may run, and adding or giving back more. Residential data: what the account has left for residential IPs, and buying more from credits.'
  name: Orgo Account API
  slug: orgo-account-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Accounts an AI agent makes for itself, and the claim link a person uses to take one over.
  name: Orgo Agent accounts API
  slug: orgo-agent-accounts-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: Run an AI agent that operates a computer.
  name: Orgo Agent API
  slug: orgo-agent-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: Apps that run on a computer and come back by themselves after a reboot, a crash or a restore.
  name: Orgo Apps API
  slug: orgo-apps-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: The auth API from Orgo, for auth.
  name: Orgo Auth API
  slug: orgo-auth-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: 'Run Orgo for your clients from your own app: a workspace and scoped key each, billed to you or to them.'
  name: Orgo Clients API
  slug: orgo-clients-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Control mouse, keyboard, and execute commands
  name: Orgo Computer Actions API
  slug: orgo-computer-actions-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Start, stop, and restart computers
  name: Orgo Computer Lifecycle API
  slug: orgo-computer-lifecycle-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Provision and manage virtual computers
  name: Orgo Computers API
  slug: orgo-computers-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: The control API from Orgo, for control.
  name: Orgo Control API
  slug: orgo-control-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: Buy AI and compute credits, including over the Machine Payments Protocol.
  name: Orgo Credits API
  slug: orgo-credits-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: 'Deploy a GitHub repository to a computer: built there on every push, served at its public URL.'
  name: Orgo Deploys API
  slug: orgo-deploys-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Upload and download files
  name: Orgo Files API
  slug: orgo-files-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: 'Bill your own customers: one-off invoices paid into your connected bank account.'
  name: Orgo Invoices API
  slug: orgo-invoices-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Share an app running on a computer at an https address on orgo.dev.
  name: Orgo Public URLs API
  slug: orgo-public-urls-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: More than one desktop on a single computer. Each screen is its own X server with its own cursor and window manager, so an agent working on one cannot disturb another.
  name: Orgo Screens API
  slug: orgo-screens-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: 'Orgo’s support agent, for programs: ask how to do something in Orgo and get an answer with full URLs and copyable commands.'
  name: Orgo Support API
  slug: orgo-support-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: The system API from Orgo, for system.
  name: Orgo System API
  slug: orgo-system-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Author, build, and launch reproducible computers from templates
  name: Orgo Templates API
  slug: orgo-templates-api
- baseURL: https://www.orgo.ai
  baseurl_source: declared
  description: Be told when a workspace’s computers are made, start, stop, sleep, wake, restart, fail or are deleted.
  name: Orgo Webhooks API
  slug: orgo-webhooks-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: 'Routines that run the same way every time: a start, then steps. Make them from plain words or lines, check them, run them and follow their runs (in preview).'
  name: Orgo Workflows API
  slug: orgo-workflows-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Organize computers into named workspaces
  name: Orgo Workspaces API
  slug: orgo-workspaces-api
- baseURL: https://www.orgo.ai/api
  baseurl_source: declared
  description: Run an agent on a computer through OpenAI-compatible chat completions.
  name: Orgo Chat Completions API
  slug: orgo-chat-completions-api
artifact_total: 46
asyncapis:
- description: ''
  name: Orgo Webhooks
  slug: orgo-webhooks
common:
- group: build
  href: https://artifacts.apis.io/orgo/integrations/orgo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orgo-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/orgo/agentic-access/orgo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orgo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/orgo/rate-limits/orgo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orgo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orgo/plans/orgo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orgo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orgo/rules/orgo-rules.yml
  title: ''
  type: Spectral
  url: rules/orgo-rules.yml
- group: design
  href: https://artifacts.apis.io/orgo/json-ld/orgo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orgo-context.jsonld
- group: design
  href: https://artifacts.apis.io/orgo/vocabulary/orgo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orgo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orgo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orgo/asyncapi/orgo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orgo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/orgo/data-model/orgo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orgo-data-model.yml
- group: design
  href: https://artifacts.apis.io/orgo/components/orgo-components.yml
  title: ''
  type: Components
  url: components/orgo-components.yml
- group: build
  href: https://artifacts.apis.io/orgo/cli/orgo-cli.yml
  title: ''
  type: CLI
  url: cli/orgo-cli.yml
- group: operate
  href: https://artifacts.apis.io/orgo/changelog/orgo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orgo-changelog.yml
- group: design
  href: https://artifacts.apis.io/orgo/conventions/orgo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/orgo-conventions.yml
- group: design
  href: https://artifacts.apis.io/orgo/conventions/orgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orgo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orgo/security/orgo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orgo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orgo/scopes/orgo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orgo-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orgo.ai
- group: design
  href: https://artifacts.apis.io/orgo/lifecycle/orgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orgo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orgo/errors/orgo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orgo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orgo/errors/orgo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orgo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orgo/conformance/orgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orgo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orgo/llms/orgo-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orgo-www-llms.txt
- group: agent
  href: https://artifacts.apis.io/orgo/llms/orgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orgo-llms.txt
- group: other
  href: https://artifacts.apis.io/orgo/a2a/orgo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orgo-a2a.yml
- group: build
  href: https://artifacts.apis.io/orgo/mcp/orgo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/orgo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orgo/mcp/orgo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orgo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/orgo/well-known/orgo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orgo-security.txt
- group: agent
  href: https://artifacts.apis.io/orgo/well-known/orgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orgo-well-known.yml
- group: other
  href: https://artifacts.apis.io/orgo/hosts/orgo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orgo-hosts.yml
- group: other
  href: https://artifacts.apis.io/orgo/vendors/orgo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orgo-vendors.yml
- group: build
  href: https://artifacts.apis.io/orgo/packages/orgo-packages.yml
  title: ''
  type: SDKs
  url: packages/orgo-packages.yml
- group: build
  href: https://artifacts.apis.io/orgo/packages/orgo-packages.yml
  title: ''
  type: Packages
  url: packages/orgo-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.orgo.ai\
- group: auth
  href: https://artifacts.apis.io/orgo/authentication/orgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orgo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orgo/security/orgo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orgo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orgo/security/orgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orgo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orgo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orgo.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orgo.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.orgo.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.orgo.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.orgo.ai/guides/pricing
- group: start
  title: ''
  type: Login
  url: https://www.orgo.ai/start
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orgo.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orgo.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.orgo.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrgoAI
- group: other
  title: ''
  type: Subprocessors
  url: https://www.orgo.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://www.orgo.ai/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.orgo.ai/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.orgo.ai/privacy
created: '2026-12-23'
description: 'Orgo (Organic Intelligence, Inc., backed by Y Combinator) provides cloud computers for AI agents: full Linux and Windows desktops that stay on around the clock and are controlled by API or MCP. Agents can create, start, stop, clone, fork and resize computers, take screenshots, click, type, run bash and Python, move files, open public URLs, build reproducible templates, run workflows and receive webhooks. Orgo ships a hosted OAuth MCP server, a CLI, Python and TypeScript SDKs and a Claude Code skill.'
image: https://www.orgo.ai/favicon.ico
json_schemas:
- name: AccountCapacity
  property_count: 17
  slug: orgo-account-capacity
- name: Computer
  property_count: 41
  slug: orgo-computer
- name: CreateComputerRequest
  property_count: 16
  slug: orgo-create-computer-request
- name: CreateComputer
  property_count: 14
  slug: orgo-create-computer
- name: DeployProject
  property_count: 26
  slug: orgo-deploy-project
- name: Deployment
  property_count: 20
  slug: orgo-deployment
- name: Invoice
  property_count: 21
  slug: orgo-invoice
- name: ResidentialData
  property_count: 16
  slug: orgo-residential-data
- name: ResidentialProxyStatus
  property_count: 9
  slug: orgo-residential-proxy-status
- name: ResizeLimits
  property_count: 18
  slug: orgo-resize-limits
jsonld:
- class_count: 112
  name: Orgo Context
  property_count: 408
  slug: orgo-context
layout: provider
mcp_servers:
- description: 'Orgo''s hosted MCP server for creating and driving cloud Linux/Windows computers (screenshots, mouse, keyboard, bash, Python, files, screens), and managing workflows and webhooks. A local stdio server '
  name: Orgo MCP server
  slug: orgo-mcp-server
modified: '2026-12-23'
name: Orgo
nav: Providers
network: true
overview: 'Orgo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, Agent accounts API, Agent API, and 21 more. Tagged areas include AI Agents, Virtual Desktops, Computer Use, Cloud Computing, and MCP.


  The Orgo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Orgo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 46 more developer resources.'
plans:
- name: Orgo Plans Pricing
  plan_count: 5
  slug: orgo-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 12
  name: Orgo Rate Limits
  slug: orgo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Orgo API Rules
  rule_count: 64
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 16
  slug: orgo-rules
scopes:
- name: Orgo Scopes
  scope_count: 1
  slug: orgo-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 75.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 79.1
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.6
      total: 23
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Orgo Authentication
  slug: orgo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Orgo Domain Security
  slug: orgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orgo Vulnerability Disclosure
  slug: orgo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: orgo-computer
  slug: orgo-computer
  url: https://artifacts.apis.io/orgo/skills/orgo-computer.md
slug: orgo
tags:
- AI Agents
- Virtual Desktops
- Computer Use
- Cloud Computing
- MCP
- Automation
- Developer Tools
website: https://www.orgo.ai
---
