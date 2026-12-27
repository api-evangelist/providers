---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Managed OpenTelemetry logs backend for Libra Logs. Accepts standard OTLP/HTTP (/v1/logs and /v1/traces) in Protobuf or JSON, authenticated with an Authorization Bearer API key, and groups production l
  name: Libra Logs OTLP Ingest API
  slug: libra-logs-otlp-ingest
- description: Read-only remote MCP server that lets coding agents (Claude Code, Cursor, Codex) search production logs, list customers and problems, and read change pages. Documented endpoint https://libra.exla.ai/l
  name: Libra Logs MCP Server
  slug: libra-logs-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/exla/plans/exla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exla-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/exla/cli/exla-cli.yml
  title: ''
  type: CLI
  url: cli/exla-cli.yml
- group: operate
  href: https://artifacts.apis.io/exla/changelog/exla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/exla-changelog.yml
- group: design
  href: https://artifacts.apis.io/exla/conventions/exla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exla-conventions.yml
- group: auth
  href: https://artifacts.apis.io/exla/authentication/exla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exla-authentication.yml
- group: operate
  href: https://artifacts.apis.io/exla/lifecycle/exla-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/exla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exla/lifecycle/exla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exla/conformance/exla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exla-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exla/llms/exla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exla-llms.txt
- group: agent
  href: https://artifacts.apis.io/exla/llms/exla-inferx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exla-inferx-llms.txt
- group: other
  href: https://artifacts.apis.io/exla/a2a/exla-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exla-a2a.yml
- group: agent
  href: https://artifacts.apis.io/exla/mcp/exla-inferx-docs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exla-inferx-docs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exla/well-known/exla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exla-well-known.yml
- group: other
  href: https://artifacts.apis.io/exla/hosts/exla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exla-hosts.yml
- group: build
  href: https://artifacts.apis.io/exla/integrations/exla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exla-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exla/vendors/exla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exla-vendors.yml
- group: build
  href: https://artifacts.apis.io/exla/packages/exla-packages.yml
  title: ''
  type: SDKs
  url: packages/exla-packages.yml
- group: build
  href: https://artifacts.apis.io/exla/packages/exla-packages.yml
  title: ''
  type: Packages
  url: packages/exla-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://libra.exla.ai/logs/media/libra-logs-launch-v7.mp4
- group: auth
  href: https://artifacts.apis.io/exla/security/exla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exla.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://libra.exla.ai/guides
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exla.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rudder.exla.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://libra.exla.ai/setup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exla.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://libra.exla.ai/blog
- group: company
  title: ''
  type: Blog
  url: https://rudder.exla.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://libra.exla.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://libra.exla.ai/setup/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://libra.exla.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://libra.exla.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exla-ai
- group: other
  title: ''
  type: X
  url: https://x.com/exla_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/106019408
- group: agent
  title: ''
  type: LLMsTxt
  url: https://libra.exla.ai/llms.txt
created: '2026-12-16'
description: Exla is a Y Combinator-backed AI company whose site at exla.ai currently leads with Libra Logs, an AI customer monitoring and log management product that groups production logs by customer and explains what broke and why, with the exact log lines underneath, and offers an MCP server for coding agents. Exla also publishes Rudder, a tool for running Claude Code, Codex, OpenCode and Gemini agents side by side in separate jj workspaces; InferX, an SDK for running optimized AI models (CLIP, SAM2, Whisper, DeepSeek R1 and others) on edge devices such as Jetson and Android; and research on E1, an LLM inference accelerator chip.
image: https://exla.ai/exla-logo.png
layout: provider
mcp_servers:
- description: Hosted documentation-search MCP server for the InferX docs site (docs.exla.ai). A plain GET of the endpoint returned a JSON server description listing its tools; no JSON-RPC call was made.
  name: InferX
  slug: inferx
- description: Remote MCP server at libra.exla.ai over streamable HTTP requiring an API key; 14 tools listed.
  name: Exla MCP Server
  slug: libra-logs
modified: '2026-12-16'
name: Exla
nav: Providers
network: true
overview: 'Exla is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logging, Observability, and Monitoring.


  Exla''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Exla Plans Pricing
  plan_count: 3
  slug: exla-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Exla Rate Limits
  slug: exla-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 35.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Exla Authentication
  slug: exla-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Exla Domain Security
  slug: exla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exla
tags:
- Company
- Artificial Intelligence
- Logging
- Observability
- Monitoring
- AI Agents
- Edge AI
- MCP
website: https://exla.ai/
---
