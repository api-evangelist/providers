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
    protected_resource_metadata: false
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
- description: Remote Model Context Protocol server (streamable HTTP) that lets Claude, ChatGPT, Claude Code, Codex CLI and Cursor (via mcp-remote) query your CodeMouse accounts, repositories and pull-request review
  name: CodeMouse MCP Server
  slug: codemouse-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/codemouse-ai/plans/codemouse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codemouse-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codemouse-ai/conventions/codemouse-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codemouse-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/codemouse-ai/authentication/codemouse-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codemouse-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codemouse-ai/scopes/codemouse-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codemouse-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/codemouse-ai/conformance/codemouse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codemouse-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codemouse-ai/llms/codemouse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codemouse-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/codemouse-ai/mcp/codemouse-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codemouse-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/codemouse-ai/well-known/codemouse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codemouse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/codemouse-ai/hosts/codemouse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codemouse-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/codemouse-ai/integrations/codemouse-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codemouse-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codemouse-ai/vendors/codemouse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codemouse-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codemouse-ai/security/codemouse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codemouse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codemouse.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://codemouse.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://codemouse.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://codemouse.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codemouse.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codemouse.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/codemouse-ai/terms/codemouse-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codemouse-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codemouse-ai/privacy/codemouse-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codemouse-ai-privacy-policy.yml
created: '2026-11-04'
description: CodeMouse (codemouse.ai) is an automated AI code review service for GitHub pull requests, built by Squidcode. Teams install the CodeMouse GitHub App, connect their own Anthropic, OpenAI, Gemini or OpenRouter keys, and every pull request receives a context-aware review using the full repository; when several models are connected their findings are merged into one consolidated review and duplicates already raised by humans or other bots are skipped. Reviews can be triggered with PR comments such as '@codemouse review'. Pricing is $10/month with a 14-day free trial and no AI cost markup (bring your own keys).
image: https://codemouse.ai/og-image.png
layout: provider
mcp_servers:
- description: Official remote Model Context Protocol server (streamable HTTP) from CodeMouse (a Squidcode product) that lets Claude, ChatGPT, Claude Code, Codex CLI and Cursor query a user's CodeMouse accounts, rep
  name: CodeMouse MCP Server
  slug: codemouse-mcp-server
modified: '2026-11-04'
name: CodeMouse
nav: Providers
network: true
overview: 'CodeMouse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Review, Artificial Intelligence, GitHub, and Pull Requests.


  CodeMouse''s developer surface includes authentication, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: CodeMouse Plans Pricing
  plan_count: 1
  slug: codemouse-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: CodeMouse Rate Limits
  slug: codemouse-ai-rate-limits
scopes:
- name: CodeMouse Scopes
  scope_count: 3
  slug: codemouse-ai-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 23.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodeMouse Authentication
  slug: codemouse-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CodeMouse Domain Security
  slug: codemouse-ai-domain-security
  summary_line: TLSv1.3
slug: codemouse-ai
tags:
- Company
- Code Review
- Artificial Intelligence
- GitHub
- Pull Requests
- Developer Tools
- LLM
website: https://codemouse.ai/
---
