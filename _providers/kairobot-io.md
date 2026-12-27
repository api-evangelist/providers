---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for scripts, authenticated with a per-organizer API key sent as `Authorization Bearer kb_live_...` to https://kairobot.io/api/v1/. The documented endpoints are GET /overview, GET /search?q=, '
  name: Kairobot REST API
  slug: kairobot-rest-api
- description: Remote MCP server (Streamable HTTP, stateless, JSON) at https://kairobot.io/mcp. Sign-in is OAuth 2.1 with PKCE and dynamic client registration. It exposes read, draft and send tools such as kairobot_
  name: Kairobot MCP Server
  slug: kairobot-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/kairobot-io/rate-limits/kairobot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kairobot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kairobot-io/plans/kairobot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kairobot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kairobot-io/conventions/kairobot-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kairobot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kairobot-io/conventions/kairobot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kairobot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kairobot-io/authentication/kairobot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kairobot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kairobot-io/scopes/kairobot-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kairobot-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/kairobot-io/lifecycle/kairobot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kairobot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kairobot-io/conformance/kairobot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kairobot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kairobot-io/llms/kairobot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kairobot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kairobot-io/mcp/kairobot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kairobot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kairobot-io/well-known/kairobot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kairobot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kairobot-io/hosts/kairobot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kairobot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kairobot-io/integrations/kairobot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kairobot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kairobot-io/vendors/kairobot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kairobot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kairobot-io/security/kairobot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairobot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kairobot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kairobot.io/docs/en
- group: start
  title: ''
  type: GettingStarted
  url: https://kairobot.io/docs/en#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://kairobot.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://kairobot.io/signup
- group: start
  title: ''
  type: Login
  url: https://kairobot.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kairobot.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kairobot.io/privacy
- group: docs
  title: ''
  type: Guides
  url: https://kairobot.io/guides
- group: other
  title: ''
  type: UseCases
  url: https://kairobot.io/use-cases
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kairobot.io/llms.txt
- group: docs
  title: ''
  type: AgentDocs
  url: https://kairobot.io/agents.md
- group: operate
  title: ''
  type: Support
  url: mailto:events@kairobot.io
created: '2026-12-25'
description: Kairobot is a group scheduling service made by Omelas, an independent software company. Organizers invite people by email or SMS. Guests mark the times they can make on any device without creating an account, and Kairobot picks the time that works, confirms it and sends reminders. It handles one-off meetings, recurring events, 1:1 meetings and tournaments or leagues (knockout, league, Swiss). Organizers can also schedule from ChatGPT, Claude and other assistants through a remote MCP server at https://kairobot.io/mcp that signs in with OAuth 2.1.
image: https://kairobot.io/og.png
layout: provider
mcp_servers:
- description: Official remote MCP server for Kairobot group scheduling (Streamable HTTP, stateless, JSON). Tool names below are as PUBLISHED in the provider's agents.md; we did not call tools/list (the endpoint req
  name: Kairobot MCP Server
  slug: kairobot-mcp-server
modified: '2026-12-25'
name: Kairobot
nav: Providers
network: true
overview: 'Kairobot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Group Scheduling, Calendar, and Event.


  Kairobot''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 22 more developer resources.'
plans:
- name: Kairobot Plans Pricing
  plan_count: 3
  slug: kairobot-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Kairobot Rate Limits
  slug: kairobot-io-rate-limits
scopes:
- name: Kairobot Scopes
  scope_count: 4
  slug: kairobot-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 17.9
      score: 29.1
      weight: 0.15
    base: 31.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kairobot Authentication
  slug: kairobot-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kairobot Domain Security
  slug: kairobot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kairobot-io
tags:
- Company
- Scheduling
- Group Scheduling
- Calendar
- Event
- Tournaments
- MCP
- AI Assistant
website: https://kairobot.io/
---
