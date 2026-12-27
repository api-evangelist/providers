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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Model Context Protocol server for a user''s private Curatively vault: search saves in natural language, read a save with its image, list recent saves, browse by format, source site, colour or date, fin'
  name: Curatively MCP Server
  slug: curatively-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/curatively-io/plans/curatively-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curatively-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/curatively-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/curatively-io/conventions/curatively-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/curatively-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/curatively-io/conventions/curatively-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curatively-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/curatively-io/authentication/curatively-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curatively-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curatively-io/scopes/curatively-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/curatively-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/curatively-io/llms/curatively-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curatively-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/curatively-io/well-known/curatively-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curatively-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/curatively-io/hosts/curatively-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/curatively-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/curatively-io/integrations/curatively-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/curatively-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/curatively-io/vendors/curatively-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/curatively-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/curatively-io/packages/curatively-io-packages.yml
  title: ''
  type: SDKs
  url: packages/curatively-io-packages.yml
- group: build
  href: https://artifacts.apis.io/curatively-io/packages/curatively-io-packages.yml
  title: ''
  type: Packages
  url: packages/curatively-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/curatively-io/security/curatively-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curatively-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curatively.io/
- group: docs
  title: ''
  type: Documentation
  url: https://curatively.io/help
- group: start
  title: ''
  type: GettingStarted
  url: https://curatively.io/connect
- group: operate
  title: ''
  type: Support
  url: https://curatively.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://curatively.io/faq
- group: company
  title: ''
  type: Blog
  url: https://curatively.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://curatively.io/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://curatively.io/plus
- group: start
  title: ''
  type: Login
  url: https://curatively.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curatively.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curatively.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Abaii
- group: other
  title: ''
  type: Subprocessors
  url: https://curatively.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://curatively.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://curatively.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://curatively.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://curatively.io/api/mcp
  - status: 200
    url: https://curatively.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Curatively is a private design inspiration vault for iPhone, iPad and the web, made by ABZN LIMITED (UK). Users save images, links and notes into private vaults; with AI processing on, each save is catalogued with a description, tags and colours so it can be found by describing it or by colour. Its official MCP server - remote at curatively.io/api/mcp over Streamable HTTP with OAuth sign-in, or local via the curatively-mcp npm package - lets Claude, ChatGPT, Cursor, Codex and other MCP clients search, read and optionally save to a user's vault. It is free to save, with a paid Plus plan for full cataloguing and more vaults.
image: https://curatively.io/og.png?v=2
layout: provider
mcp_servers:
- description: Official Curatively MCP server. Lets an MCP client search, read and (with Read and save access) add to the signed-in user's private Curatively vault of images, links and notes. Offered both as a remot
  name: Curatively MCP server
  slug: io-curatively-curatively
modified: '2026-12-24'
name: Curatively
nav: Providers
network: true
overview: 'Curatively is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design Inspiration, Moodboards, Visual Bookmarks, and MCP.


  Curatively''s developer surface includes authentication, documentation, getting-started guide, support, FAQ, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Curatively Plans Pricing
  plan_count: 3
  slug: curatively-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Curatively Rate Limits
  slug: curatively-io-rate-limits
scopes:
- name: Curatively Scopes
  scope_count: 2
  slug: curatively-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    base: 31.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Curatively Authentication
  slug: curatively-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Curatively Domain Security
  slug: curatively-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: curatively
  slug: curatively-io-curatively
  url: https://artifacts.apis.io/curatively-io/skills/curatively-io-curatively.md
slug: curatively-io
tags:
- Company
- Design Inspiration
- Moodboards
- Visual Bookmarks
- MCP
- Artificial Intelligence
- Productivity
website: https://curatively.io/
---
