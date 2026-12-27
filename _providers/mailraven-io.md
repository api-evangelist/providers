---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets Claude, ChatGPT, Grok or any OAuth-capable agent work in a Mailraven organisation - check account setup, manage brand and sender, add and verify sending domains, manage lis
  name: Mailraven MCP Server
  slug: mailraven-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/mailraven-io/rate-limits/mailraven-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailraven-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailraven-io/plans/mailraven-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailraven-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailraven-io/conventions/mailraven-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailraven-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/mailraven-io/sandbox/mailraven-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mailraven-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mailraven-io/authentication/mailraven-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailraven-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailraven-io/scopes/mailraven-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailraven-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mailraven-io/lifecycle/mailraven-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailraven-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailraven-io/conformance/mailraven-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailraven-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailraven-io/mcp/mailraven-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailraven-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailraven-io/well-known/mailraven-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailraven-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailraven-io/hosts/mailraven-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mailraven-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mailraven-io/integrations/mailraven-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mailraven-io-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://mailraven.io/docs/prompts
- group: auth
  href: https://artifacts.apis.io/mailraven-io/security/mailraven-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailraven-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailraven.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mailraven.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mailraven.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://mailraven.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.mailraven.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.mailraven.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailraven.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailraven.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailraven/
created: '2026-12-25'
description: Mailraven is an EU-made and EU-hosted email marketing service for newsletters and campaigns that you can run from Claude, ChatGPT, Grok or any AI agent through its remote MCP server at app.mailraven.io/mcp, or write in the browser. Senders set up their own sending domain and brand (logo, colours, fonts) once, keep unlimited contacts, pay for emails sent, see opens and clicks on a dashboard, and can export all contacts, lists, emails and campaigns as CSV.
image: https://mailraven.io/themes/custom/huginn/og-image.png
layout: provider
mcp_servers:
- description: Mailraven's official hosted remote MCP server. Claude, ChatGPT, Grok and any other agent that supports OAuth can use it to work in one Mailraven organisation. Agents register themselves through OAuth,
  name: Mailraven MCP Server
  slug: mailraven-mcp-server
modified: '2026-12-25'
name: Mailraven
nav: Providers
network: true
overview: 'Mailraven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Marketing, Newsletters, Email Campaigns, and MCP.


  Mailraven''s developer surface includes sandbox, authentication, getting-started guide, documentation, pricing, engineering blog, signup flow, and 16 more developer resources.'
plans:
- name: Mailraven Plans Pricing
  plan_count: 3
  slug: mailraven-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Mailraven Rate Limits
  slug: mailraven-io-rate-limits
scopes:
- name: Mailraven Scopes
  scope_count: 15
  slug: mailraven-io-scopes
  summary_line: 15 scopes
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 32.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mailraven Authentication
  slug: mailraven-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mailraven Domain Security
  slug: mailraven-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailraven-io
tags:
- Company
- Email Marketing
- Newsletters
- Email Campaigns
- MCP
- AI Agents
- European Union
website: https://mailraven.io/
---
