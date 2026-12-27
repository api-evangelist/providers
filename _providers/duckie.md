---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Duckie Agentic Access
  operation_count: 13
  slug: duckie-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Agent configuration data.
  name: Duckie Agents API
  slug: duckie-agents-api
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Escalation and restriction guardrails.
  name: Duckie Guardrails API
  slug: duckie-guardrails-api
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Published guidelines.
  name: Duckie Guidelines API
  slug: duckie-guidelines-api
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Published, non-deleted runbooks.
  name: Duckie Runbooks API
  slug: duckie-runbooks-api
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Run history, run detail, and run filter helpers.
  name: Duckie Runs API
  slug: duckie-runs-api
- baseURL: https://app.useduckie.ai
  baseurl_source: declared
  description: Built-in, app, custom, and MCP tools available to the organization.
  name: Duckie Tools API
  slug: duckie-tools-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/duckie/agentic-access/duckie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duckie-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/duckie/rate-limits/duckie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duckie-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/duckie/rules/duckie-rules.yml
  title: ''
  type: Spectral
  url: rules/duckie-rules.yml
- group: design
  href: https://artifacts.apis.io/duckie/json-ld/duckie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duckie-context.jsonld
- group: design
  href: https://artifacts.apis.io/duckie/vocabulary/duckie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duckie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duckie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duckie/data-model/duckie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duckie-data-model.yml
- group: design
  href: https://artifacts.apis.io/duckie/conventions/duckie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duckie-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://duckie.ai/security
- group: auth
  href: https://artifacts.apis.io/duckie/scopes/duckie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duckie-scopes.yml
- group: operate
  href: https://artifacts.apis.io/duckie/lifecycle/duckie-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/duckie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duckie/lifecycle/duckie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duckie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duckie/errors/duckie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duckie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duckie/conformance/duckie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duckie-conformance.yml
- group: other
  href: https://artifacts.apis.io/duckie/overlays/duckie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duckie-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/duckie/llms/duckie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duckie-llms.txt
- group: other
  href: https://artifacts.apis.io/duckie/a2a/duckie-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/duckie-a2a.yml
- group: build
  href: https://artifacts.apis.io/duckie/mcp/duckie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/duckie-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/duckie/mcp/duckie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duckie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/duckie/well-known/duckie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duckie-well-known.yml
- group: other
  href: https://artifacts.apis.io/duckie/hosts/duckie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duckie-hosts.yml
- group: build
  href: https://artifacts.apis.io/duckie/integrations/duckie-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/duckie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duckie/vendors/duckie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duckie-vendors.yml
- group: auth
  href: https://artifacts.apis.io/duckie/authentication/duckie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duckie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duckie/security/duckie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/duckie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/duckie/security/duckie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duckie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duckie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.duckie.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.duckie.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.duckie.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://duckie.ai/blog
- group: company
  title: ''
  type: About
  url: https://duckie.ai/about
- group: build
  title: ''
  type: Integrations
  url: https://duckie.ai/integrations
- group: auth
  title: ''
  type: Security
  url: https://duckie.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useduckie.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@duckie.ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/duckie
- group: start
  title: ''
  type: SignUp
  url: https://app.duckie.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.useduckie.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duckie.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duckie.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duckie-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/duckie_ai
created: '2026-12-15'
description: Duckie (Duckie AI, a Y Combinator-backed company) builds AI support agents that resolve customer support tickets end to end. Duckie learns from a team's knowledge base and past support conversations to deliver instant, accurate responses around the clock, with agents, tools, guardrails and quality control configured in the Duckie app. The Duckie API at app.useduckie.ai exposes a REST API under /api/v1 for exporting run history, analyzing tool usage and syncing agent configuration, plus an MCP endpoint at /api/mcp for MCP clients.
image: https://duckie.ai/og-image.png
json_schemas:
- name: AgentListResponse
  property_count: 2
  slug: duckie-agent-list-response
- name: GuardrailListResponse
  property_count: 2
  slug: duckie-guardrail-list-response
- name: GuidelineListResponse
  property_count: 2
  slug: duckie-guideline-list-response
- name: RunListResponse
  property_count: 2
  slug: duckie-run-list-response
- name: RunbookListResponse
  property_count: 2
  slug: duckie-runbook-list-response
- name: ToolListResponse
  property_count: 2
  slug: duckie-tool-list-response
jsonld:
- class_count: 45
  name: Duckie Context
  property_count: 106
  slug: duckie-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.useduckie.ai over streamable HTTP requiring OAuth; 9 tools listed.
  name: Duckie MCP Endpoint
  slug: duckie-customer-api
modified: '2026-12-15'
name: Duckie
nav: Providers
network: true
overview: 'Duckie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Guardrails API, Guidelines API, and 3 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Help Desk.


  The Duckie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Duckie''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 36 more developer resources.'
plans:
- name: Duckie Plans Pricing
  plan_count: 0
  slug: duckie-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 7
  name: Duckie Rate Limits
  slug: duckie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Duckie API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: duckie-rules
scopes:
- name: Duckie Scopes
  scope_count: 8
  slug: duckie-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 15.1
      score: 37.1
      weight: 0.15
    base: 52.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Duckie Authentication
  slug: duckie-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Duckie Domain Security
  slug: duckie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Duckie Trust Center
  slug: duckie-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: audit-tool-usage
  slug: duckie-audit-tool-usage
  url: https://artifacts.apis.io/duckie/skills/duckie-audit-tool-usage.md
- name: review-run-history
  slug: duckie-review-run-history
  url: https://artifacts.apis.io/duckie/skills/duckie-review-run-history.md
- name: sync-agent-configuration
  slug: duckie-sync-agent-configuration
  url: https://artifacts.apis.io/duckie/skills/duckie-sync-agent-configuration.md
slug: duckie
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Help Desk
- MCP
- Automation
website: https://duckie.ai/
---
