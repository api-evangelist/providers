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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP transport, OAuth browser sign-in via clerk.draftbit.com, no API key) that lets an AI agent such as Claude Code, ChatGPT or Cursor work on a user's
  name: Draftbit MCP Server
  slug: draftbit-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/draftbit/rate-limits/draftbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/draftbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/draftbit/plans/draftbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draftbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/draftbit/changelog/draftbit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/draftbit-changelog.yml
- group: design
  href: https://artifacts.apis.io/draftbit/conventions/draftbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/draftbit-conventions.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/security/draftbit-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/draftbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/authentication/draftbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/draftbit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/scopes/draftbit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/draftbit-scopes.yml
- group: design
  href: https://artifacts.apis.io/draftbit/lifecycle/draftbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/draftbit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/draftbit/errors/draftbit-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/draftbit-error-codes.yml
- group: design
  href: https://artifacts.apis.io/draftbit/conformance/draftbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/draftbit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/draftbit/llms/draftbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/draftbit-llms.txt
- group: agent
  href: https://artifacts.apis.io/draftbit/mcp/draftbit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/draftbit-mcp.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/well-known/draftbit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/draftbit-security.txt
- group: agent
  href: https://artifacts.apis.io/draftbit/well-known/draftbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/draftbit-well-known.yml
- group: other
  href: https://artifacts.apis.io/draftbit/hosts/draftbit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/draftbit-hosts.yml
- group: build
  href: https://artifacts.apis.io/draftbit/integrations/draftbit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/draftbit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/draftbit/vendors/draftbit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/draftbit-vendors.yml
- group: build
  href: https://artifacts.apis.io/draftbit/packages/draftbit-packages.yml
  title: ''
  type: SDKs
  url: packages/draftbit-packages.yml
- group: build
  href: https://artifacts.apis.io/draftbit/packages/draftbit-packages.yml
  title: ''
  type: Packages
  url: packages/draftbit-packages.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/security/draftbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/draftbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/draftbit/security/draftbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://draftbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.draftbit.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.draftbit.com/intro/building-with-draftbit/getting-started
- group: company
  title: ''
  type: Blog
  url: https://draftbit.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://draftbit.com/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://draftbit.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://draftbit.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://draftbit.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://draftbit.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.draftbit.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/draftbit
- group: agent
  title: ''
  type: LLMsTxt
  url: https://draftbit.com/llms.txt
- group: operate
  title: ''
  type: FAQ
  url: https://draftbit.com/faq/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/draftbit
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/draftbit
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Draftbit
created: '2026-12-15'
description: Draftbit (Draftbit, Inc.) is a Y Combinator-backed AI app builder for web and mobile. It lets people build web and mobile apps, games and websites with AI plus full visual editing, bring their own Claude or ChatGPT plan, connect apps to REST APIs, GraphQL backends and MCP servers, and publish in one click. It also offers a Draftbit MCP server for Claude Code, ChatGPT and Cursor, app templates, documentation, and an expert services marketplace.
image: https://draftbit.com/og/index.png
layout: provider
mcp_servers:
- description: Official remote MCP server run by Draftbit that lets Claude Code, ChatGPT, Cursor or any OAuth-capable MCP client work on a user's Draftbit apps. Tool names below are the ones Draftbit PUBLISHES on it
  name: Draftbit MCP Server
  slug: draftbit-mcp-server
modified: '2026-12-15'
name: Draftbit
nav: Providers
network: true
overview: 'Draftbit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI App Builder, Low-Code, Mobile App, and Web App.


  Draftbit''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Draftbit Plans Pricing
  plan_count: 4
  slug: draftbit-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Draftbit Rate Limits
  slug: draftbit-rate-limits
scopes:
- name: Draftbit Scopes
  scope_count: 4
  slug: draftbit-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.9
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Draftbit Authentication
  slug: draftbit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Draftbit Domain Security
  slug: draftbit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Draftbit Vulnerability Disclosure
  slug: draftbit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: draftbit
tags:
- Company
- AI App Builder
- Low-Code
- Mobile App
- Web App
- Visual Development
- MCP
- Developer Tools
website: https://draftbit.com
---
