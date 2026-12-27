---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
api_count: 2
apis:
- description: Free, no-sign-in remote MCP server (Streamable HTTP, JSON-RPC) exposing the Dream Interpreter AI dream dictionary to Claude, ChatGPT and other AI apps. Tools lookup_dream_symbol, search_dream_symbols,
  name: Dream Interpreter AI Dream Dictionary MCP Server
  slug: dream-dictionary-mcp
- description: 'Private remote MCP server for a user''s own Dream Interpreter AI dream journal, listed in the official MCP Registry as ai.dreaminterpreter/journal. OAuth-protected (Bearer, scope "journal"); anonymous '
  name: Dream Interpreter AI Dream Journal MCP Server
  slug: dream-journal-mcp
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/dreaminterpreter-ai/conventions/dreaminterpreter-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dreaminterpreter-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dreaminterpreter-ai/authentication/dreaminterpreter-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreaminterpreter-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dreaminterpreter-ai/scopes/dreaminterpreter-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dreaminterpreter-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/dreaminterpreter-ai/llms/dreaminterpreter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreaminterpreter-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dreaminterpreter-ai/mcp/dreaminterpreter-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dreaminterpreter-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dreaminterpreter-ai/well-known/dreaminterpreter-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreaminterpreter-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreaminterpreter-ai/hosts/dreaminterpreter-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dreaminterpreter-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/dreaminterpreter-ai/integrations/dreaminterpreter-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dreaminterpreter-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dreaminterpreter-ai/vendors/dreaminterpreter-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dreaminterpreter-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dreaminterpreter-ai/security/dreaminterpreter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreaminterpreter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreaminterpreter.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dreaminterpreter.ai/connect
- group: start
  title: ''
  type: Login
  url: https://dreaminterpreter.ai/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreaminterpreter.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreaminterpreter.ai/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://dreaminterpreter.ai/llms.txt
created: '2026-12-24'
description: Dream Interpreter AI (dreaminterpreter.ai) is a consumer AI dream interpretation service published by Tenet Inc. People type a dream on the web or in its iOS and Android apps and receive a personal AI interpretation, and the site publishes a free multilingual A-Z dream dictionary of symbol meanings plus data on the most common dreams by country. It also offers free remote MCP connectors for Claude, ChatGPT and other AI apps, a public dream dictionary server and a private dream journal server, listed in the official MCP Registry.
image: https://dreaminterpreter.ai/static/og-image.png
json_schemas:
- name: common_dream_symbols input
  property_count: 0
  slug: dreaminterpreter-ai-common-dream-symbols-input
- name: dreams_by_country input
  property_count: 1
  slug: dreaminterpreter-ai-dreams-by-country-input
- name: lookup_dream_symbol input
  property_count: 1
  slug: dreaminterpreter-ai-lookup-dream-symbol-input
- name: search_dream_symbols input
  property_count: 1
  slug: dreaminterpreter-ai-search-dream-symbols-input
layout: provider
mcp_servers:
- description: Dream Interpreter AI (Tenet Inc) runs two official remote MCP servers over Streamable HTTP, both listed in the official MCP Registry. The public dream dictionary server needs no sign-in; the dream jou
  name: Dream Interpreter AI MCP Servers
  slug: dream-interpreter-ai-mcp-servers
modified: '2026-12-24'
name: Dream Interpreter AI
nav: Providers
network: true
overview: 'Dream Interpreter AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Dream Interpretation, Dream Dictionary, and Consumer App.


  Dream Interpreter AI''s developer surface includes authentication, documentation, and 14 more developer resources.'
plans:
- name: Dream Interpreter AI Plans Pricing
  plan_count: 0
  slug: dreaminterpreter-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Dream Interpreter AI Rate Limits
  slug: dreaminterpreter-ai-rate-limits
scopes:
- name: Dream Interpreter AI Scopes
  scope_count: 1
  slug: dreaminterpreter-ai-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dream Interpreter AI Authentication
  slug: dreaminterpreter-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dream Interpreter AI Domain Security
  slug: dreaminterpreter-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dreaminterpreter-ai
tags:
- Company
- Artificial Intelligence
- Dream Interpretation
- Dream Dictionary
- Consumer App
- MCP
- Lifestyle
website: https://dreaminterpreter.ai/
---
