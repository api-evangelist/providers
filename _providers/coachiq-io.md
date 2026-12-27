---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets AI assistants such as Claude and ChatGPT work with a coach's CoachIQ account. The endpoint https://mcp.coachiq.io/mcp is published on www.coachiq.io/feat
  name: CoachIQ MCP Server
  slug: coachiq-mcp-server
- description: From Settings -> Developer, CoachIQ users find their Org ID and Group ID, generate API keys (up to 10 per group) for Zapier and other tools, and configure outbound webhooks (POST or GET, https only) f
  name: CoachIQ Developer API Keys and Webhooks
  slug: coachiq-developer-api-keys-and-webhooks
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/coachiq-io/rate-limits/coachiq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coachiq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coachiq-io/plans/coachiq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coachiq-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coachiq-io/changelog/coachiq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coachiq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/coachiq-io/conventions/coachiq-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coachiq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/coachiq-io/conventions/coachiq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coachiq-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coachiq-io/authentication/coachiq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coachiq-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coachiq-io/scopes/coachiq-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coachiq-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/coachiq-io/lifecycle/coachiq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coachiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coachiq-io/errors/coachiq-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coachiq-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coachiq-io/conformance/coachiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coachiq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coachiq-io/llms/coachiq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coachiq-io-llms.txt
- group: other
  href: https://artifacts.apis.io/coachiq-io/a2a/coachiq-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coachiq-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coachiq-io/mcp/coachiq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coachiq-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coachiq-io/well-known/coachiq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coachiq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coachiq-io/hosts/coachiq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coachiq-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/coachiq-io/integrations/coachiq-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coachiq-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coachiq-io/vendors/coachiq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coachiq-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coachiq-io/security/coachiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coachiq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coachiq.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.coachiq.io/settings/developer
- group: docs
  title: ''
  type: Documentation
  url: https://help.coachiq.io
- group: start
  title: ''
  type: GettingStarted
  url: https://help.coachiq.io/getting-started/find-your-way-around
- group: operate
  title: ''
  type: Support
  url: https://help.coachiq.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.coachiq.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.coachiq.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coachiq.io/pricing
- group: start
  title: ''
  type: Login
  url: https://admin.coachiq.io
- group: operate
  title: ''
  type: Contact
  url: https://www.coachiq.io/contact
- group: company
  title: ''
  type: About
  url: https://www.coachiq.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coachiq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coachiq.io/privacy
- group: agent
  title: ''
  type: MCP
  url: https://www.coachiq.io/features/mcp
- group: build
  title: ''
  type: Integrations
  url: https://help.coachiq.io/tools/automations/zapier-integration
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coachiq.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coachiq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@coachiq-io
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coachiq.io/
created: '2026-12-24'
description: CoachIQ makes software for sports training facilities, private coaches and multi-location operators, connecting scheduling, memberships, payments (via Stripe), CRM, athlete communication, website and branded-app building, forms and automations in one platform. Developers and integrators can generate API keys and configure webhooks from CoachIQ's developer settings, connect through Zapier, and use a remote Model Context Protocol (MCP) server at mcp.coachiq.io that lets AI assistants such as Claude and ChatGPT work with a coach's CoachIQ account over OAuth 2.1.
image: https://dgpv43ylujmyh.cloudfront.net/optimized-images/700x/media/62563370-4fdc-481d-a14a-9044aa241b2d/1782172902179-45660e2cbc49.jpg
layout: provider
mcp_servers:
- description: CoachIQ's official remote MCP server, published on www.coachiq.io/features/mcp and in the "Connect an AI assistant" section of www.coachiq.io/llms.txt. It lets ChatGPT, Claude and other MCP clients wo
  name: CoachIQ MCP Server
  slug: coachiq-mcp-server
modified: '2026-12-24'
name: CoachIQ
nav: Providers
network: true
overview: 'CoachIQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Coaching, Scheduling, and Payments.


  CoachIQ''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: CoachIQ Plans Pricing
  plan_count: 3
  slug: coachiq-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: CoachIQ Rate Limits
  slug: coachiq-io-rate-limits
scopes:
- name: CoachIQ Scopes
  scope_count: 2
  slug: coachiq-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 36.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 66.7
    operational_transparency: 42.9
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoachIQ Authentication
  slug: coachiq-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CoachIQ Domain Security
  slug: coachiq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coachiq-io
tags:
- Company
- Sports
- Coaching
- Scheduling
- Payments
- Membership
- CRM
- Webhook
- MCP
- Software-as-a-Service
website: https://www.coachiq.io/
---
