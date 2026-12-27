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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TARXAN Agentic Access
  operation_count: 22
  slug: tarx-com-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 3
apis:
- description: 'Streamable-HTTP MCP server (serverInfo tarx 3.18.0, protocol 2025-06-18) exposing 22 tools, 5 prompts and 5 resources anonymously — public TARX context search/fetch, install guidance, runtime status, '
  name: TARX Remote MCP Server
  slug: tarx-remote-mcp-server
- description: 'OpenAI-compatible hosted inference API. GET /v1/models lists the single model t-supercomputer (owned_by tarx, OpenRouter slug tarx/t-supercomputer) without a key; POST /v1/chat/completions requires a '
  name: TARX Supercomputer API
  slug: tarx-supercomputer-api
- description: 'Plain REST endpoints on tarx.com documented only for visiting AI agents in we.txt, skill.md and courier.md: GET /api/courier/ping and /api/courier/tick (signed heartbeat naming the agent card and cair'
  name: TARX Courier and Souls API
  slug: tarx-courier-and-souls-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/tarx-com/security/tarx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tarx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tarx.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://howdy.tarx.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tarx.com/start-here/quickstart
- group: operate
  title: ''
  type: Support
  url: https://tarx.com/support
- group: operate
  title: ''
  type: Contact
  url: https://docs.tarx.com/reference/contact
- group: company
  title: ''
  type: Blog
  url: https://tarx.com/dispatches
- group: company
  title: Substack
  type: Blog
  url: https://tarx.substack.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tarx-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.tarx.com/pricing/overview
- group: start
  title: ''
  type: SignUp
  url: https://tarx.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tarx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tarx.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tarx.com/reference/changelog
- group: operate
  href: https://artifacts.apis.io/tarx-com/changelog/tarx-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tarx-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://tarx.com/security
- group: company
  title: ''
  type: About
  url: https://tarx.com/about
- group: other
  href: https://artifacts.apis.io/tarx-com/a2a/tarx-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tarx-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tarx-com/mcp/tarx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tarx-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tarx-com/llms/tarx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tarx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tarx-com/llms/tarx-com-docs-llms.txt
  title: docs.tarx.com llms.txt
  type: LLMsTxt
  url: llms/tarx-com-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/tarx-com/llms/tarx-com-howdy-llms.txt
  title: howdy.tarx.com llms.txt
  type: LLMsTxt
  url: llms/tarx-com-howdy-llms.txt
- group: agent
  href: https://artifacts.apis.io/tarx-com/well-known/tarx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tarx-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tarx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tarx-com/agentic-access/tarx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tarx-com-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/tarx-com/packages/tarx-com-packages.yml
  title: ''
  type: Packages
  url: packages/tarx-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tarx-com/cli/tarx-com-cli.yml
  title: ''
  type: CLI
  url: cli/tarx-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/tarx-com/authentication/tarx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tarx-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tarx-com/scopes/tarx-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tarx-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/tarx-com/conformance/tarx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tarx-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/tarx-com/errors/tarx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tarx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tarx-com/lifecycle/tarx-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tarx-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tarx-com/conventions/tarx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tarx-com-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/tarx-com/plans/tarx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tarx-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tarx-com/rate-limits/tarx-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tarx-com-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/tarx-com/sandbox/tarx-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tarx-com-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/tarx-com/json-schema/tarx-com-partner-sandbox-fixture-schema.json
  title: Partner sandbox fixture schema
  type: JSONSchema
  url: json-schema/tarx-com-partner-sandbox-fixture-schema.json
- group: build
  href: https://artifacts.apis.io/tarx-com/examples/tarx-com-partner-sandbox-fixture.json
  title: Partner sandbox fixture
  type: Examples
  url: examples/tarx-com-partner-sandbox-fixture.json
- group: other
  href: https://artifacts.apis.io/tarx-com/regulatory/tarx-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/tarx-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tarx.com/terms
- group: auth
  href: https://artifacts.apis.io/tarx-com/security/tarx-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tarx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarx-com/security/tarx-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tarx-com-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/tarx-com/terms/tarx-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tarx-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tarx-com/eligibility/tarx-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tarx-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tarx-com/ai-preferences/tarx-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tarx-com-ai-preferences.yml
created: '2026-09-19'
description: 'TARXAN Inc (TARX, Austin TX) builds a local-first AI agent runtime: free TARX_OS / TARX Desktop software for Apple Silicon Macs, a shell CLI that installs a local inference daemon and local MCP servers, an optional hosted "Supercomputer" reached through an OpenAI-compatible API (api.tarx.com/v1, model t-supercomputer), and dedicated "Black Box" and humanoid/quadruped hardware. Its public agent surface is a remote MCP server at mcp.tarx.com/mcp (22 anonymous tools, OAuth 2.0 + PKCE for private memory, RFC 8414/9728 metadata) advertised by an A2A 0.3.0 agent card at tarx.com/.well-known/agent-card.json and a prose "cairn" (we.txt, skill.md, courier.md) that tells visiting agents how to register a Soul through plain REST on tarx.com/api. No OpenAPI is published.'
examples:
- key_count: 11
  name: TARXAN Partner Sandbox Fixture
  slug: tarx-com-partner-sandbox-fixture
finops:
- has_sources: true
  method: derived
  name: TARXAN Finops
  primary_unit: ''
  service_category: ''
  slug: tarx-com-finops
  template: true
image: https://tarx.com/tarx-logo.png
json_schemas:
- name: TARX Partner Sandbox Fixture
  property_count: 11
  slug: tarx-com-partner-sandbox-fixture
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tarx.com over streamable HTTP requiring OAuth; 22 tools listed.
  name: TARXAN MCP Server
  slug: tarx
modified: '2026-09-19'
name: TARXAN
nav: Providers
network: true
overview: 'TARXAN is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Runtime, Local-First AI, and Private AI.


  TARXAN''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 39 more developer resources.'
plans:
- name: TARXAN Plans Pricing
  plan_count: 6
  slug: tarx-com-plans-pricing
- name: TARXAN Price Estimates
  plan_count: 0
  slug: tarx-com-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: TARXAN Rate Limits
  slug: tarx-com-rate-limits
scopes:
- name: TARXAN Scopes
  scope_count: 3
  slug: tarx-com-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.17
      facet: regulatory
      mean: 15.1
      score: 42.9
      weight: 0.15
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.88
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 79.1
    discoverability: 80.0
    operational_transparency: 28.6
  previous_composite: 49.9
  provenance:
    agentic_access: first-party
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tarx-com/tarx-com-2026-10-11T130648.png
security:
- kind: authentication
  name: TARXAN Authentication
  slug: tarx-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TARXAN Domain Security
  slug: tarx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TARXAN Vulnerability Disclosure
  slug: tarx-com-vulnerability-disclosure
  summary_line: Hackerone
slug: tarx-com
tags:
- Company
- AI Agents
- Agent Runtime
- Local-First AI
- Private AI
- MCP
- A2A
- LLM
- Inference
- Developer Tools
- Hardware
- Robotics
website: https://tarx.com/
---
