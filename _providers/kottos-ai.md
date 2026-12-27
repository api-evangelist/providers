---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Self-serve LLM inference gateway with an OpenAI-compatible surface (and an Anthropic-compatible base for Claude Code) that forwards requests to AI providers with the caller's own provider keys, routes
  name: Kottos AI Gateway API
  slug: kottos-ai-gateway-api
- description: Remote MCP server (Streamable HTTP, no account or key) listed in Claude's connectors directory. list_models names every model Kottos AI lists prices for; compare_venues returns, for one model, each ve
  name: Kottos AI Observatory MCP Server
  slug: kottos-ai-observatory-mcp
- description: 'Remote MCP server (Streamable HTTP, OAuth sign-in through Cloudflare Access with an email code, GitHub or Google) that lets an agent work on its own Kottos AI account: create_account, whoami, set_toke'
  name: Kottos AI Account MCP Server
  slug: kottos-ai-account-mcp
- description: 'Public JSON feeds on data.kottos.ai that the price comparison and live latency probe pages load: prices.json (list prices per model, venue and service tier) and probe.json (time-to-first-token probe m'
  name: Kottos AI Observatory Data Feeds
  slug: kottos-ai-observatory-data
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/kottos-ai/rate-limits/kottos-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kottos-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kottos-ai/plans/kottos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kottos-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kottos-ai/conventions/kottos-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kottos-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kottos-ai/authentication/kottos-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kottos-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kottos-ai/conformance/kottos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kottos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kottos-ai/llms/kottos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kottos-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kottos-ai/mcp/kottos-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kottos-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kottos-ai/well-known/kottos-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kottos-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kottos-ai/hosts/kottos-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kottos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kottos-ai/vendors/kottos-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kottos-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/kottos-ai/packages/kottos-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/kottos-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/kottos-ai/packages/kottos-ai-packages.yml
  title: ''
  type: Packages
  url: packages/kottos-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://kottos.ai/
- group: auth
  href: https://artifacts.apis.io/kottos-ai/security/kottos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kottos-ai-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://kottos.ai/mcp.html
- group: docs
  title: ''
  type: Documentation
  url: https://kottos.ai/routing.html
- group: commercial
  title: ''
  type: Pricing
  url: https://kottos.ai/hosted.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kottos-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kottos-ai/llmbridge
- group: operate
  title: ''
  type: Support
  url: https://github.com/kottos-ai/community
- group: start
  title: ''
  type: Login
  url: https://kottos.ai/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kottos.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kottos.ai/terms.html
- group: other
  title: ''
  type: X
  url: https://x.com/KottosAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kottos.ai/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://kottos.ai/privacy.html
created: '2026-12-24'
description: 'Kottos AI (Kottos AI, Inc.) runs an LLM inference gateway and records what it calls the inference tape: the model and provider, token usage, cache reads and writes, time to first token, errors and the cost of each request, used to route requests to the venue with the best price-performance. The self-serve gateway at api.kottos.ai is OpenAI- and Anthropic-compatible and works with the customer''s own provider keys; the Kottos AI Observatory MCP server publishes list prices and live latency per model and venue with no account, and the Kottos AI Account MCP server (OAuth sign-in) lets an agent create an account, connect Claude Code or Codex and read its own usage. The gateway core, llmbridge, is open source (Apache 2.0) C++.'
image: https://kottos.ai/assets/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at data.kottos.ai over streamable HTTP; 2 tools listed.
  name: Kottos AI MCP Server
  slug: kottos-ai
modified: '2026-12-24'
name: Kottos AI
nav: Providers
network: true
overview: 'Kottos AI is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM Gateway, Inference, and Observability.


  Kottos AI''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: Kottos AI Plans Pricing
  plan_count: 1
  slug: kottos-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Kottos AI Rate Limits
  slug: kottos-ai-rate-limits
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 80.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kottos AI Authentication
  slug: kottos-ai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Kottos AI Domain Security
  slug: kottos-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kottos-ai
tags:
- Company
- Artificial Intelligence
- LLM Gateway
- Inference
- Observability
- MCP
- Routing
- Open Source
website: https://kottos.ai/
---
