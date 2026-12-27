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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote Streamable HTTP MCP server that connects coding agents (Claude Code, Cursor, Codex, VS Code) to a Papaya workspace to read Improvements, their evidence and traces, fetch proposed code changes, '
  name: Papaya MCP
  slug: papaya-mcp
- description: 'Public, unauthenticated Streamable HTTP MCP server for visiting agents: published pricing and plan recommendation, company, team, security and compatibility information, demo options, and consent-gate'
  name: Papaya Public Website MCP
  slug: papaya-public-website-mcp
- description: OpenTelemetry destination that receives agent traces (for example from the Claude Console telemetry export for Claude Managed Agents), authenticated with a per-agent ppy_live_ SDK key in a Bearer Auth
  name: Papaya Trace Ingest (OpenTelemetry)
  slug: papaya-trace-ingest
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/papaya-fyi/plans/papaya-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/papaya-fyi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/papaya-fyi/changelog/papaya-fyi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/papaya-fyi-changelog.yml
- group: design
  href: https://artifacts.apis.io/papaya-fyi/conventions/papaya-fyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/papaya-fyi-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.papaya.fyi/
- group: auth
  href: https://artifacts.apis.io/papaya-fyi/authentication/papaya-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papaya-fyi-authentication.yml
- group: design
  href: https://artifacts.apis.io/papaya-fyi/lifecycle/papaya-fyi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/papaya-fyi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/papaya-fyi/errors/papaya-fyi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/papaya-fyi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/papaya-fyi/conformance/papaya-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/papaya-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/papaya-fyi/llms/papaya-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/papaya-fyi-llms.txt
- group: agent
  href: https://artifacts.apis.io/papaya-fyi/mcp/papaya-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/papaya-fyi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/papaya-fyi/well-known/papaya-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/papaya-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/papaya-fyi/hosts/papaya-fyi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/papaya-fyi-hosts.yml
- group: build
  href: https://artifacts.apis.io/papaya-fyi/integrations/papaya-fyi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/papaya-fyi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/papaya-fyi/vendors/papaya-fyi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/papaya-fyi-vendors.yml
- group: build
  href: https://artifacts.apis.io/papaya-fyi/packages/papaya-fyi-packages.yml
  title: ''
  type: SDKs
  url: packages/papaya-fyi-packages.yml
- group: build
  href: https://artifacts.apis.io/papaya-fyi/packages/papaya-fyi-packages.yml
  title: ''
  type: Packages
  url: packages/papaya-fyi-packages.yml
- group: auth
  href: https://artifacts.apis.io/papaya-fyi/security/papaya-fyi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/papaya-fyi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/papaya-fyi/security/papaya-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papaya-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://papaya.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://papaya.fyi/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://papaya.fyi/docs/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://papaya.fyi/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://papaya.fyi/pricing
- group: start
  title: ''
  type: Login
  url: https://papaya.fyi/app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://papaya.fyi/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://papaya.fyi/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://papaya.fyi/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Papaya-AI-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/papayaai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://papaya.fyi/privacy-policy
created: '2026-12-23'
description: Papaya (Nile AI Inc., dba Papaya) is a Y Combinator-backed continuous optimization platform for AI agents. It analyzes production agent traces and, when connected, agent code to find and rank fixes for quality, latency and cost across prompts, context, tools, sub-agents and caching, and opens pull requests with the change. Traces arrive through the Papaya SDKs for TypeScript and Python, an OpenTelemetry ingest destination, observability-tool connections or dataset uploads; coding agents work on findings through the Papaya MCP server, and a public website MCP server answers product and pricing questions.
image: https://papaya.fyi/og/papaya-recommendations.png
layout: provider
mcp_servers:
- description: Papaya runs two remote MCP servers over Streamable HTTP. A public website server (no credential) answers product, pricing and contact questions for visiting agents, and the workspace server (Papaya MC
  name: Papaya MCP servers
  slug: papaya-mcp-servers
modified: '2026-12-23'
name: Papaya
nav: Providers
network: true
overview: 'Papaya is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Observability, LLM Evaluation, and MCP.


  Papaya''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Papaya Plans Pricing
  plan_count: 3
  slug: papaya-fyi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Papaya Rate Limits
  slug: papaya-fyi-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 36.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Papaya Authentication
  slug: papaya-fyi-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Papaya Domain Security
  slug: papaya-fyi-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Papaya Trust Center
  slug: papaya-fyi-trust-center
  summary_line: SOC 2
slug: papaya-fyi
tags:
- Company
- AI Agents
- Observability
- LLM Evaluation
- MCP
- OpenTelemetry
- Developer Tools
- Artificial Intelligence
website: https://papaya.fyi/
---
