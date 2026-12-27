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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that connects external AI clients to Flux projects to read projects and parts, hand hardware design work to the Flux agent, publish component ver
  name: Flux MCP Server
  slug: flux-mcp-server
- description: GraphQL API documented at api.flux.ai, which describes it as an invite-only private beta, with queries for account, me, organization, project and user and mutations to start datasheet-extraction and i
  name: Flux API (GraphQL)
  slug: flux-graphql-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/flux-ai/rate-limits/flux-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flux-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flux-ai/plans/flux-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flux-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flux-ai/changelog/flux-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flux-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/flux-ai/conventions/flux-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flux-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/flux-ai/conventions/flux-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flux-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flux-ai/authentication/flux-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flux-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flux-ai/scopes/flux-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flux-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api.flux.ai/docs/intro/
- group: design
  href: https://artifacts.apis.io/flux-ai/lifecycle/flux-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flux-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flux-ai/conformance/flux-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flux-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flux-ai/llms/flux-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flux-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/flux-ai/llms/flux-ai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flux-ai-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/flux-ai/mcp/flux-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flux-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flux-ai/well-known/flux-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flux-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/flux-ai/hosts/flux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flux-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/flux-ai/integrations/flux-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flux-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flux-ai/vendors/flux-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flux-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flux-ai/security/flux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flux.ai/p
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flux.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flux.ai/Introduction/flux-walkthrough-project
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flux.ai/p/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.flux.ai/p/company-news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.flux.ai/p/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flux.ai
- group: auth
  title: ''
  type: Security
  url: https://www.flux.ai/p/security
- group: operate
  title: ''
  type: Support
  url: https://www.flux.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://www.flux.ai/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildwithflux
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.flux.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.flux.ai/legal/privacy-statement
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.flux.ai/llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/BuildWithFlux
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/67182657/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC5CsglCHQBd4-WFrZmqzVyw
created: '2026-12-16'
description: Flux (flux.ai, operated by Defy Gravity Inc. per its privacy statement) is a cloud-based AI hardware engineering platform for complete device design. Teams design schematics and printed circuit boards (ECAD), mechanical enclosures (MCAD) and firmware together in the browser, working with an AI agent that drafts, reviews, routes and lays out designs, backed by a public parts library, version control and simulation. Flux also publishes Model Context Protocol (MCP) servers at app.flux.ai/mcp so external AI agents can hand off hardware work or drive project operations directly. Surfaced via the API Evangelist harvest backlog (vc-portfolio; backed by Essence VC, Uncork Capital, 8VC and Bain Capital Ventures).
image: https://www.flux.ai/static/cdn-assets/astro/marketing/802d0cdca94967a726876c87ad16f5cc00d9029181e8e31fc63f068b7d4ede46.jpg
layout: provider
mcp_servers:
- description: Official remote MCP servers run by Flux (flux.ai). The main server at https://app.flux.ai/mcp lets an external AI client read projects and parts, hand hardware design work to the Flux agent in a desig
  name: Flux MCP Server
  slug: flux
modified: '2026-12-16'
name: Flux
nav: Providers
network: true
overview: 'Flux is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics Design, PCB Design, Hardware Engineering, and Artificial Intelligence.


  Flux''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Flux Plans Pricing
  plan_count: 4
  slug: flux-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Flux Rate Limits
  slug: flux-ai-rate-limits
scopes:
- name: Flux Scopes
  scope_count: 3
  slug: flux-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.4
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flux Authentication
  slug: flux-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flux Domain Security
  slug: flux-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flux-ai
tags:
- Company
- Electronics Design
- PCB Design
- Hardware Engineering
- Artificial Intelligence
- CAD
- MCP
website: https://www.flux.ai/p
---
