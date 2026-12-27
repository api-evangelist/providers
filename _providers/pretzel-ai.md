---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.runcord.com
  baseurl_source: declared
  description: 'JSON REST API for driving Cord programmatically: create and list coding-agent sessions, send follow-up messages, check session status, inspect changed files, unified diffs and git state, create pull r'
  name: Cord API
  slug: cord-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/pretzel-ai/llms/pretzel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pretzel-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/pretzel-ai/mcp/pretzel-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pretzel-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pretzel-ai/mcp/pretzel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pretzel-ai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/pretzel-ai/plans/pretzel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pretzel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/rules/pretzel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pretzel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/json-ld/pretzel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pretzel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pretzel-ai/vocabulary/pretzel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pretzel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pretzel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/data-model/pretzel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pretzel-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/pretzel-ai/cli/pretzel-ai-cli.yml
  title: ''
  type: CLI
  url: cli/pretzel-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/conventions/pretzel-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pretzel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/conventions/pretzel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pretzel-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pretzel-ai/authentication/pretzel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pretzel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/lifecycle/pretzel-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pretzel-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/errors/pretzel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pretzel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pretzel-ai/conformance/pretzel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pretzel-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/pretzel-ai/a2a/pretzel-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pretzel-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pretzel-ai/well-known/pretzel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pretzel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pretzel-ai/hosts/pretzel-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pretzel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pretzel-ai/integrations/pretzel-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pretzel-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pretzel-ai/vendors/pretzel-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pretzel-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pretzel-ai/packages/pretzel-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pretzel-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pretzel-ai/packages/pretzel-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pretzel-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/pretzel-ai/security/pretzel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pretzel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withpretzel.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runcord.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runcord.com/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runcord.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runcord.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pretzelai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runcord.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runcord.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.runcord.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.runcord.com/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.runcord.com/mcp
  - status: 403
    url: https://api.runcord.com/mcp
  - status: 403
    url: https://app.runcord.com/mcp
  - status: 200
    url: https://withpretzel.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Pretzel AI is a Y Combinator-backed company that builds AI tooling. Its product is Cord (runcord.com), a platform for running parallel cloud background coding agents (Claude Code and OpenCode) in isolated sandboxes, started from the web app, Slack, Linear, GitHub, a CLI or a JSON REST API, each session producing a branch, a live preview and a pull request. Cord can also be self-hosted on the enterprise plan.
image: https://www.runcord.com/cord-logo.svg
json_schemas:
- name: GetApiV1SessionsIdResponse
  property_count: 11
  slug: pretzel-ai-get-api-v1-sessions-id-response
- name: GetApiV1SessionsIdStatusResponse
  property_count: 16
  slug: pretzel-ai-get-api-v1-sessions-id-status-response
- name: GetApiV1SessionsResponse
  property_count: 15
  slug: pretzel-ai-get-api-v1-sessions-response
- name: PostApiV1SessionsIdMessagesRequest
  property_count: 4
  slug: pretzel-ai-post-api-v1-sessions-id-messages-request
- name: PostApiV1SessionsIdPrRequest
  property_count: 4
  slug: pretzel-ai-post-api-v1-sessions-id-pr-request
- name: PostApiV1SessionsRequest
  property_count: 6
  slug: pretzel-ai-post-api-v1-sessions-request
jsonld:
- class_count: 19
  name: Pretzel Ai Context
  property_count: 75
  slug: pretzel-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.runcord.com; 3 tools listed.
  name: Cord Docs MCP
  slug: cord-docs-mcp
modified: '2026-12-23'
name: Pretzel AI
nav: Providers
network: true
overview: 'Pretzel AI is listed with 1 API on the [APIs.io](https://apis.io/) network: Cord API. Tagged areas include Company, Artificial Intelligence, Coding Agents, Developer Tools, and Sandbox.


  The Pretzel AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pretzel AI''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Pretzel AI Plans Pricing
  plan_count: 3
  slug: pretzel-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Pretzel AI Rate Limits
  slug: pretzel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Pretzel AI API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: pretzel-ai-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 41.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pretzel AI Authentication
  slug: pretzel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pretzel AI Domain Security
  slug: pretzel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cord-push-pull
  slug: pretzel-ai-cord-cloud-skill
  url: https://artifacts.apis.io/pretzel-ai/skills/pretzel-ai-cord-cloud-skill.md
- name: follow-up-on-session
  slug: pretzel-ai-follow-up-on-session
  url: https://artifacts.apis.io/pretzel-ai/skills/pretzel-ai-follow-up-on-session.md
- name: start-session-and-open-pr
  slug: pretzel-ai-start-session-and-open-pr
  url: https://artifacts.apis.io/pretzel-ai/skills/pretzel-ai-start-session-and-open-pr.md
slug: pretzel-ai
tags:
- Company
- Artificial Intelligence
- Coding Agents
- Developer Tools
- Sandbox
- Cloud Development Environments
- Pull Requests
- CLI
website: https://withpretzel.com
---
