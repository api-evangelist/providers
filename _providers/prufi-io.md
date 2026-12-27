---
access_model:
  confidence: medium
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
  - security
  trial: false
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
    openapi_examples: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI clients such as Claude, Cursor, Codex, ChatGPT, VS Code, Gemini and Windsurf work with a creator's Prufi Drops and Delivery Health d
  name: Prufi MCP Server
  slug: prufi-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/prufi-io/plans/prufi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prufi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prufi-io/conventions/prufi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prufi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prufi-io/authentication/prufi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prufi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/prufi-io/lifecycle/prufi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prufi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prufi-io/lifecycle/prufi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prufi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prufi-io/conformance/prufi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prufi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prufi-io/llms/prufi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prufi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/prufi-io/mcp/prufi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prufi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prufi-io/well-known/prufi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prufi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/prufi-io/hosts/prufi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prufi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prufi-io/integrations/prufi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prufi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prufi-io/vendors/prufi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prufi-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://prufi.io/instagram-comment-to-dm
- group: auth
  href: https://artifacts.apis.io/prufi-io/security/prufi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prufi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prufi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prufi.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://prufi.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prufi.io/signup
- group: start
  title: ''
  type: Login
  url: https://prufi.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prufi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prufi.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://prufi.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prufi/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@prufi_io
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/prufi.io/
coverage:
  checked: '2026-12-25'
  detail: Prufi's only API is a remote MCP server at prufi.io/api/mcp. Its docs page lists eight tools, and an anonymous GET returns discovery JSON with the tool names. No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published, and the tool input schemas need a prufi_live_ Bearer key (tools/list answers 401 without one).
  evidence:
  - status: 200
    url: https://prufi.io/mcp
  - status: 200
    url: https://prufi.io/api/mcp
  - status: 200
    url: https://prufi.io/.well-known/oauth-protected-resource
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Prufi is a free, unlimited Instagram comment-to-DM tool for creators, run by Semghouli Global LLC (Wyoming, USA). Fans comment a keyword on a Reel, Story or Live and receive the creator's resource (a "Drop") by DM on a tracked hosted page, built on Meta's official Instagram API with Instagram Login. Features include follow gates, Story reply and mention automation, Delivery Health per-fan tracking, a Discover feed with share kits, optional cross-creator Drop distribution, and a remote MCP server (Streamable HTTP, Bearer API key) for Claude, Cursor, ChatGPT and other AI clients.
examples:
- key_count: 9
  name: Prufi Mcp Discovery Get Response
  slug: prufi-io-mcp-discovery-get-response
image: https://prufi.io/opengraph-image?391dec7a95500d56
layout: provider
mcp_servers:
- description: Official remote Model Context Protocol server (Streamable HTTP) for Prufi, letting AI clients (Cursor, Claude, Codex, ChatGPT, VS Code, Copilot, Gemini, Windsurf) read and manage a creator's Instagram
  name: Prufi MCP Server
  slug: prufi-mcp-server
modified: '2026-12-25'
name: Prufi
nav: Providers
network: true
overview: 'Prufi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Instagram, Direct Messaging, Creator Economy, and Marketing Automation.


  Prufi''s developer surface includes authentication, getting-started guide, documentation, pricing, signup flow, YouTube channel, and 19 more developer resources.'
plans:
- name: Prufi Plans Pricing
  plan_count: 5
  slug: prufi-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Prufi Rate Limits
  slug: prufi-io-rate-limits
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 7.1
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prufi Authentication
  slug: prufi-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prufi Domain Security
  slug: prufi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prufi-io
tags:
- Company
- Instagram
- Direct Messaging
- Creator Economy
- Marketing Automation
- Social Media
- MCP
website: https://prufi.io/
---
