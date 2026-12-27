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
    event_surface_described: documented
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Threadify's hosted MCP server. AI assistants use it to draft posts in the user's voice, schedule and publish them, reply to comments and read analytics for connected accounts, over Streamable HTTP wit
  name: Threadify MCP
  slug: threadify-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/threadify-app/rate-limits/threadify-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/threadify-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/threadify-app/conventions/threadify-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/threadify-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/threadify-app/conventions/threadify-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/threadify-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/threadify-app/scopes/threadify-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/threadify-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/threadify-app/errors/threadify-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/threadify-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/threadify-app/conformance/threadify-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threadify-app-conformance.yml
- group: build
  href: https://artifacts.apis.io/threadify-app/integrations/threadify-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/threadify-app-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/threadify-app/plans/threadify-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threadify-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/threadify-app/changelog/threadify-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/threadify-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/threadify-app/authentication/threadify-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threadify-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/threadify-app/llms/threadify-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threadify-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/threadify-app/well-known/threadify-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threadify-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/threadify-app/hosts/threadify-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/threadify-app-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.threadify.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.threadify.app/guides/chatgpt
- group: auth
  href: https://artifacts.apis.io/threadify-app/security/threadify-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threadify-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threadify.app/
- group: company
  title: ''
  type: Blog
  url: https://www.threadify.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.threadify.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.threadify.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.threadify.app/contact
- group: other
  title: ''
  type: DataDeletion
  url: https://www.threadify.app/data-deletion
- group: commercial
  title: ''
  type: Pricing
  url: https://www.threadify.app/home#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.threadify.app/agent-setup.md
- group: other
  title: ''
  type: AgentInstructions
  url: https://www.threadify.app/agent-setup.md
- group: start
  title: ''
  type: SignUp
  url: https://www.threadify.app/agent-signup.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.threadify.app/changelog
- group: other
  title: ''
  type: APIsJSON
  url: https://www.threadify.app/apis.json
- group: design
  title: ''
  type: Webhooks
  url: https://www.threadify.app/changelog/operator-api-and-webhooks
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=app.threadify
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.threadify.app/data-deletion
created: '2026-12-21'
description: Threadify is an AI writing and publishing tool for creators who post on Threads. It drafts posts in each brand's own voice from a Brain built on that brand's writing, learns from edits, and schedules and publishes to Threads, X, LinkedIn and YouTube. AI assistants such as ChatGPT, Claude and Codex use it through a hosted MCP server with OAuth 2.1 sign-in. Threadify is made by Saints Coaching in Australia.
image: https://www.threadify.app/og-threadify.png
layout: provider
mcp_servers:
- description: Draft, schedule and post to Threads in your own voice. One Brain per account, built from your posts.
  name: Threadify MCP
  slug: threadify-mcp
modified: '2026-12-24'
name: Threadify
nav: Providers
network: true
overview: 'Threadify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Social Media, Publishing, and Scheduling.


  Threadify''s developer surface includes changelog, authentication, documentation, engineering blog, support, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: Threadify Plans Pricing
  plan_count: 3
  slug: threadify-app-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Threadify Rate Limits
  slug: threadify-app-rate-limits
scopes:
- name: Threadify Scopes
  scope_count: 7
  slug: threadify-app-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 36.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 50.0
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Threadify Authentication
  slug: threadify-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Threadify Domain Security
  slug: threadify-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: threadify-app
tags:
- Company
- MCP
- Social Media
- Publishing
- Scheduling
- Content Creation
- Threads
- AI Agents
website: https://threadify.app/
---
