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
  - rate-limits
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server (Streamable-HTTP) that lets Ultra-tier users invoke the Council AI multi-model council from Claude Desktop, Claude Code, Cursor, Windsurf and other MCP clients. A '
  name: Council AI MCP Server
  slug: council-ai-mcp-server
artifact_total: 27
common:
- group: operate
  href: https://artifacts.apis.io/council-ai-app/rate-limits/council-ai-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/council-ai-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/council-ai-app/plans/council-ai-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/council-ai-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/council-ai-app/conventions/council-ai-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/council-ai-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/council-ai-app/authentication/council-ai-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/council-ai-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/council-ai-app/llms/council-ai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/council-ai-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/council-ai-app/mcp/council-ai-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/council-ai-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/council-ai-app/well-known/council-ai-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/council-ai-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/council-ai-app/hosts/council-ai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/council-ai-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/council-ai-app/integrations/council-ai-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/council-ai-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/council-ai-app/vendors/council-ai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/council-ai-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/council-ai-app/security/council-ai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/council-ai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://council-ai.app/
- group: docs
  title: Council AI MCP Server
  type: Documentation
  url: https://council-ai.app/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://council-ai.app/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://council-ai.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://council-ai.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://council-ai.app/support
- group: start
  title: ''
  type: SignUp
  url: https://council-ai.app/auth/sign-up
- group: other
  title: ''
  type: Email
  url: mailto:support@council-ai.app
- group: other
  title: ''
  type: X
  url: https://x.com/councilaiapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/councilaiapp
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@councilaiapp
created: '2026-11-04'
description: Council AI (council-ai.app) is a multi-model AI workspace that sends a question, plan, contract, deck or code diff to 21 frontier models from OpenAI, Anthropic, Google, xAI, Mistral, DeepSeek, Alibaba, Moonshot and Z.ai in parallel, then has a moderator synthesize one verdict with a consensus score and the dissenting views listed. It offers a personal RAG document library on its Ultra tier and a hosted Model Context Protocol server at https://mcp.council-ai.app/mcp exposing nine tools (council_query, council_review, council_query_with_rag, library and usage tools) to Claude, Cursor, Windsurf and ChatGPT, authenticated with OAuth 2.1 or a per-user Personal Access Token.
examples:
- key_count: 3
  name: Council AI Mcp Tools List
  slug: council-ai-app-mcp-tools-list
image: https://council-ai.app/og/home.jpg?v=1793739508
json_schemas:
- name: Council Ai App Council Models Input
  property_count: 0
  slug: council-ai-app-council-models-input
- name: Council Ai App Council Models Output
  property_count: 2
  slug: council-ai-app-council-models-output
- name: Council Ai App Council Query Input
  property_count: 6
  slug: council-ai-app-council-query-input
- name: Council Ai App Council Query Output
  property_count: 17
  slug: council-ai-app-council-query-output
- name: Council Ai App Council Query With Rag Input
  property_count: 7
  slug: council-ai-app-council-query-with-rag-input
- name: Council Ai App Council Query With Rag Output
  property_count: 7
  slug: council-ai-app-council-query-with-rag-output
- name: Council Ai App Council Result Input
  property_count: 1
  slug: council-ai-app-council-result-input
- name: Council Ai App Council Result Output
  property_count: 16
  slug: council-ai-app-council-result-output
- name: Council Ai App Council Review Input
  property_count: 5
  slug: council-ai-app-council-review-input
- name: Council Ai App Council Review Output
  property_count: 8
  slug: council-ai-app-council-review-output
- name: Council Ai App Council Usage Input
  property_count: 0
  slug: council-ai-app-council-usage-input
- name: Council Ai App Council Usage Output
  property_count: 3
  slug: council-ai-app-council-usage-output
- name: Council Ai App Library Delete Input
  property_count: 1
  slug: council-ai-app-library-delete-input
- name: Council Ai App Library Delete Output
  property_count: 2
  slug: council-ai-app-library-delete-output
- name: Council Ai App Library List Input
  property_count: 0
  slug: council-ai-app-library-list-input
- name: Council Ai App Library List Output
  property_count: 1
  slug: council-ai-app-library-list-output
- name: Council Ai App Library Search Input
  property_count: 3
  slug: council-ai-app-library-search-input
- name: Council Ai App Library Search Output
  property_count: 1
  slug: council-ai-app-library-search-output
- name: Council Ai App Library Upload Input
  property_count: 5
  slug: council-ai-app-library-upload-input
- name: Council Ai App Library Upload Output
  property_count: 1
  slug: council-ai-app-library-upload-output
layout: provider
mcp_servers:
- description: 'Official hosted Streamable-HTTP MCP server for Council AI (Ultra tier). Exposes the multi-model council, code review, RAG library and usage tools to Claude Desktop, Claude Code, Claude.ai Connectors, '
  name: Council AI MCP Server
  slug: council-ai-mcp-server
modified: '2026-11-04'
name: Council AI
nav: Providers
network: true
overview: 'Council AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Multi-Model, and MCP.


  Council AI''s developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, and 16 more developer resources.'
plans:
- name: Council AI Plans Pricing
  plan_count: 5
  slug: council-ai-app-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Council AI Rate Limits
  slug: council-ai-app-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 66.4
    catalog_earned_first_party: 24.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 26.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Council AI Authentication
  slug: council-ai-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Council AI Domain Security
  slug: council-ai-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: council-ai-app
tags:
- Company
- Artificial Intelligence
- LLM
- Multi-Model
- MCP
- RAG
- Code Review
- Consensus
website: https://council-ai.app/
---
