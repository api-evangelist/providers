---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Pndr Agentic Access
  operation_count: 72
  slug: pndr-io-agentic-access
  summary_line: 72 operations · 41 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, stateless) exposing tools for ideas, checklists, lists, habits, thoughts, logs, packages, stocks, tags, comments, attachments, the daily dashboard and search. OAuth
  name: Pndr MCP Server
  slug: pndr-mcp-server
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Chronological feed of recent user-visible events
  name: Pndr Activity API
  slug: pndr-io-activity-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: File attachments on ideas
  name: Pndr Attachments API
  slug: pndr-io-attachments-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Bot-tracked tasks (ideas tagged bot) that are blocked or in progress
  name: Pndr Bots API
  slug: pndr-io-bots-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Google Calendar integration (browser session only, no tokens)
  name: Pndr Calendar API
  slug: pndr-io-calendar-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Checklist items within ideas
  name: Pndr Checklist API
  slug: pndr-io-checklist-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Comments on ideas
  name: Pndr Comments API
  slug: pndr-io-comments-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Today and patterns endpoints
  name: Pndr Dashboard API
  slug: pndr-io-dashboard-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Daily/weekly habit tracking
  name: Pndr Habits API
  slug: pndr-io-habits-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Idea/task management
  name: Pndr Ideas API
  slug: pndr-io-ideas-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Bot and system entries, kept apart from the Thoughts journal
  name: Pndr Logs API
  slug: pndr-io-logs-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Package delivery tracking
  name: Pndr Packages API
  slug: pndr-io-packages-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Keyword and fuzzy search across ideas, comments, checklist items, lists, list items and thoughts
  name: Pndr Search API
  slug: pndr-io-search-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: User settings
  name: Pndr Settings API
  slug: pndr-io-settings-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Sports team tracking
  name: Pndr Sports API
  slug: pndr-io-sports-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Tag management
  name: Pndr Tags API
  slug: pndr-io-tags-api
- baseURL: https://pndr.io/api
  baseurl_source: declared
  description: Journal entries
  name: Pndr Thoughts API
  slug: pndr-io-thoughts-api
artifact_total: 33
common:
- group: build
  href: https://artifacts.apis.io/pndr-io/integrations/pndr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pndr-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/pndr-io/agentic-access/pndr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pndr-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pndr-io/plans/pndr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pndr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/rules/pndr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pndr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/json-ld/pndr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pndr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pndr-io/vocabulary/pndr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pndr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pndr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/data-model/pndr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pndr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/conventions/pndr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pndr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pndr-io/scopes/pndr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pndr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/errors/pndr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pndr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pndr-io/conformance/pndr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pndr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pndr-io/llms/pndr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pndr-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pndr-io/mcp/pndr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pndr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pndr-io/mcp/pndr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pndr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pndr-io/well-known/pndr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pndr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pndr-io/hosts/pndr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pndr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pndr-io/vendors/pndr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pndr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pndr-io/authentication/pndr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pndr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pndr-io/security/pndr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pndr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pndr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pndr.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pndr.io/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://pndr.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pndr.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://pndr.io/login
- group: start
  title: ''
  type: Login
  url: https://pndr.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pndr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pndr.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pndr.io/privacy
created: '2026-12-25'
description: 'Pndr is a private personal productivity hub: ideas and tasks with checklists and due dates, a journal of thoughts, habits with streaks, lists, package tracking, a stock watchlist, RSS news feeds, sports teams, Google Calendar sync and a built-in AI copilot in one dashboard, with content encrypted at rest and optionally locked behind a PIN. Pndr runs a remote MCP server at https://pndr.io/mcp (OAuth 2.1 with PKCE and dynamic client registration) so Claude and other MCP clients can manage everything in conversation, and publishes a REST API with an OpenAPI reference for the same operations.'
image: https://pndr.io/icon-512.png
json_schemas:
- name: ActivityEvent
  property_count: 10
  slug: pndr-io-activity-event
- name: CalendarEvent
  property_count: 13
  slug: pndr-io-calendar-event
- name: Habit
  property_count: 13
  slug: pndr-io-habit
- name: Idea
  property_count: 14
  slug: pndr-io-idea
- name: Log
  property_count: 6
  slug: pndr-io-log
- name: Package
  property_count: 11
  slug: pndr-io-package
jsonld:
- class_count: 14
  name: Pndr Io Context
  property_count: 62
  slug: pndr-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pndr.io requiring OAuth; 71 tools listed.
  name: Pndr MCP server
  slug: pndr-mcp-server
modified: '2026-12-25'
name: Pndr
nav: Providers
network: true
overview: 'Pndr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Activity API, Attachments API, Bots API, and 14 more. Tagged areas include Productivity, Task Management, Habit Tracking, Journaling, and MCP.


  The Pndr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pndr''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Pndr Plans Pricing
  plan_count: 2
  slug: pndr-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Pndr Rate Limits
  slug: pndr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Pndr API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: pndr-io-rules
scopes:
- name: Pndr Scopes
  scope_count: 27
  slug: pndr-io-scopes
  summary_line: 27 scopes
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pndr Authentication
  slug: pndr-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Pndr Domain Security
  slug: pndr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pndr
  slug: pndr
  url: https://artifacts.apis.io/pndr-io/skills/pndr.md
slug: pndr-io
tags:
- Productivity
- Task Management
- Habit Tracking
- Journaling
- MCP
- Personal Information Management
- Calendar
website: https://pndr.io/
---
