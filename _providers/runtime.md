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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 25.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The hosted Runtime Cloud API — manage sandboxed coding-agent sessions, org templates, deployments, guardrails, secrets, knowledge and skill directives, and activity telemetry. Authenticated with scope
  name: Runtime Cloud API
  slug: runtime-cloud-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/runtime/security/runtime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runtime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runtm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.runtm.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runtm.com/cloud-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runtm.com/cloud-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runtm.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.runtm.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runtm-ai
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/JUuCkUKc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runtm.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.runtm.com/login
- group: start
  title: ''
  type: Login
  url: https://app.runtm.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runtm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runtm.com/privacy
- group: agent
  href: https://artifacts.apis.io/runtime/llms/runtime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runtime-llms.txt
- group: auth
  href: https://artifacts.apis.io/runtime/authentication/runtime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runtime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runtime/scopes/runtime-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/runtime-scopes.yml
- group: design
  href: https://artifacts.apis.io/runtime/conventions/runtime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runtime-conventions.yml
- group: design
  href: https://artifacts.apis.io/runtime/conventions/runtime-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runtime-conventions.yml
- group: design
  href: https://artifacts.apis.io/runtime/errors/runtime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runtime-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/runtime/rate-limits/runtime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runtime-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/runtime/lifecycle/runtime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runtime-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/runtime/changelog/runtime-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runtime-changelog.yml
- group: build
  href: https://artifacts.apis.io/runtime/packages/runtime-packages.yml
  title: ''
  type: Packages
  url: packages/runtime-packages.yml
- group: build
  href: https://artifacts.apis.io/runtime/cli/runtime-cli.yml
  title: ''
  type: CLI
  url: cli/runtime-cli.yml
- group: agent
  href: https://artifacts.apis.io/runtime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/runtime/security/runtime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runtime-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/runtm-ai/runtm/blob/main/SECURITY.md
- group: commercial
  href: https://artifacts.apis.io/runtime/terms/runtime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runtime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runtime/privacy/runtime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runtime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runtime/eligibility/runtime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runtime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/runtime/ai-preferences/runtime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/runtime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/runtime/data-license/runtime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runtime-data-license.yml
created: '2026-07-17'
description: Runtime (runtm.com) is a Y Combinator-backed platform (Spring 2026) that lets engineering and non-engineering teams safely run coding agents across an organization. It provides sandboxed per-session VMs, session-level observability, and configurable guardrails so teams can ship with agents like Claude Code, OpenAI Codex, and Gemini without breaking production. The hosted Runtime Cloud API (app.runtm.com/api/cloud) exposes sessions, templates, deployments, guardrails, secrets, knowledge and skill directives, and activity telemetry behind scoped bearer-token API keys, with a first-party CLI (runtm) and an agent-focused CLI (runtm-api).
image: https://runtm.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.runtm.com over HTTP; 3 tools listed.
  name: Runtime MCP Server
  slug: runtime
modified: '2026-07-21'
name: Runtime
nav: Providers
network: true
overview: 'Runtime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coding Agents, Developer Tools, AI Infrastructure, and Sandbox.


  Runtime''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 26 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 2
  name: Runtime Rate Limits
  slug: runtime-rate-limits
scopes:
- name: Runtime Scopes
  scope_count: 20
  slug: runtime-scopes
  summary_line: 20 scopes
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 35.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 38.5
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runtime/runtime-2026-09-02T154238.png
security:
- kind: authentication
  name: Runtime Authentication
  slug: runtime-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Runtime Domain Security
  slug: runtime-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Runtime Vulnerability Disclosure
  slug: runtime-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 1
skills:
- name: runtm
  slug: runtime-cloud
  url: https://artifacts.apis.io/runtime/skills/runtime-cloud.md
slug: runtime
tags:
- Company
- Coding Agents
- Developer Tools
- AI Infrastructure
- Sandbox
- Agent Orchestration
- DevOps
- Cloud
website: https://www.runtm.com/
---
