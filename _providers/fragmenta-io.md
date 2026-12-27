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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: Fragmenta Agentic Access
  operation_count: 98
  slug: fragmenta-io-agentic-access
  summary_line: 98 operations · 65 acting
api_count: 1
apis:
- baseURL: https://app.fragmenta.io
  baseurl_source: declared
  description: The Fragmenta.Server API from Fragmenta, for fragmenta.server.
  name: Fragmenta Fragmenta.Server API
  slug: fragmenta-io-fragmenta-server-api
artifact_total: 20
asyncapis:
- description: ''
  name: Fragmenta Io Webhooks
  slug: fragmenta-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fragmenta-io/agentic-access/fragmenta-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fragmenta-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fragmenta-io/rate-limits/fragmenta-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fragmenta-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fragmenta-io/plans/fragmenta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fragmenta-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/rules/fragmenta-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fragmenta-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/json-ld/fragmenta-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fragmenta-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fragmenta-io/vocabulary/fragmenta-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fragmenta-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fragmenta-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/asyncapi/fragmenta-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fragmenta-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/data-model/fragmenta-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fragmenta-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/conventions/fragmenta-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fragmenta-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/lifecycle/fragmenta-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fragmenta-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/errors/fragmenta-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fragmenta-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fragmenta-io/conformance/fragmenta-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fragmenta-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/fragmenta-io/overlays/fragmenta-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fragmenta-io-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fragmenta-io/mcp/fragmenta-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fragmenta-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fragmenta-io/mcp/fragmenta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fragmenta-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fragmenta-io/well-known/fragmenta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fragmenta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fragmenta-io/hosts/fragmenta-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fragmenta-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fragmenta-io/integrations/fragmenta-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fragmenta-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fragmenta-io/vendors/fragmenta-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fragmenta-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fragmenta-io/authentication/fragmenta-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fragmenta-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fragmenta-io/security/fragmenta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fragmenta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fragmenta.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://fragmenta.io/en#precos
- group: start
  title: ''
  type: SignUp
  url: https://app.fragmenta.io/app/
- group: start
  title: ''
  type: Login
  url: https://app.fragmenta.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fragmenta.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fragmenta.io/en/privacy
created: '2026-12-25'
description: 'Fragmenta is a task and project organization app for individuals and teams, offering Kanban boards, lists, calendar and timeline views across web, desktop (Windows, macOS, Linux) and mobile apps. It is built to work with AI assistants: an MCP connector lets Claude, ChatGPT, Gemini, Grok and other AIs read boards and create, move and complete tasks, and it is listed in the Claude connector directory. Paid Personal and Team plans add unlimited AI changes, automations, webhooks and a calendar feed. The service is provided by Bruno Correa Frutuozo Servicos Administrativos LTDA, based in Tatui, Sao Paulo, Brazil.'
image: https://fragmenta.io/og/en.png
json_schemas:
- name: BoardAutomation
  property_count: 13
  slug: fragmenta-io-board-automation
- name: BoardStats
  property_count: 12
  slug: fragmenta-io-board-stats
- name: NewTask
  property_count: 11
  slug: fragmenta-io-new-task
- name: TaskChanges
  property_count: 10
  slug: fragmenta-io-task-changes
- name: TaskComment
  property_count: 16
  slug: fragmenta-io-task-comment
- name: TaskItem
  property_count: 30
  slug: fragmenta-io-task-item
jsonld:
- class_count: 91
  name: Fragmenta Io Context
  property_count: 164
  slug: fragmenta-io-context
layout: provider
mcp_servers:
- description: 'Kanban boards your AI can run: create, move, assign and comment on tasks, with teams and automation.'
  name: Fragmenta MCP Server
  slug: io-fragmenta-fragmenta
modified: '2026-12-25'
name: Fragmenta
nav: Providers
network: true
overview: 'Fragmenta publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Fragmenta.Server API. Tagged areas include Company, Project Management, Task Management, Kanban, and Productivity.


  The Fragmenta catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fragmenta''s developer surface includes authentication, pricing, signup flow, and 25 more developer resources.'
plans:
- name: Fragmenta Plans Pricing
  plan_count: 3
  slug: fragmenta-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Fragmenta Rate Limits
  slug: fragmenta-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Fragmenta API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 1
  slug: fragmenta-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 22.7
    discoverability: 68.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fragmenta Authentication
  slug: fragmenta-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fragmenta Domain Security
  slug: fragmenta-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: attach-a-file-to-a-task
  slug: fragmenta-io-attach-a-file-to-a-task
  url: https://artifacts.apis.io/fragmenta-io/skills/fragmenta-io-attach-a-file-to-a-task.md
- name: capture-tasks-from-notes
  slug: fragmenta-io-capture-tasks-from-notes
  url: https://artifacts.apis.io/fragmenta-io/skills/fragmenta-io-capture-tasks-from-notes.md
- name: send-board-events-to-a-webhook
  slug: fragmenta-io-send-board-events-to-a-webhook
  url: https://artifacts.apis.io/fragmenta-io/skills/fragmenta-io-send-board-events-to-a-webhook.md
- name: triage-overdue-tasks
  slug: fragmenta-io-triage-overdue-tasks
  url: https://artifacts.apis.io/fragmenta-io/skills/fragmenta-io-triage-overdue-tasks.md
slug: fragmenta-io
tags:
- Company
- Project Management
- Task Management
- Kanban
- Productivity
- Collaboration
- MCP
- AI Assistant
website: https://fragmenta.io/
---
