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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: PostRelay Agentic Access
  operation_count: 29
  slug: post-relay-io-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 1
apis:
- description: Remote MCP server that exposes the same PostRelay tools to ChatGPT, Claude, Claude Code, Codex and other MCP clients over HTTP. Clients connect with OAuth 2.1 authorization code + PKCE (dynamic client
  name: PostRelay MCP Server
  slug: post-relay-io-mcp
- baseURL: https://post-relay.io
  baseurl_source: declared
  description: The Public API from PostRelay, for public.
  name: PostRelay Public API
  slug: post-relay-io-public-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/post-relay-io/agentic-access/post-relay-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/post-relay-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/post-relay-io/rate-limits/post-relay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/post-relay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/post-relay-io/plans/post-relay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/post-relay-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/rules/post-relay-io-rules.yml
  title: ''
  type: Spectral
  url: rules/post-relay-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/post-relay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/conventions/post-relay-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/post-relay-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/conventions/post-relay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/post-relay-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/post-relay-io/sandbox/post-relay-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/post-relay-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/post-relay-io/scopes/post-relay-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/post-relay-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/lifecycle/post-relay-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/post-relay-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/errors/post-relay-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/post-relay-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/errors/post-relay-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/post-relay-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/post-relay-io/conformance/post-relay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-relay-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/post-relay-io/overlays/post-relay-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/post-relay-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/post-relay-io/llms/post-relay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-relay-io-llms.txt
- group: build
  href: https://artifacts.apis.io/post-relay-io/mcp/post-relay-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/post-relay-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/post-relay-io/mcp/post-relay-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/post-relay-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/post-relay-io/well-known/post-relay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/post-relay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/post-relay-io/hosts/post-relay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/post-relay-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/post-relay-io/integrations/post-relay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/post-relay-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/post-relay-io/vendors/post-relay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/post-relay-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://post-relay.io/docs/mcp
- group: auth
  href: https://artifacts.apis.io/post-relay-io/authentication/post-relay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/post-relay-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://post-relay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://post-relay.io/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://post-relay.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://post-relay.io/pricing
- group: start
  title: ''
  type: Login
  url: https://post-relay.io/auth
- group: start
  title: ''
  type: SignUp
  url: https://post-relay.io/auth?mode=signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://post-relay.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://post-relay.io/terms
- group: auth
  href: https://artifacts.apis.io/post-relay-io/security/post-relay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-relay-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://post-relay.io/privacy
created: '2026-12-25'
description: 'PostRelay is a social publishing service built for AI assistants: one approved creative is fitted to X, LinkedIn, Instagram, YouTube, TikTok and Facebook without cropping, then posted or scheduled with a delivery receipt from each account. It exposes a remote MCP server and a matching OpenAPI tool API secured with OAuth 2.1 (PKCE) or scoped API keys, plus a Studio web app. PostRelay is operated and sold by ELVIVIA GROUP LIMITED, a company registered in England and Wales.'
image: https://post-relay.io/film/land-last.webp
layout: provider
mcp_servers:
- description: Remote MCP server at post-relay.io over streamable HTTP requiring OAuth; 28 tools listed.
  name: PostRelay MCP Server
  slug: postrelay-mcp-server
modified: '2026-12-25'
name: PostRelay
nav: Providers
network: true
overview: 'PostRelay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, Social Media, Publishing, Scheduling, and MCP.


  The PostRelay catalog on APIs.io includes 1 Spectral governance ruleset.


  PostRelay''s developer surface includes sandbox, API reference, authentication, documentation, getting-started guide, pricing, signup flow, and 26 more developer resources.'
plans:
- name: PostRelay Plans Pricing
  plan_count: 3
  slug: post-relay-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 27
  name: PostRelay Rate Limits
  slug: post-relay-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: PostRelay API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 5
  slug: post-relay-io-rules
scopes:
- name: PostRelay Scopes
  scope_count: 8
  slug: post-relay-io-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PostRelay Authentication
  slug: post-relay-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PostRelay Domain Security
  slug: post-relay-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: post-relay-io-delete-published-post
  slug: post-relay-io-delete-published-post
  url: https://artifacts.apis.io/post-relay-io/skills/post-relay-io-delete-published-post.md
- name: post-relay-io-publish-everywhere
  slug: post-relay-io-publish-everywhere
  url: https://artifacts.apis.io/post-relay-io/skills/post-relay-io-publish-everywhere.md
- name: post-relay-io-schedule-and-cancel
  slug: post-relay-io-schedule-and-cancel
  url: https://artifacts.apis.io/post-relay-io/skills/post-relay-io-schedule-and-cancel.md
slug: post-relay-io
tags:
- Company
- Social Media
- Publishing
- Scheduling
- MCP
- AI Agents
- Video
- Content Distribution
website: https://post-relay.io/
---
