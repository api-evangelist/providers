---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: Roma Agentic Access
  operation_count: 45
  slug: roma-agentic-access
  summary_line: 45 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Model Context Protocol server over Streamable HTTP that gives any AI chat the person''s Roma workspace: lists, items, search, chats, sharing, trash, automations, triggers and agents. OAuth 2.1 a'
  name: Roma MCP Server
  slug: roma-mcp-server
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Agents API from Roma, for agents.
  name: Roma Agents API
  slug: roma-agents-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Automations API from Roma, for automations.
  name: Roma Automations API
  slug: roma-automations-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Chats API from Roma, for chats.
  name: Roma Chats API
  slug: roma-chats-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Context API from Roma, for context.
  name: Roma Context API
  slug: roma-context-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Items API from Roma, for items.
  name: Roma Items API
  slug: roma-items-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Lists API from Roma, for lists.
  name: Roma Lists API
  slug: roma-lists-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Memory API from Roma, for memory.
  name: Roma Memory API
  slug: roma-memory-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Search API from Roma, for search.
  name: Roma Search API
  slug: roma-search-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Sharing API from Roma, for sharing.
  name: Roma Sharing API
  slug: roma-sharing-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Trash API from Roma, for trash.
  name: Roma Trash API
  slug: roma-trash-api
- baseURL: https://api.roma.app
  baseurl_source: declared
  description: The Triggers API from Roma, for triggers.
  name: Roma Triggers API
  slug: roma-triggers-api
artifact_total: 26
asyncapis:
- description: ''
  name: Roma Webhooks
  slug: roma-webhooks
common:
- group: design
  href: https://artifacts.apis.io/roma/asyncapi/roma-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roma-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/roma/agentic-access/roma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roma-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/roma/rate-limits/roma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roma-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/roma/rules/roma-rules.yml
  title: ''
  type: Spectral
  url: rules/roma-rules.yml
- group: design
  href: https://artifacts.apis.io/roma/json-ld/roma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roma-context.jsonld
- group: design
  href: https://artifacts.apis.io/roma/vocabulary/roma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roma-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roma/data-model/roma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roma-data-model.yml
- group: build
  href: https://artifacts.apis.io/roma/cli/roma-cli.yml
  title: ''
  type: CLI
  url: cli/roma-cli.yml
- group: operate
  href: https://artifacts.apis.io/roma/changelog/roma-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roma-changelog.yml
- group: design
  href: https://artifacts.apis.io/roma/conventions/roma-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/roma-conventions.yml
- group: design
  href: https://artifacts.apis.io/roma/conventions/roma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roma-conventions.yml
- group: auth
  href: https://artifacts.apis.io/roma/authentication/roma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roma/scopes/roma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/roma-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://roma.app/developers/changelog
- group: design
  href: https://artifacts.apis.io/roma/lifecycle/roma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/roma-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/roma/errors/roma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roma/conformance/roma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roma/llms/roma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roma-llms.txt
- group: build
  href: https://artifacts.apis.io/roma/mcp/roma-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/roma-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/roma/mcp/roma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/roma/well-known/roma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roma-well-known.yml
- group: other
  href: https://artifacts.apis.io/roma/hosts/roma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/roma-hosts.yml
- group: build
  href: https://artifacts.apis.io/roma/integrations/roma-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/roma-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/roma/vendors/roma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/roma-vendors.yml
- group: build
  href: https://artifacts.apis.io/roma/packages/roma-packages.yml
  title: ''
  type: SDKs
  url: packages/roma-packages.yml
- group: build
  href: https://artifacts.apis.io/roma/packages/roma-packages.yml
  title: ''
  type: Packages
  url: packages/roma-packages.yml
- group: auth
  href: https://artifacts.apis.io/roma/security/roma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roma.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roma.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://roma.app/developers/guides
- group: docs
  title: ''
  type: APIReference
  url: https://roma.app/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://roma.app/developers/connect
- group: operate
  title: ''
  type: HelpCenter
  url: https://roma.app/learn
- group: start
  title: ''
  type: Login
  url: https://roma.app/auth
- group: company
  title: ''
  type: Newsroom
  url: https://roma.app/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roma.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roma.app/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/romaromahq
- group: other
  title: ''
  type: X
  url: https://x.com/romaromahq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@romaromahq
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/romaromahq/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://roma.app/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://roma.app/privacy
created: '2026-12-23'
description: Roma is an AI task app, backed by Y Combinator, where a person keeps lists, items and automations on the web, a Mac and an iPhone. Its developer program exposes the same workspace to AI agents through a remote Model Context Protocol server at api.roma.app/mcp (OAuth 2.1 with dynamic client registration, or a roma_ API key) and a REST API at api.roma.app/api/v1 with a published OpenAPI document, covering lists, items, search, chats, sharing, trash, automations, triggers and signed Standard Webhooks event delivery.
image: https://roma.app/social/home.jpg
jsonld:
- class_count: 1
  name: Roma Context
  property_count: 2
  slug: roma-context
layout: provider
mcp_servers:
- description: 'Roma''s own hosted MCP server. The tool list is the provider''s published reference, which it states is generated from the server''s live registration (tools/list). We did not call tools/list: the endpoi'
  name: Roma MCP Server
  slug: roma-mcp-server
modified: '2026-12-23'
name: Roma
nav: Providers
network: true
overview: 'Roma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Automations API, Chats API, and 9 more. Tagged areas include Company, Productivity, Task Management, AI Agents, and MCP.


  The Roma catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Roma''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, YouTube channel, and 37 more developer resources.'
plans:
- name: Roma Plans Pricing
  plan_count: 0
  slug: roma-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Roma Rate Limits
  slug: roma-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Roma API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: roma-rules
scopes:
- name: Roma Scopes
  scope_count: 4
  slug: roma-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 55.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 76.7
    discoverability: 76.7
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 66.7
security:
- kind: authentication
  name: Roma Authentication
  slug: roma-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Roma Domain Security
  slug: roma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: roma-capture-tasks
  slug: roma-capture-tasks
  url: https://artifacts.apis.io/roma/skills/roma-capture-tasks.md
- name: roma-react-to-changes
  slug: roma-react-to-changes
  url: https://artifacts.apis.io/roma/skills/roma-react-to-changes.md
- name: roma-skill
  slug: roma-skill
  url: https://artifacts.apis.io/roma/skills/roma-skill.md
- name: roma-undo-a-change
  slug: roma-undo-a-change
  url: https://artifacts.apis.io/roma/skills/roma-undo-a-change.md
slug: roma
tags:
- Company
- Productivity
- Task Management
- AI Agents
- MCP
- Automation
- Notes
- Webhook
website: https://roma.app
---
