---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: partial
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
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI application firewall classify API. A Firewall client sends each sanitized classification input (user input, tool response, model output, or system prompt) with a hook label and optional tool name t
  name: Silmaril Firewall API
  slug: silmaril-firewall-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.silmaril.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://silmaril.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://silmaril.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://silmaril.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://silmaril.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Silmaril-Security
- group: operate
  title: ''
  type: Support
  url: https://cal.com/silmaril/30min
- group: operate
  title: ''
  type: StatusPage
  url: https://silmaril.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://silmaril.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silmaril.dev/privacy
- group: agent
  href: https://artifacts.apis.io/silmaril/llms/silmaril-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silmaril-llms.txt
- group: build
  href: https://artifacts.apis.io/silmaril/packages/silmaril-packages.yml
  title: ''
  type: Packages
  url: packages/silmaril-packages.yml
- group: build
  href: https://artifacts.apis.io/silmaril/packages/silmaril-packages.yml
  title: ''
  type: SDKs
  url: packages/silmaril-packages.yml
- group: agent
  href: https://artifacts.apis.io/silmaril/mcp/silmaril-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/silmaril-mcp.yml
- group: auth
  href: https://artifacts.apis.io/silmaril/authentication/silmaril-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silmaril-authentication.yml
- group: design
  href: https://artifacts.apis.io/silmaril/conventions/silmaril-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silmaril-conventions.yml
- group: design
  href: https://artifacts.apis.io/silmaril/errors/silmaril-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/silmaril-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/silmaril/changelog/silmaril-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/silmaril-changelog.yml
- group: design
  href: https://artifacts.apis.io/silmaril/lifecycle/silmaril-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silmaril-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/silmaril/conformance/silmaril-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silmaril-conformance.yml
- group: design
  href: https://artifacts.apis.io/silmaril/data-model/silmaril-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silmaril-data-model.yml
- group: auth
  href: https://artifacts.apis.io/silmaril/security/silmaril-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/silmaril-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silmaril/security/silmaril-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silmaril-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silmaril/security/silmaril-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silmaril-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/silmaril/terms/silmaril-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silmaril-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silmaril/privacy/silmaril-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silmaril-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/silmaril-security/OpenCodeFirewallPlugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/silmaril-security/CursorFirewallPlugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/silmaril-security/PiFirewallPlugin
created: '2026-07-17'
description: Silmaril is a Y Combinator-backed runtime security company that builds an AI application firewall for agentic systems. The Silmaril Firewall classifies prompts, retrieved context, tool calls, tool responses, model output, and accumulated execution state before harmful outcomes materialize, returning a benign/malicious prediction plus a primary-outcome classification across secret exposure, information disclosure, control abuse, system compromise, and service disruption. It ships first-party TypeScript, Python, Go, and Java SDKs, LiteLLM and Vercel AI gateway guardrails, LangChain/LangGraph handlers, and agent plugins for Codex, Claude Code, OpenClaw, and Hermes, plus a hosted read-only MCP evidence server. Offered as managed and customer-controlled self-hosted container deployments.
image: https://www.silmaril.dev/icon.svg
layout: provider
mcp_servers:
- description: 'Hosted, read-only, tenant-scoped MCP server that lets an agent read Silmaril Firewall security evidence (findings, metrics, suspicious users, investigation packets, traces) from an authorized tenant. '
  name: Silmaril MCP Server
  slug: silmaril-firewall
modified: '2026-07-21'
name: Silmaril
nav: Providers
network: true
overview: 'Silmaril is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Security, AI Firewall, Prompt Injection, and Agent Security.


  Silmaril''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, and 23 more developer resources.'
random_paper: 21
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 36.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silmaril/silmaril-2026-09-02T155504.png
security:
- kind: authentication
  name: Silmaril Authentication
  slug: silmaril-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Silmaril Domain Security
  slug: silmaril-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Silmaril Vulnerability Disclosure
  slug: silmaril-vulnerability-disclosure
  summary_line: contact published
slug: silmaril
tags:
- Company
- AI Security
- AI Firewall
- Prompt Injection
- Agent Security
- Runtime Security
- Guardrails
- MCP
- LLM Security
- Developer Tools
website: https://www.silmaril.dev/
---
