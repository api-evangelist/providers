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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) for drafting, previewing, scheduling, cancelling and deleting social posts to X, LinkedIn, Bluesky and Mastodon, reading account and writing context, and diagnosing
  name: Postmoderno MCP Server
  slug: postmoderno-mcp-server
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/postmoderno-io/rate-limits/postmoderno-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postmoderno-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postmoderno-io/plans/postmoderno-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postmoderno-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/postmoderno-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/postmoderno-io/changelog/postmoderno-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postmoderno-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/postmoderno-io/conventions/postmoderno-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postmoderno-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/postmoderno-io/conventions/postmoderno-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postmoderno-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/security/postmoderno-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/postmoderno-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/authentication/postmoderno-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postmoderno-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/scopes/postmoderno-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postmoderno-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://postmoderno.io/terms
- group: design
  href: https://artifacts.apis.io/postmoderno-io/lifecycle/postmoderno-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postmoderno-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/postmoderno-io/llms/postmoderno-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postmoderno-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/postmoderno-io/mcp/postmoderno-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postmoderno-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/well-known/postmoderno-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postmoderno-io-security.txt
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/well-known/postmoderno-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postmoderno-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/postmoderno-io/well-known/postmoderno-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postmoderno-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postmoderno-io/hosts/postmoderno-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postmoderno-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/postmoderno-io/integrations/postmoderno-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postmoderno-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/postmoderno-io/packages/postmoderno-io-packages.yml
  title: ''
  type: SDKs
  url: packages/postmoderno-io-packages.yml
- group: build
  href: https://artifacts.apis.io/postmoderno-io/packages/postmoderno-io-packages.yml
  title: ''
  type: Packages
  url: packages/postmoderno-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postmoderno.io/
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/security/postmoderno-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postmoderno-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postmoderno-io/security/postmoderno-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postmoderno-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postmoderno.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://postmoderno.io/setup.md
- group: docs
  title: ''
  type: Documentation
  url: https://postmoderno.io/setup.md
- group: company
  title: ''
  type: Blog
  url: https://postmoderno.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://postmoderno.io/blog.atom
- group: start
  title: ''
  type: Login
  url: https://postmoderno.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://postmoderno.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postmoderno.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postmoderno.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postmoderno
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postmoderno.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://postmoderno.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://postmoderno.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://postmoderno.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://postmoderno.io/mcp
  - status: 401
    url: https://mcp.postmoderno.io/mcp
  - status: 200
    url: https://postmoderno.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Postmoderno is an MCP-first social media scheduler built and operated from Nicosia, Cyprus, by its founder Artem Senenko. Users connect ChatGPT, claude.ai, Claude Code, Codex, Cursor or any MCP client to its remote MCP server and schedule posts to X, LinkedIn, Bluesky and Mastodon by conversation: the agent drafts a post, previews the schedule (local time, UTC, plan usage, blockers) and schedules it on approval, while Postmoderno keeps writing notes (voice, audience, guardrails, learnings) any connected client can read. The web app handles sign-in, connected accounts, keys for MCP clients and billing.'
image: https://postmoderno.io/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.postmoderno.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: Postmoderno MCP Server
  slug: io-postmoderno-postmoderno
modified: '2026-12-25'
name: Postmoderno
nav: Providers
network: true
overview: 'Postmoderno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Scheduling, MCP, and AI Agents.


  Postmoderno''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Postmoderno Plans Pricing
  plan_count: 7
  slug: postmoderno-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 8
  name: Postmoderno Rate Limits
  slug: postmoderno-io-rate-limits
scopes:
- name: Postmoderno Scopes
  scope_count: 7
  slug: postmoderno-io-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.29
      facet: regulatory
      mean: 15.1
      score: 50.4
      weight: 0.15
    base: 40.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Postmoderno Authentication
  slug: postmoderno-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Postmoderno Domain Security
  slug: postmoderno-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postmoderno Vulnerability Disclosure
  slug: postmoderno-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: linkedin-posts
  slug: postmoderno-io-linkedin-posts
  url: https://artifacts.apis.io/postmoderno-io/skills/postmoderno-io-linkedin-posts.md
- name: trending-posts
  slug: postmoderno-io-trending-posts
  url: https://artifacts.apis.io/postmoderno-io/skills/postmoderno-io-trending-posts.md
- name: x-posts
  slug: postmoderno-io-x-posts
  url: https://artifacts.apis.io/postmoderno-io/skills/postmoderno-io-x-posts.md
slug: postmoderno-io
tags:
- Company
- Social Media
- Scheduling
- MCP
- AI Agents
- Publishing
- Marketing
website: https://postmoderno.io/
---
