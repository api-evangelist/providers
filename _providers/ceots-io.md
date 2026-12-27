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
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 sign-in) that lets an AI assistant such as Claude, ChatGPT, Gemini, Cursor or Claude Code work on a person's own CEOToolSuite account (websites, apps, for
  name: CEOToolSuite MCP Connector
  slug: ceotoolsuite-mcp-connector
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/ceots-io/plans/ceots-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ceots-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ceots-io/conventions/ceots-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ceots-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ceots-io/security/ceots-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ceots-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ceots-io/authentication/ceots-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ceots-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ceots-io/scopes/ceots-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ceots-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ceots-io/lifecycle/ceots-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ceots-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ceots-io/conformance/ceots-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ceots-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ceots-io/llms/ceots-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceots-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ceots-io/llms/ceots-io-connector-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceots-io-connector-llms.txt
- group: agent
  href: https://artifacts.apis.io/ceots-io/mcp/ceots-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ceots-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ceots-io/well-known/ceots-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ceots-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ceots-io/hosts/ceots-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ceots-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ceots-io/integrations/ceots-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ceots-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ceots-io/vendors/ceots-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ceots-io-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ceotoolsuite.net/
- group: auth
  href: https://artifacts.apis.io/ceots-io/security/ceots-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ceots-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ceots-io/security/ceots-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceots-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ceotoolsuite.net/
- group: start
  title: Connect your AI assistant (MCP)
  type: GettingStarted
  url: https://ceotoolsuite.net/connect
- group: company
  title: ''
  type: About
  url: https://ceotoolsuite.net/about
- group: company
  title: ''
  type: Blog
  url: https://ceotoolsuite.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ceotoolsuite.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://ceotoolsuite.net/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ceots.io/
- group: operate
  title: ''
  type: FAQ
  url: https://ceotoolsuite.net/faq
- group: operate
  title: ''
  type: Contact
  url: https://ceotoolsuite.net/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ceots.io/
- group: start
  title: ''
  type: SignUp
  url: https://auth.ceots.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceotoolsuite.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceotoolsuite.net/privacy
created: '2026-12-24'
description: CEOToolSuite, operated by Clipfree LLC (dba CEOToolSuite), is a business operating system that small-business owners can rent or own, bundling websites, apps, forms, online stores, contacts, calendar, bookings, notes, workforce and payments tools, plus the say.ceo assistant that schedules and moves calls on the owner's behalf. It publishes a remote MCP server at connector.ceots.io so Claude, ChatGPT, Gemini, Cursor and other MCP clients can use an account's tools while signed in as that user.
image: https://ceotoolsuite.net/_/cts/assets/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at connector.ceots.io requiring OAuth; 50 tools listed.
  name: CEOToolSuite MCP Connector
  slug: ceotoolsuite-mcp-connector
modified: '2026-12-24'
name: CEOToolSuite
nav: Providers
network: true
overview: 'CEOToolSuite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Small Business, Business Operating System, Websites, and Scheduling.


  CEOToolSuite''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, FAQ, and 23 more developer resources.'
plans:
- name: CEOToolSuite Plans Pricing
  plan_count: 4
  slug: ceots-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: CEOToolSuite Rate Limits
  slug: ceots-io-rate-limits
scopes:
- name: CEOToolSuite Scopes
  scope_count: 1
  slug: ceots-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.35
      facet: regulatory
      mean: 17.9
      score: 40.2
      weight: 0.15
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 23.8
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CEOToolSuite Authentication
  slug: ceots-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CEOToolSuite Domain Security
  slug: ceots-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CEOToolSuite Vulnerability Disclosure
  slug: ceots-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ceots-io
tags:
- Company
- Small Business
- Business Operating System
- Websites
- Scheduling
- CRM
- E-Commerce
- MCP
- AI Assistant
website: https://ceotoolsuite.net/
---
