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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Elo Agentic Access
  operation_count: 6
  slug: eloai-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: 'Public, no-sign-in remote MCP server (streamable HTTP) that searches and reads every page Elo publishes on eloai.io: the app, the Elos, help, privacy, legal and developer docs. Its tools only read and'
  name: Elo MCP Server
  slug: elo-mcp-server
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Days API from Elo, for days.
  name: Elo Days API
  slug: eloai-io-days-api
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Me API from Elo, for me.
  name: Elo Me API
  slug: eloai-io-me-api
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Meals API from Elo, for meals.
  name: Elo Meals API
  slug: eloai-io-meals-api
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Sleep API from Elo, for sleep.
  name: Elo Sleep API
  slug: eloai-io-sleep-api
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Tasks API from Elo, for tasks.
  name: Elo Tasks API
  slug: eloai-io-tasks-api
- baseURL: https://api.eloai.io
  baseurl_source: declared
  description: The Workouts API from Elo, for workouts.
  name: Elo Workouts API
  slug: eloai-io-workouts-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/eloai-io/agentic-access/eloai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eloai-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eloai-io/rate-limits/eloai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eloai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eloai-io/plans/eloai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eloai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eloai-io/rules/eloai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/eloai-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/eloai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eloai-io/conventions/eloai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eloai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eloai-io/security/eloai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eloai-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://eloai.io/legal/api/
- group: design
  href: https://artifacts.apis.io/eloai-io/lifecycle/eloai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eloai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eloai-io/errors/eloai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eloai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eloai-io/conformance/eloai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eloai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eloai-io/llms/eloai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eloai-io-llms.txt
- group: other
  href: https://artifacts.apis.io/eloai-io/a2a/eloai-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eloai-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/eloai-io/mcp/eloai-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/eloai-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eloai-io/mcp/eloai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eloai-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eloai-io/well-known/eloai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eloai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eloai-io/hosts/eloai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eloai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/eloai-io/integrations/eloai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eloai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eloai-io/vendors/eloai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eloai-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://eloai.io/legal/security/
- group: auth
  href: https://artifacts.apis.io/eloai-io/authentication/eloai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eloai-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://eloai.io/
- group: auth
  href: https://artifacts.apis.io/eloai-io/security/eloai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloai-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eloai.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://eloai.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://eloai.io/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://eloai.io/support/
- group: start
  title: ''
  type: Login
  url: https://eloai.io/login/
- group: company
  title: ''
  type: Newsroom
  url: https://eloai.io/press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eloai.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eloai.io/legal/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://eloai.io/legal/subscriptions/
- group: other
  title: ''
  type: Subprocessors
  url: https://eloai.io/legal/providers/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eloai.io/legal/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://eloai.io/docs/data/
created: '2026-12-24'
description: 'Elo (Elo, Life in a Flow), published by Elo AI, is an iPhone app that runs the busy part of a person''s day: it wakes them, plans what is next, drafts replies, logs food and keeps spaces for sleep, health, food, fitness, water, mind and calendar, thinking with Apple Intelligence on the phone rather than a cloud model of its own. For developers it publishes a read-only Life OS developer API at api.eloai.io/v1, where a person creates a bearer key (prefixed elo_) in the app and opts in per scope to share their own daily summaries, sleep, meals, workouts and today''s tasks, plus a public, no-sign-in MCP server and an A2A agent at eloai.io that search and read the company''s published pages. The MCP registry listed it under the name ''PC Game Price Broker by The Company''.'
image: https://eloai.io/e2/clay/ribbon-192.png
layout: provider
mcp_servers:
- description: Remote MCP server at eloai.io over streamable HTTP; 3 tools listed.
  name: Elo MCP server
  slug: eloai
modified: '2026-12-25'
name: Elo
nav: Providers
network: true
overview: 'Elo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Days API, Me API, Meals API, and 4 more. Tagged areas include Company, Personal Productivity, Health Data, Wellness, and Mobile App.


  The Elo catalog on APIs.io includes 1 Spectral governance ruleset.


  Elo''s developer surface includes authentication, documentation, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: Elo Plans Pricing
  plan_count: 3
  slug: eloai-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Elo Rate Limits
  slug: eloai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Elo API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: eloai-io-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 12.1
      score: 33.9
      weight: 0.15
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Elo Authentication
  slug: eloai-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elo Domain Security
  slug: eloai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elo Vulnerability Disclosure
  slug: eloai-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: eloai-io-review-recent-days
  slug: eloai-io-review-recent-days
  url: https://artifacts.apis.io/eloai-io/skills/eloai-io-review-recent-days.md
slug: eloai-io
tags:
- Company
- Personal Productivity
- Health Data
- Wellness
- Mobile App
- Personal Data
- MCP
- A2A
- read-only API
- AI Assistant
website: https://eloai.io/
---
