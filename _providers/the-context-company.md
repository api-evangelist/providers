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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.thecontext.company
  baseurl_source: declared
  description: Read-only REST API for querying development and production AI agent observability data - runs, sessions, metrics, models, tools, failures, feedback, patterns and weekly insights - plus natural-languag
  name: The Context Company REST API
  slug: the-context-company-rest-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets coding agents such as Cursor, Claude Code, Codex and Windsurf query agent telemetry, run insight search, and manage patterns, recaps, m
  name: The Context Company MCP Server
  slug: the-context-company-mcp-server
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/the-context-company/plans/the-context-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-context-company-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/rules/the-context-company-rules.yml
  title: ''
  type: Spectral
  url: rules/the-context-company-rules.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/json-ld/the-context-company-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/the-context-company-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-context-company/vocabulary/the-context-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-context-company-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/the-context-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/data-model/the-context-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-context-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/components/the-context-company-components.yml
  title: ''
  type: Components
  url: components/the-context-company-components.yml
- group: build
  href: https://artifacts.apis.io/the-context-company/cli/the-context-company-cli.yml
  title: ''
  type: CLI
  url: cli/the-context-company-cli.yml
- group: operate
  href: https://artifacts.apis.io/the-context-company/changelog/the-context-company-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/the-context-company-changelog.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/conventions/the-context-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-context-company-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-context-company/authentication/the-context-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-context-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-context-company/scopes/the-context-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-context-company-scopes.yml
- group: design
  href: https://artifacts.apis.io/the-context-company/conformance/the-context-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-context-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-context-company/llms/the-context-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-context-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-context-company/a2a/the-context-company-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the-context-company-a2a.yml
- group: build
  href: https://artifacts.apis.io/the-context-company/mcp/the-context-company-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/the-context-company-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/the-context-company/mcp/the-context-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-context-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-context-company/well-known/the-context-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-context-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-context-company/hosts/the-context-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-context-company-hosts.yml
- group: build
  href: https://artifacts.apis.io/the-context-company/integrations/the-context-company-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-context-company-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/the-context-company/vendors/the-context-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-context-company-vendors.yml
- group: build
  href: https://artifacts.apis.io/the-context-company/packages/the-context-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-context-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-context-company/packages/the-context-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-context-company-packages.yml
- group: auth
  href: https://artifacts.apis.io/the-context-company/security/the-context-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-context-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecontextcompany.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thecontextcompany.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.thecontextcompany.com/docs/access-data/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thecontextcompany.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.thecontextcompany.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thecontextcompany.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thecontextcompany.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thecontextcompany.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.thecontextcompany.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/The-Context-Company
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/The-Context-Company/observatory
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-context-company
- group: other
  title: ''
  type: X
  url: https://x.com/thecontextco
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.thecontextcompany.com/legal/privacy-policy
created: '2026-12-21'
description: The Context Company (The Context Company Technologies Inc.) is an observability and analytics platform for AI agents in production. It captures runs, traces, tool calls, cost, token and latency data from agent frameworks such as the Vercel AI SDK, Claude Agent SDK, Mastra, LangChain/LangGraph, CrewAI, Agno and OpenTelemetry, then detects failure patterns, conversation topics and silent tool failures. Developers query that data through a read-only REST API, a remote OAuth-protected MCP server for coding agents, and open-source TypeScript and Python SDKs.
image: https://www.thecontextcompany.com/favicon.ico
json_schemas:
- name: PostV1InsightSearchRequest
  property_count: 1
  slug: the-context-company-post-v1-insight-search-request
jsonld:
- class_count: 1
  name: The Company Context
  property_count: 1
  slug: the-context-company-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.thecontext.company requiring OAuth; 43 tools listed.
  name: The Context Company MCP Server
  slug: the-context-company-mcp-server
modified: '2026-12-24'
name: The Context Company
nav: Providers
network: true
overview: 'The Context Company is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, AI Agents, Observability, LLM Observability, and Tracing.


  The The Context Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Context Company''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: The Context Company Plans Pricing
  plan_count: 3
  slug: the-context-company-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: The Context Company Rate Limits
  slug: the-context-company-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: The Context Company API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: the-context-company-rules
scopes:
- name: The Context Company Scopes
  scope_count: 4
  slug: the-context-company-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Context Company Authentication
  slug: the-context-company-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Context Company Domain Security
  slug: the-context-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: the-context-company-ask-production-data
  slug: the-context-company-ask-production-data
  url: https://artifacts.apis.io/the-context-company/skills/the-context-company-ask-production-data.md
- name: the-context-company-investigate-failures
  slug: the-context-company-investigate-failures
  url: https://artifacts.apis.io/the-context-company/skills/the-context-company-investigate-failures.md
- name: the-context-company-review-sessions
  slug: the-context-company-review-sessions
  url: https://artifacts.apis.io/the-context-company/skills/the-context-company-review-sessions.md
slug: the-context-company
tags:
- Company
- AI Agents
- Observability
- LLM Observability
- Tracing
- Analytics
- MCP
- OpenTelemetry
- Developer Tools
website: https://www.thecontextcompany.com
---
