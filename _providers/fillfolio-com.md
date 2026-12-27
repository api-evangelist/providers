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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fillfolio Agentic Access
  operation_count: 1
  slug: fillfolio-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public discovery endpoint for Fillfolio connection catalogs — provider-neutral brokerage, bank, and blockchain connection names. Portfolio MCP access is documented separately and requires OAuth.
  name: Fillfolio public API
  slug: fillfolio-public-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/fillfolio-com/agentic-access/fillfolio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fillfolio-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fillfolio-com/rate-limits/fillfolio-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fillfolio-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fillfolio-com/plans/fillfolio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fillfolio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fillfolio-com/rules/fillfolio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fillfolio-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/fillfolio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/fillfolio-com/changelog/fillfolio-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fillfolio-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fillfolio-com/conventions/fillfolio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fillfolio-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/fillfolio-com/sandbox/fillfolio-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fillfolio-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fillfolio-com/authentication/fillfolio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fillfolio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fillfolio-com/scopes/fillfolio-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fillfolio-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fillfolio-com/lifecycle/fillfolio-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fillfolio-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fillfolio-com/lifecycle/fillfolio-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fillfolio-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fillfolio-com/errors/fillfolio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fillfolio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fillfolio-com/conformance/fillfolio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fillfolio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fillfolio-com/llms/fillfolio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fillfolio-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fillfolio-com/mcp/fillfolio-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fillfolio-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fillfolio-com/mcp/fillfolio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fillfolio-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fillfolio-com/well-known/fillfolio-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fillfolio-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fillfolio-com/well-known/fillfolio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fillfolio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fillfolio-com/hosts/fillfolio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fillfolio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fillfolio-com/vendors/fillfolio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fillfolio-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fillfolio-com/security/fillfolio-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fillfolio-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fillfolio-com/security/fillfolio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fillfolio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fillfolio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fillfolio.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fillfolio.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fillfolio.com/terms
- group: auth
  title: ''
  type: Security
  url: https://fillfolio.com/security
- group: start
  title: ''
  type: SignUp
  url: https://fillfolio.com/sign-in?redirect_url=%2Fdashboard
- group: operate
  title: ''
  type: Support
  url: https://fillfolio.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://fillfolio.com/faq
- group: docs
  title: ''
  type: Documentation
  url: https://fillfolio.com/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fillfolio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fillfolio/portfolio-mcp-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fillfolio/free-portfolio-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fillfolio/fillfolio-claude-plugin
created: '2026-11-07'
description: Fillfolio is portfolio and net-worth tracking software that unifies supported investments, crypto holdings, bank balances and manual records into one portfolio view. Read-only connections cover brokerages, exchanges, U.S. and Canadian banks (on ULTRA and HYPER plans), credit-card debt, and public blockchain wallets, with export options to Google Sheets, Google Data Studio and Notion, plus an authenticated OAuth MCP endpoint that lets compatible AI assistants read portfolio data without trading, moving money or custody access.
image: https://fillfolio.com/social/home.b99d425919f0.jpg
layout: provider
mcp_servers:
- description: Fillfolio's official hosted MCP server. Read-only Streamable HTTP endpoint that lets approved AI clients read portfolio summaries, holdings, cash and liabilities, activity, and asset metadata after us
  name: Fillfolio MCP
  slug: fillfolio-mcp
modified: '2026-11-07'
name: Fillfolio
nav: Providers
network: true
overview: 'Fillfolio publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: public API. Tagged areas include Portfolio Tracking, Net Worth, Personal Finance, Investment Tracking, and Bank Aggregation.


  The Fillfolio catalog on APIs.io includes 1 Spectral governance ruleset.


  Fillfolio''s developer surface includes changelog, sandbox, authentication, pricing, signup flow, support, FAQ, and 29 more developer resources.'
plans:
- name: Fillfolio Plans Pricing
  plan_count: 4
  slug: fillfolio-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Fillfolio Rate Limits
  slug: fillfolio-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Fillfolio API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: fillfolio-com-rules
scopes:
- name: Fillfolio Scopes
  scope_count: 1
  slug: fillfolio-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.4
      score: 33.5
      weight: 0.15
    base: 46.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 28.6
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 54.8
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Fillfolio Authentication
  slug: fillfolio-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fillfolio Domain Security
  slug: fillfolio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Fillfolio Vulnerability Disclosure
  slug: fillfolio-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: fillfolio-mcp
  slug: fillfolio-com-fillfolio-mcp
  url: https://artifacts.apis.io/fillfolio-com/skills/fillfolio-com-fillfolio-mcp.md
- name: fillfolio-public-catalog
  slug: fillfolio-com-fillfolio-public-catalog
  url: https://artifacts.apis.io/fillfolio-com/skills/fillfolio-com-fillfolio-public-catalog.md
slug: fillfolio-com
tags:
- Portfolio Tracking
- Net Worth
- Personal Finance
- Investment Tracking
- Bank Aggregation
- Crypto Wallet Tracking
- MCP
- Google Sheets Add‑on
website: https://fillfolio.com/
---
