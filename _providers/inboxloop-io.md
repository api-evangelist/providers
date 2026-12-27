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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that lets AI assistants read and change InboxLoop automations: list workspaces, channels, posts and automations, read automation stats, and creat'
  name: InboxLoop MCP Server
  slug: inboxloop-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/inboxloop-io/rate-limits/inboxloop-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inboxloop-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inboxloop-io/plans/inboxloop-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inboxloop-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inboxloop-io/changelog/inboxloop-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inboxloop-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/inboxloop-io/conventions/inboxloop-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inboxloop-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inboxloop-io/authentication/inboxloop-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inboxloop-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inboxloop-io/scopes/inboxloop-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inboxloop-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/inboxloop-io/llms/inboxloop-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxloop-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/inboxloop-io/mcp/inboxloop-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inboxloop-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/inboxloop-io/well-known/inboxloop-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inboxloop-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inboxloop-io/hosts/inboxloop-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inboxloop-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/inboxloop-io/integrations/inboxloop-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/inboxloop-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/inboxloop-io/vendors/inboxloop-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inboxloop-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://inboxloop.io/security
- group: auth
  href: https://artifacts.apis.io/inboxloop-io/security/inboxloop-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxloop-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxloop.io/
- group: docs
  title: ''
  type: Documentation
  url: https://inboxloop.io/docs
- group: company
  title: ''
  type: Blog
  url: https://inboxloop.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://inboxloop.io/docs/help/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://inboxloop.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.inboxloop.io/register
- group: start
  title: ''
  type: Login
  url: https://app.inboxloop.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inboxloop.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inboxloop.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://inboxloop.io/docs/help/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inboxloop
- group: start
  title: ''
  type: GettingStarted
  url: https://inboxloop.io/docs/start/build-first-automation
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inboxloop.io/data-deletion
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.inboxloop.io/mcp
  - status: 200
    url: https://inboxloop.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: InboxLoop is Instagram and Facebook DM automation software for creators and businesses. When someone comments a keyword, replies to a Story, mentions the account or sends a DM, InboxLoop replies with the link, price or details they asked for through Meta's official API. Its AI connectors expose a remote MCP server with OAuth sign-in, so ChatGPT, Claude, Gemini, Cursor and other MCP clients can list, create, publish, pause and delete a customer's automations and read their results. Founded in 2026, with a Free plan and flat-price paid tiers.
image: https://inboxloop.io/og-image-2026-12.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.inboxloop.io over streamable HTTP requiring OAuth; 13 tools listed.
  name: InboxLoop MCP server
  slug: io-github-inboxloop-inboxloop
modified: '2026-12-25'
name: InboxLoop
nav: Providers
network: true
overview: 'InboxLoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Instagram, Facebook, Messaging, and Direct Messages.


  InboxLoop''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: InboxLoop Plans Pricing
  plan_count: 5
  slug: inboxloop-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: InboxLoop Rate Limits
  slug: inboxloop-io-rate-limits
scopes:
- name: InboxLoop Scopes
  scope_count: 1
  slug: inboxloop-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: InboxLoop Authentication
  slug: inboxloop-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InboxLoop Domain Security
  slug: inboxloop-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inboxloop-io
tags:
- Company
- Instagram
- Facebook
- Messaging
- Direct Messages
- Marketing Automation
- Social Media
- MCP
- Creators
website: https://inboxloop.io/
---
