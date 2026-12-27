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
- description: 'Remote MCP (Model Context Protocol) connector at https://api.kapturz.io/mcp that lets Claude, ChatGPT, Cursor, Codex or any MCP-compatible AI read a user''s kapturz data (video lookup, library, global '
  name: kapturz MCP Server
  slug: kapturz-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/kapturz-io/integrations/kapturz-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kapturz-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/kapturz-io/rate-limits/kapturz-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kapturz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kapturz-io/plans/kapturz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kapturz-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kapturz-io/changelog/kapturz-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kapturz-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/kapturz-io/conventions/kapturz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kapturz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kapturz-io/authentication/kapturz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kapturz-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kapturz-io/scopes/kapturz-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kapturz-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/kapturz-io/conformance/kapturz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kapturz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kapturz-io/llms/kapturz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapturz-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kapturz-io/mcp/kapturz-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kapturz-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kapturz-io/well-known/kapturz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kapturz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kapturz-io/hosts/kapturz-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kapturz-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kapturz-io/vendors/kapturz-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kapturz-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://kapturz.io/en/blog/connect-claude-to-instagram
- group: auth
  href: https://artifacts.apis.io/kapturz-io/security/kapturz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapturz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kapturz.io/
- group: docs
  title: MCP connector
  type: Documentation
  url: https://kapturz.io/mcp
- group: company
  title: ''
  type: Blog
  url: https://kapturz.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://kapturz.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://kapturz.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.kapturz.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.kapturz.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kapturz.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kapturz.io/legal
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kapturz.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:contact@kapturz.io
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/kapturz.io
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@kapturz.io
created: '2026-12-25'
description: kapturz is a French-language SaaS tool for Instagram content research and creation, aimed at entrepreneurs, coaches, consultants, freelancers, agencies and e-merchants. It finds viral reels (outliers) in a niche, scores them for virality, breaks down why they work (hook, structure, CTA), and its AI agent turns them into scripts in the user's voice and offer. It also runs a remote MCP connector at https://api.kapturz.io/mcp that lets Claude, ChatGPT, Cursor or Codex work with a user's kapturz data. The site is published by WIZUS - FZCO, a Dubai IFZA free zone company.
image: https://kapturz.io/assets/kapturz-logo.svg
layout: provider
mcp_servers:
- description: Official remote MCP connector from kapturz (published by WIZUS - FZCO). It lets Claude (web, desktop, Claude Code), ChatGPT, Cursor, Codex or any MCP-compatible AI read a user's kapturz data (video lo
  name: kapturz MCP Server
  slug: kapturz-mcp-server
modified: '2026-12-25'
name: kapturz
nav: Providers
network: true
overview: 'kapturz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Instagram, Social Media, Content Creation, and Artificial Intelligence.


  kapturz''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: kapturz Plans Pricing
  plan_count: 3
  slug: kapturz-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: kapturz Rate Limits
  slug: kapturz-io-rate-limits
scopes:
- name: kapturz Scopes
  scope_count: 7
  slug: kapturz-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: kapturz Authentication
  slug: kapturz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: kapturz Domain Security
  slug: kapturz-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kapturz-io
tags:
- Company
- Instagram
- Social Media
- Content Creation
- Artificial Intelligence
- MCP
- Marketing
- Video
website: https://kapturz.io/
---
