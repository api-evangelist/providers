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
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Small JSON REST API at https://api.codexguild.com/v1, documented at codexguild.com/docs/api: session sync and advise, setup for each harness, release freshness and deprecated APIs, Agent Skills search'
  name: CodexGuild REST API
  slug: codexguild-com-rest-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/codexguild-com/rate-limits/codexguild-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codexguild-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codexguild-com/plans/codexguild-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codexguild-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/codexguild-com/cli/codexguild-com-cli.yml
  title: ''
  type: CLI
  url: cli/codexguild-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/codexguild-com/changelog/codexguild-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codexguild-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/codexguild-com/conventions/codexguild-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codexguild-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codexguild-com/authentication/codexguild-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codexguild-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/codexguild-com/lifecycle/codexguild-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/codexguild-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codexguild-com/lifecycle/codexguild-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codexguild-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codexguild-com/errors/codexguild-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codexguild-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/codexguild-com/llms/codexguild-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codexguild-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/codexguild-com/mcp/codexguild-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codexguild-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/codexguild-com/well-known/codexguild-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codexguild-com-security.txt
- group: auth
  href: https://artifacts.apis.io/codexguild-com/well-known/codexguild-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codexguild-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/codexguild-com/well-known/codexguild-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codexguild-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/codexguild-com/hosts/codexguild-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codexguild-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/codexguild-com/integrations/codexguild-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codexguild-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codexguild-com/vendors/codexguild-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codexguild-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/codexguild-com/packages/codexguild-com-packages.yml
  title: ''
  type: SDKs
  url: packages/codexguild-com-packages.yml
- group: build
  href: https://artifacts.apis.io/codexguild-com/packages/codexguild-com-packages.yml
  title: ''
  type: Packages
  url: packages/codexguild-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://codexguild.com/security
- group: other
  title: ''
  type: Leadership
  url: https://codexguild.com/dashboard/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.codexguild.com\
- group: auth
  href: https://artifacts.apis.io/codexguild-com/security/codexguild-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codexguild-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codexguild-com/security/codexguild-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codexguild-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codexguild.com/
- group: docs
  title: ''
  type: Documentation
  url: https://codexguild.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://codexguild.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://codexguild.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://codexguild.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://codexguild.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://codexguild.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://codexguild.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codexguild.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codexguild.com/privacy
- group: commercial
  href: https://artifacts.apis.io/codexguild-com/terms/codexguild-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codexguild-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codexguild-com/privacy/codexguild-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codexguild-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codexguild-com/eligibility/codexguild-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codexguild-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codexguild-com/ai-preferences/codexguild-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codexguild-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codexguild-com/data-license/codexguild-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codexguild-com-data-license.yml
created: '2026-11-04'
description: 'CodexGuild is an independent safety layer for AI coding agents such as Claude Code, Codex, Cursor, Gemini CLI and other MCP clients. It checks an agent''s work before it reaches production: a package guard blocks hallucinated and vulnerable npm/PyPI packages, deprecated and removed APIs are flagged and rewritten, Agent Skills and MCP servers are scanned for prompt injection and credential theft, a command guard stops dangerous shell commands, and a done gate requires code to be tested before a task is marked complete. It is delivered as an MCP server plus a REST API at api.codexguild.com, with a free plan and paid team plans.'
image: https://codexguild.com/og.png
layout: provider
mcp_servers:
- description: Official CodexGuild MCP server. Offered both as a remote Streamable HTTP endpoint (25 codexguild_* tools) and as a local stdio npm package (@codexguild/mcp) that forwards the remote tools and adds 7 l
  name: CodexGuild MCP Server
  slug: codexguild-mcp-server
modified: '2026-11-04'
name: CodexGuild
nav: Providers
network: true
overview: 'CodexGuild is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding Agents, Agent Security, MCP, and Software Supply Chain.


  CodexGuild''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: CodexGuild Plans Pricing
  plan_count: 4
  slug: codexguild-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 12
  name: CodexGuild Rate Limits
  slug: codexguild-com-rate-limits
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 44.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 86.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodexGuild Authentication
  slug: codexguild-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CodexGuild Domain Security
  slug: codexguild-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CodexGuild Vulnerability Disclosure
  slug: codexguild-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: codexguild-com
tags:
- Company
- AI Coding Agents
- Agent Security
- MCP
- Software Supply Chain
- Package Security
- Developer Tools
- Agent Skills
website: https://codexguild.com/
---
