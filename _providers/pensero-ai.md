---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote Model Context Protocol server that lets Claude, ChatGPT and any MCP assistant query live Pensero engineering data: delivery, AI impact and spend, benchmarks, board reports, metric-change explan'
  name: Pensero MCP
  slug: pensero-mcp
- description: OTLP/HTTP endpoint that accepts JSON-encoded OpenTelemetry logs and metrics from AI coding tools (Claude Code, Claude Cowork, Codex, Antigravity, Gemini CLI, the LiteLLM callback and custom senders) s
  name: Pensero OpenTelemetry Ingest
  slug: pensero-opentelemetry-ingest
- description: Run-reporting endpoint and agent webhooks (Beta) that let custom coding agents, such as agents built on OpenHands, send a short report at the end of each run so Pensero keeps it as an agent session, l
  name: Pensero Custom Agents
  slug: pensero-custom-agents
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/pensero-ai/conventions/pensero-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pensero-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pensero-ai/conventions/pensero-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pensero-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pensero.trust.site/
- group: auth
  href: https://artifacts.apis.io/pensero-ai/security/pensero-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pensero-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pensero-ai/authentication/pensero-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pensero-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pensero-ai/llms/pensero-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pensero-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pensero-ai/mcp/pensero-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pensero-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pensero-ai/well-known/pensero-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensero-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/pensero-ai/well-known/pensero-ai-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensero-ai-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/pensero-ai/well-known/pensero-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensero-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/pensero-ai/well-known/pensero-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pensero-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pensero-ai/hosts/pensero-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pensero-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/pensero-ai/integrations/pensero-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pensero-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pensero-ai/vendors/pensero-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pensero-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/pensero-ai/packages/pensero-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pensero-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pensero-ai/packages/pensero-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pensero-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/pensero-ai/security/pensero-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pensero-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pensero-ai/security/pensero-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensero-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pensero.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.pensero.ai/en/collections/19690178-api-mcp-access
- group: operate
  title: ''
  type: Support
  url: https://help.pensero.ai
- group: company
  title: ''
  type: Blog
  url: https://pensero.ai/blog
- group: start
  title: ''
  type: Login
  url: https://pensero.ai/auth/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pensero.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pensero.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://pensero.ai/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pensero
- group: auth
  title: ''
  type: TrustCenter
  url: https://pensero.trust.site/
- group: auth
  title: ''
  type: Security
  url: https://help.pensero.ai/en/collections/16688700-security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/penseroai/
- group: build
  title: ''
  type: Integrations
  url: https://pensero.ai/integrations
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.pensero.ai/auth/login/?next=/
- group: other
  title: ''
  type: AITransparency
  url: https://pensero.ai/eu-ai-act
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pensero.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pensero.ai/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://pensero.trust.site/
- group: other
  title: ''
  type: DataResidency
  url: https://help.pensero.ai/en/articles/19149573-build-your-own-opentelemetry-producer-for-pensero
created: '2026-12-24'
description: Pensero is an engineering intelligence platform that measures what human engineers, AI coding tools and autonomous agents deliver on one scale, with delivery points, AI spend and cost-per-delivery, code quality, benchmarking and R&D capitalization analysis built from read-only connectors to Git, ticketing, docs and chat tools. Developers reach it through a remote OAuth-protected Pensero MCP server for Claude, ChatGPT and other assistants, an OTLP/HTTP JSON telemetry endpoint for AI coding-agent usage, and a run-reporting endpoint and webhooks for custom coding agents such as OpenHands.
image: https://pensero.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at pensero.ai over streamable HTTP requiring OAuth; 12 tools listed.
  name: Pensero MCP
  slug: pensero-mcp
modified: '2026-12-24'
name: Pensero
nav: Providers
network: true
overview: 'Pensero is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Intelligence, Developer Productivity, AI Coding Agents, and MCP.


  Pensero''s developer surface includes authentication, documentation, support, engineering blog, pricing, sandbox, and 31 more developer resources.'
plans:
- name: Pensero Plans Pricing
  plan_count: 0
  slug: pensero-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Pensero Rate Limits
  slug: pensero-ai-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    base: 29.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 90.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pensero Authentication
  slug: pensero-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pensero Domain Security
  slug: pensero-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pensero Vulnerability Disclosure
  slug: pensero-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pensero Trust Center
  slug: pensero-ai-trust-center
  summary_line: SOC 2, GDPR, HIPAA
slug: pensero-ai
tags:
- Company
- Engineering Intelligence
- Developer Productivity
- AI Coding Agents
- MCP
- OpenTelemetry
- Analytics
- R&D Capitalization
website: https://pensero.ai/
---
