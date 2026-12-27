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
  - security
  trial: false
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
    mcp_registry_listing: hosted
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote Model Context Protocol server for Litak. A connected AI assistant can read stored goals, habits with check-ins and planned dates, the seven-day week plan and main daily task, the latest '
  name: Litak MCP Server
  slug: litak-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/litak-io/plans/litak-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litak-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/litak-io/changelog/litak-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/litak-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/litak-io/conventions/litak-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/litak-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/litak-io/conventions/litak-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/litak-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Givi-hub/litak-mcp/blob/codex/mcp-listing/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/litak-io/security/litak-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/litak-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/litak-io/authentication/litak-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litak-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/litak-io/scopes/litak-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/litak-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/litak-io/llms/litak-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litak-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/litak-io/mcp/litak-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/litak-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/litak-io/well-known/litak-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/litak-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/litak-io/hosts/litak-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/litak-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/litak-io/integrations/litak-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/litak-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/litak-io/vendors/litak-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/litak-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/litak-io/security/litak-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litak-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litak.io/
- group: company
  title: ''
  type: Blog
  url: https://litak.io/blog
- group: start
  title: ''
  type: Login
  url: https://litak.io/auth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://litak.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://litak.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://litak.io/#pricing
- group: docs
  title: ''
  type: Documentation
  url: https://litak.io/mcp-guide
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Givi-hub/litak-mcp
- group: company
  title: ''
  type: About
  url: https://litak.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://litak.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://litak.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://litak.io/mcp
  - status: 200
    url: https://litak.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Litak is a browser-based life-balance planner built by independent founder Volodymyr Kleban in Ukraine. It connects a 12-area Wheel of Life assessment with year, quarter and weekly goals, a habit tracker, a weekly planner, sleep records and an AI coach. Its developer surface is a hosted remote MCP server at https://litak.io/mcp (Streamable HTTP, listed in the official MCP Registry as io.litak/mcp) that lets AI assistants such as ChatGPT, Claude, OpenClaw and Hermes Agent read goals, habits, the week plan, the Wheel of Life and sleep, and record permitted changes, authorized with OAuth 2.1 (PKCE) or a dedicated Bearer key and scoped per permission.
image: https://litak.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at litak.io over streamable HTTP requiring OAuth; 10 tools listed.
  name: Litak MCP
  slug: io-litak-mcp
modified: '2026-12-25'
name: Litak
nav: Providers
network: true
overview: 'Litak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Habit Tracking, Goal-Setting, and Personal Planning.


  Litak''s developer surface includes changelog, authentication, engineering blog, pricing, documentation, and 21 more developer resources.'
plans:
- name: Litak Plans Pricing
  plan_count: 3
  slug: litak-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Litak Rate Limits
  slug: litak-io-rate-limits
scopes:
- name: Litak Scopes
  scope_count: 8
  slug: litak-io-scopes
  summary_line: 8 scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.19
      facet: regulatory
      mean: 15.1
      score: 43.0
      weight: 0.15
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Litak Authentication
  slug: litak-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Litak Domain Security
  slug: litak-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Litak Vulnerability Disclosure
  slug: litak-io-vulnerability-disclosure
  summary_line: contact published
slug: litak-io
tags:
- Company
- Productivity
- Habit Tracking
- Goal-Setting
- Personal Planning
- Wellness
- AI Coaching
- MCP
website: https://litak.io/
---
