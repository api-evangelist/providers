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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PromptSharp provides AI‑generated professional prompts via an MCP server; public documentation is at the guides page.
  name: PromptSharp API
  slug: promptsharp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/promptsharp-ai/plans/promptsharp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptsharp-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/promptsharp-ai/authentication/promptsharp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptsharp-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/promptsharp-ai/llms/promptsharp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptsharp-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/promptsharp-ai/mcp/promptsharp-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/promptsharp-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/promptsharp-ai/mcp/promptsharp-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptsharp-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/promptsharp-ai/hosts/promptsharp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptsharp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptsharp-ai/vendors/promptsharp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptsharp-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://promptsharp.ai/guides/best-ai-video-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://promptsharp.ai/mcp-setup
- group: auth
  href: https://artifacts.apis.io/promptsharp-ai/security/promptsharp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptsharp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptsharp.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://promptsharp.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptsharp.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptsharp.ai/privacy
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.promptsharp.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PromptSharp provides daily AI-generated professional prompts across multiple verticals, delivering concise, copy‑paste ready prompts to help users improve their work. The service offers a free daily prompt, with paid plans for full access, team features, and integration via an MCP server for AI tools. It targets professionals in marketing, sales, engineering, finance, product, and more, emphasizing sharp, actionable content.
image: https://promptsharp.ai/og-promptsharp.png
layout: provider
mcp_servers:
- description: Remote MCP server at promptsharp.ai.
  name: PromptSharp MCP Server
  slug: promptsharp-ai-mcp-yml
modified: '2026-11-21'
name: PromptSharp
nav: Providers
network: true
overview: 'PromptSharp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Content, Professional, and Daily.


  PromptSharp''s developer surface includes authentication, documentation, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: PromptSharp Plans Pricing
  plan_count: 12
  slug: promptsharp-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PromptSharp Authentication
  slug: promptsharp-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PromptSharp Domain Security
  slug: promptsharp-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: promptsharp-ai
tags:
- Artificial Intelligence
- Productivity
- Content
- Professional
- Daily
website: https://promptsharp.ai/
---
