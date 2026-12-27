---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
- description: Remote Model Context Protocol server for the Sprites AI ads agent. One endpoint (https://mcp.sprites.ai/mcp) serves Claude, ChatGPT, Grok, Cursor, Codex and other MCP clients across paid ads, analytic
  name: Sprites MCP Server
  slug: sprites-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/sprites/plans/sprites-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sprites-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sprites/changelog/sprites-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sprites-changelog.yml
- group: design
  href: https://artifacts.apis.io/sprites/conventions/sprites-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sprites-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sprites/authentication/sprites-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sprites-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sprites/scopes/sprites-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sprites-scopes.yml
- group: design
  href: https://artifacts.apis.io/sprites/lifecycle/sprites-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sprites-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sprites/conformance/sprites-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprites-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sprites/llms/sprites-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprites-llms.txt
- group: build
  href: https://artifacts.apis.io/sprites/mcp/sprites-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sprites-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sprites/well-known/sprites-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprites-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprites/hosts/sprites-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sprites-hosts.yml
- group: build
  href: https://artifacts.apis.io/sprites/integrations/sprites-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sprites-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sprites/vendors/sprites-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sprites-vendors.yml
- group: build
  href: https://artifacts.apis.io/sprites/packages/sprites-packages.yml
  title: ''
  type: SDKs
  url: packages/sprites-packages.yml
- group: build
  href: https://artifacts.apis.io/sprites/packages/sprites-packages.yml
  title: ''
  type: Packages
  url: packages/sprites-packages.yml
- group: auth
  href: https://artifacts.apis.io/sprites/security/sprites-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprites-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprites.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sprites.ai/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.sprites.ai/guides
- group: agent
  title: ''
  type: MCPServer
  url: https://www.sprites.ai/mcp
- group: build
  title: ''
  type: Integrations
  url: https://www.sprites.ai/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.sprites.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sprites.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.sprites.ai/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.sprites.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sprites-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sprites.ai/terms-of-service-csa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sprites.ai/privacy-policy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.sprites.ai/dpa
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.sprites.ai/llms.txt
created: '2026-12-23'
description: 'Sprites (Sprites.ai) is a San Francisco-based, Y Combinator-backed company founded in 2025 that builds an AI ads agent: it researches, builds and launches ad campaigns, including finished video ads, and runs them on Google, Meta, LinkedIn, TikTok, Microsoft and Reddit. It also offers SEO and AI-visibility tooling and a hosted Sprites MCP server (https://mcp.sprites.ai/mcp) that lets Claude, ChatGPT and other agents work with ad accounts such as Google Ads and Meta Ads.'
image: https://www.sprites.ai/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Sprites MCP Server
  slug: mcp
- description: Remote MCP server at mcp.sprites.ai requiring OAuth; 21 tools listed.
  name: Sprites MCP Server
  slug: sprites-mcp-server
modified: '2026-12-23'
name: Sprites
nav: Providers
network: true
overview: 'Sprites is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Artificial Intelligence, AI Agents, and Marketing Automation.


  Sprites'' developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Sprites Plans Pricing
  plan_count: 4
  slug: sprites-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Sprites Rate Limits
  slug: sprites-rate-limits
scopes:
- name: Sprites Scopes
  scope_count: 2
  slug: sprites-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 33.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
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
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sprites Authentication
  slug: sprites-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sprites Domain Security
  slug: sprites-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sprites
tags:
- Company
- Advertising
- Artificial Intelligence
- AI Agents
- Marketing Automation
- Video Ads
- MCP
website: https://sprites.ai/
---
