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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Forfeit Agentic Access
  operation_count: 7
  slug: overlord-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP with OAuth sign-in) that lets AI assistants such as Claude and ChatGPT list goals, submit evidence, request skips, edits, deletions and appeals, manage reminders, me
  name: Forfeit MCP Server
  slug: forfeit-mcp
- baseURL: https://api.forfeit.app
  baseurl_source: declared
  description: The Actions API from Forfeit, for actions.
  name: Forfeit Actions API
  slug: overlord-actions-api
- baseURL: https://api.forfeit.app
  baseurl_source: declared
  description: The Ai API from Forfeit, for ai.
  name: Forfeit AI API
  slug: overlord-ai-api
- baseURL: https://api.forfeit.app
  baseurl_source: declared
  description: The Capabilities API from Forfeit, for capabilities.
  name: Forfeit Capabilities API
  slug: overlord-capabilities-api
- baseURL: https://api.forfeit.app
  baseurl_source: declared
  description: The Health API from Forfeit, for health.
  name: Forfeit Health API
  slug: overlord-health-api
- baseURL: https://api.forfeit.app
  baseurl_source: declared
  description: The .well Known API from Forfeit, for .well known.
  name: Forfeit .well Known API
  slug: overlord-well-known-api
artifact_total: 20
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/joshmitchell99/overlord-mac-app/releases/latest/download/Overlord.dmg
- group: agent
  href: https://artifacts.apis.io/overlord/agentic-access/overlord-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overlord-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/overlord/rate-limits/overlord-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overlord-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overlord/plans/overlord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overlord-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overlord/rules/overlord-rules.yml
  title: ''
  type: Spectral
  url: rules/overlord-rules.yml
- group: design
  href: https://artifacts.apis.io/overlord/json-ld/overlord-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/overlord-context.jsonld
- group: design
  href: https://artifacts.apis.io/overlord/vocabulary/overlord-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/overlord-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/overlord/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/overlord/data-model/overlord-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overlord-data-model.yml
- group: design
  href: https://artifacts.apis.io/overlord/conventions/overlord-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/overlord-conventions.yml
- group: design
  href: https://artifacts.apis.io/overlord/conventions/overlord-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overlord-conventions.yml
- group: auth
  href: https://artifacts.apis.io/overlord/scopes/overlord-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/overlord-scopes.yml
- group: design
  href: https://artifacts.apis.io/overlord/lifecycle/overlord-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overlord-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overlord/errors/overlord-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overlord-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overlord/conformance/overlord-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overlord-conformance.yml
- group: agent
  href: https://artifacts.apis.io/overlord/llms/overlord-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overlord-llms.txt
- group: build
  href: https://artifacts.apis.io/overlord/mcp/overlord-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/overlord-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/overlord/mcp/overlord-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overlord-mcp.yml
- group: agent
  href: https://artifacts.apis.io/overlord/well-known/overlord-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overlord-well-known.yml
- group: other
  href: https://artifacts.apis.io/overlord/hosts/overlord-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overlord-hosts.yml
- group: build
  href: https://artifacts.apis.io/overlord/integrations/overlord-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/overlord-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/overlord/vendors/overlord-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overlord-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overlord/authentication/overlord-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overlord-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.forfeit.app/
- group: auth
  href: https://artifacts.apis.io/overlord/security/overlord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overlord-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.forfeit.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.forfeit.app/docs/developer-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forfeit.app/pricing
- group: start
  title: ''
  type: Login
  url: https://account.forfeit.app/login
- group: operate
  title: ''
  type: Support
  url: https://www.forfeit.app/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forfeit.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forfeit.app/terms-and-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.forfeit.app/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.forfeit.app/privacy-policy
created: '2026-12-23'
description: Forfeit Inc. (the Y Combinator-backed company listed as Overlord; www.overlord.app serves the Forfeit site) makes Forfeit, a habit-contract app where users set a task, a deadline and a money stake, submit photo, video or automatic proof, and are charged if they miss. Overlord is the AI accountability coach inside Forfeit. Premium and Pro subscribers can reach their account through the Forfeit Developer API at api.forfeit.app (personal access tokens or OAuth, scoped actions for goals, evidence, appeals, reminders, messaging and app blocking) and through a remote MCP server at mcp.forfeit.app/connect for ChatGPT, Claude and other MCP clients.
image: https://www.forfeit.app/og-image.jpg
json_schemas:
- name: ActionBody
  property_count: 1
  slug: overlord-action-body
- name: AIRequestBody
  property_count: 1
  slug: overlord-airequest-body
jsonld:
- class_count: 4
  name: Overlord Context
  property_count: 8
  slug: overlord-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.forfeit.app requiring OAuth; 25 tools listed.
  name: Forfeit MCP Server
  slug: forfeit-mcp-server
modified: '2026-12-23'
name: Forfeit
nav: Providers
network: true
overview: 'Forfeit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Actions API, AI API, Capabilities API, and 3 more. Tagged areas include Company, Habits, Productivity, Accountability, and Artificial Intelligence.


  The Forfeit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Forfeit''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 28 more developer resources.'
plans:
- name: Forfeit Plans Pricing
  plan_count: 2
  slug: overlord-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Forfeit Rate Limits
  slug: overlord-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Forfeit API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: overlord-rules
scopes:
- name: Forfeit Scopes
  scope_count: 8
  slug: overlord-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Forfeit Authentication
  slug: overlord-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Forfeit Domain Security
  slug: overlord-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: forfeit-queue-overlord-request
  slug: forfeit-queue-overlord-request
  url: https://artifacts.apis.io/overlord/skills/forfeit-queue-overlord-request.md
- name: forfeit-request-skip-or-appeal
  slug: forfeit-request-skip-or-appeal
  url: https://artifacts.apis.io/overlord/skills/forfeit-request-skip-or-appeal.md
- name: forfeit-submit-goal-evidence
  slug: forfeit-submit-goal-evidence
  url: https://artifacts.apis.io/overlord/skills/forfeit-submit-goal-evidence.md
slug: overlord
tags:
- Company
- Habits
- Productivity
- Accountability
- Artificial Intelligence
- MCP
- Consumer
- Y Combinator
website: https://www.forfeit.app/
---
