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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Habit Pocket Agentic Access
  operation_count: 15
  slug: habitpocket-io-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 2
apis:
- description: Hosted remote MCP server speaking standard MCP over HTTP that lets Claude, ChatGPT and other MCP-capable assistants read a user's habits, entries and stats, log and clear daily values, write notes, cr
  name: Habit Pocket MCP Server
  slug: habit-pocket-mcp-server
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicAccount API from Habit Pocket, for publicaccount.
  name: Habit Pocket Public Account API
  slug: habitpocket-io-publicaccount-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicCharts API from Habit Pocket, for publiccharts.
  name: Habit Pocket Public Charts API
  slug: habitpocket-io-publiccharts-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicEntries API from Habit Pocket, for publicentries.
  name: Habit Pocket Public Entries API
  slug: habitpocket-io-publicentries-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicHabits API from Habit Pocket, for publichabits.
  name: Habit Pocket Public Habits API
  slug: habitpocket-io-publichabits-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicLayout API from Habit Pocket, for publiclayout.
  name: Habit Pocket Public Layout API
  slug: habitpocket-io-publiclayout-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicSections API from Habit Pocket, for publicsections.
  name: Habit Pocket Public Sections API
  slug: habitpocket-io-publicsections-api
- baseURL: https://api.habitpocket.io
  baseurl_source: declared
  description: The PublicStats API from Habit Pocket, for publicstats.
  name: Habit Pocket Public Stats API
  slug: habitpocket-io-publicstats-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/habitpocket-io/agentic-access/habitpocket-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/habitpocket-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/habitpocket-io/rate-limits/habitpocket-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/habitpocket-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/habitpocket-io/plans/habitpocket-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/habitpocket-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/rules/habitpocket-io-rules.yml
  title: ''
  type: Spectral
  url: rules/habitpocket-io-rules.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/json-ld/habitpocket-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/habitpocket-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/habitpocket-io/vocabulary/habitpocket-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/habitpocket-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/habitpocket-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/data-model/habitpocket-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/habitpocket-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/conventions/habitpocket-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/habitpocket-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/conventions/habitpocket-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/habitpocket-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/habitpocket-io/scopes/habitpocket-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/habitpocket-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/lifecycle/habitpocket-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/habitpocket-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/errors/habitpocket-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/habitpocket-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/habitpocket-io/conformance/habitpocket-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/habitpocket-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/habitpocket-io/overlays/habitpocket-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/habitpocket-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/habitpocket-io/llms/habitpocket-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/habitpocket-io-llms.txt
- group: build
  href: https://artifacts.apis.io/habitpocket-io/mcp/habitpocket-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/habitpocket-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/habitpocket-io/mcp/habitpocket-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/habitpocket-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/habitpocket-io/well-known/habitpocket-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/habitpocket-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/habitpocket-io/hosts/habitpocket-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/habitpocket-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/habitpocket-io/integrations/habitpocket-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/habitpocket-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/habitpocket-io/vendors/habitpocket-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/habitpocket-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/habitpocket-io/authentication/habitpocket-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/habitpocket-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://habitpocket.io/
- group: auth
  href: https://artifacts.apis.io/habitpocket-io/security/habitpocket-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habitpocket-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://habitpocket.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://habitpocket.io/api/
- group: company
  title: ''
  type: Blog
  url: https://habitpocket.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://habitpocket.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://habitpocket.io/#pricing
- group: other
  title: ''
  type: Features
  url: https://habitpocket.io/features/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://habitpocket.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://habitpocket.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://habitpocket.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://habitpocket.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://habitpocket.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://habitpocket.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://habitpocket.io/privacy/
created: '2026-12-25'
description: Habit Pocket is a privacy-first habit tracker for iPhone and the web that logs checkmarks, numbers, times of day and moods side by side in one grid, so people can see what their habits do to their sleep, mood and energy, with no gamification or social feed. Pro accounts get a public REST API at api.habitpocket.io for reading habits, entries and server-computed stats, logging daily values, creating and editing habits, reordering sections and adding dashboard charts with an API key, and a hosted remote MCP server at api.habitpocket.io/mcp (OAuth or API key) that exposes the same contract to Claude, ChatGPT and other MCP clients.
image: https://habitpocket.io/og.png
json_schemas:
- name: CreatePublicChartRequest
  property_count: 6
  slug: habitpocket-io-create-public-chart-request
- name: CreatePublicHabitRequest
  property_count: 17
  slug: habitpocket-io-create-public-habit-request
- name: PublicChartModel
  property_count: 8
  slug: habitpocket-io-public-chart-model
- name: PublicHabitModel
  property_count: 22
  slug: habitpocket-io-public-habit-model
- name: PublicStatsModel
  property_count: 10
  slug: habitpocket-io-public-stats-model
- name: UpdatePublicHabitRequest
  property_count: 14
  slug: habitpocket-io-update-public-habit-request
jsonld:
- class_count: 23
  name: Habitpocket Io Context
  property_count: 64
  slug: habitpocket-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.habitpocket.io over HTTP requiring OAuth; 18 tools listed.
  name: Habit Pocket MCP Server
  slug: habit-pocket
modified: '2026-12-25'
name: Habit Pocket
nav: Providers
network: true
overview: 'Habit Pocket publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Public Account API, Public Charts API, Public Entries API, and 5 more. Tagged areas include Company, Habit Tracking, Personal Productivity, Health and Wellness, and Quantified Self.


  The Habit Pocket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Habit Pocket''s developer surface includes authentication, documentation, API reference, engineering blog, support, pricing, and 32 more developer resources.'
plans:
- name: Habit Pocket Plans Pricing
  plan_count: 2
  slug: habitpocket-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Habit Pocket Rate Limits
  slug: habitpocket-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Habit Pocket API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: habitpocket-io-rules
scopes:
- name: Habit Pocket Scopes
  scope_count: 1
  slug: habitpocket-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 12.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Habit Pocket Authentication
  slug: habitpocket-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Habit Pocket Domain Security
  slug: habitpocket-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: habitpocket-io-create-habit-and-chart
  slug: habitpocket-io-create-habit-and-chart
  url: https://artifacts.apis.io/habitpocket-io/skills/habitpocket-io-create-habit-and-chart.md
- name: habitpocket-io-log-todays-habits
  slug: habitpocket-io-log-todays-habits
  url: https://artifacts.apis.io/habitpocket-io/skills/habitpocket-io-log-todays-habits.md
- name: habitpocket-io-weekly-review
  slug: habitpocket-io-weekly-review
  url: https://artifacts.apis.io/habitpocket-io/skills/habitpocket-io-weekly-review.md
slug: habitpocket-io
tags:
- Company
- Habit Tracking
- Personal Productivity
- Health and Wellness
- Quantified Self
- MCP
- REST API
website: https://habitpocket.io/
---
