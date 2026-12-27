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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server that gives a signed-in coding agent read access to a workspace''s verified customer knowledge: resolve which customer a task is about, load quoted context for the task, search across '
  name: OpenScaffold MCP Server (osm)
  slug: openscaffold-mcp
- baseURL: https://app.openscaffold.ai
  baseurl_source: declared
  description: HTTPS endpoint for pushing customer records (messages, tickets, notes) from an in-house CRM, support desk or call system into an OpenScaffold workspace with a bearer push token. Resending is safe; rec
  name: OpenScaffold Custom Source API
  slug: openscaffold-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/openscaffold/rate-limits/openscaffold-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openscaffold-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openscaffold/plans/openscaffold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openscaffold-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/rules/openscaffold-rules.yml
  title: ''
  type: Spectral
  url: rules/openscaffold-rules.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/vocabulary/openscaffold-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openscaffold-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openscaffold/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/conventions/openscaffold-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/openscaffold-conventions.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/conventions/openscaffold-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openscaffold-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openscaffold/authentication/openscaffold-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openscaffold-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openscaffold/scopes/openscaffold-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openscaffold-scopes.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/errors/openscaffold-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openscaffold-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openscaffold/conformance/openscaffold-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openscaffold-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openscaffold/llms/openscaffold-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openscaffold-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/openscaffold/llms/openscaffold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openscaffold-llms.txt
- group: other
  href: https://artifacts.apis.io/openscaffold/a2a/openscaffold-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openscaffold-a2a.yml
- group: build
  href: https://artifacts.apis.io/openscaffold/mcp/openscaffold-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/openscaffold-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openscaffold/mcp/openscaffold-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openscaffold-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openscaffold/well-known/openscaffold-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openscaffold-well-known.yml
- group: other
  href: https://artifacts.apis.io/openscaffold/hosts/openscaffold-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openscaffold-hosts.yml
- group: build
  href: https://artifacts.apis.io/openscaffold/integrations/openscaffold-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openscaffold-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openscaffold/vendors/openscaffold-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openscaffold-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://openscaffold.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openscaffold.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openscaffold.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openscaffold.ai/mcp-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://openscaffold.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://openscaffold.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://openscaffold.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openscaffold.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openscaffold.ai/privacy
- group: auth
  href: https://artifacts.apis.io/openscaffold/security/openscaffold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openscaffold-domain-security.yml
created: '2026-12-09'
description: 'OpenScaffold (by Sigma) gives deployment teams agents that know the customer: it reads every call, email, ticket and document from tools such as Slack, Linear, Notion, Google Drive and HubSpot, keeps what each customer said quoted word for word, turns it into cited plans, and briefs coding agents (Claude Code, Codex, Cursor) through its remote osm MCP server. A custom-source HTTPS endpoint lets teams push records from in-house systems.'
layout: provider
mcp_servers:
- description: Remote MCP server at app.openscaffold.ai over streamable HTTP requiring OAuth; 7 tools listed.
  name: OpenScaffold MCP server (osm)
  slug: osm
modified: '2026-12-09'
name: OpenScaffold
nav: Providers
network: true
overview: 'OpenScaffold is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Custom Source API, and 1 more. Tagged areas include Deployment, AI Agents, Customer Intelligence, MCP, and Developer Tools.


  The OpenScaffold catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenScaffold''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: OpenScaffold Plans Pricing
  plan_count: 2
  slug: openscaffold-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 7
  name: OpenScaffold Rate Limits
  slug: openscaffold-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: OpenScaffold API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: openscaffold-rules
scopes:
- name: OpenScaffold Scopes
  scope_count: 7
  slug: openscaffold-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 39.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 14.3
    developer_ergonomics: 51.2
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 41.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenScaffold Authentication
  slug: openscaffold-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OpenScaffold Domain Security
  slug: openscaffold-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: push-custom-source-records
  slug: openscaffold-push-custom-source-records
  url: https://artifacts.apis.io/openscaffold/skills/openscaffold-push-custom-source-records.md
slug: openscaffold
tags:
- Deployment
- AI Agents
- Customer Intelligence
- MCP
- Developer Tools
- Playbooks
- Integration
website: https://openscaffold.ai
---
