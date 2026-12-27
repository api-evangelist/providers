---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer guides for integrating SearchConsole.ai MCP read‑only API with AI agents.
  name: SearchConsole AI Guides
  slug: searchconsole-ai-guides
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/searchconsole-ai/llms/searchconsole-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchconsole-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/searchconsole-ai/mcp/searchconsole-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/searchconsole-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/searchconsole-ai/well-known/searchconsole-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searchconsole-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/searchconsole-ai/hosts/searchconsole-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searchconsole-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/searchconsole-ai/vendors/searchconsole-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searchconsole-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/searchconsole-ai/packages/searchconsole-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/searchconsole-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/searchconsole-ai/packages/searchconsole-ai-packages.yml
  title: ''
  type: Packages
  url: packages/searchconsole-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searchconsole.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searchconsole.ai/privacy
- group: auth
  href: https://artifacts.apis.io/searchconsole-ai/security/searchconsole-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchconsole-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchconsole.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://searchconsole.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://searchconsole.ai/mcp-setup
- group: operate
  title: ''
  type: Support
  url: https://searchconsole.ai/knowledge-base
created: '2026-11-23'
description: SearchConsole.ai provides a free, read‑only MCP server that connects Google Search Console data to AI agents like Codex, ChatGPT, Claude, Cursor, and Grok Bot. It enables agents to audit real Search Console metrics, generate SEO improvement suggestions, and automate content planning without requiring direct Google API integration. The service offers guides, pricing, and a knowledge base for developers to integrate search data into AI workflows.
image: https://searchconsole.ai/searchconsoleai-social.png
layout: provider
mcp_servers:
- description: Remote MCP server at searchconsole.ai.
  name: SearchConsole.ai MCP Server
  slug: searchconsole-ai-mcp-yml
modified: '2026-11-23'
name: SearchConsole.ai
nav: Providers
network: true
overview: 'SearchConsole.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Search Console, MCP, and Developer Tools.


  SearchConsole.ai''s developer surface includes documentation, getting-started guide, support, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 16.4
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
- kind: domain-security
  name: SearchConsole.ai Domain Security
  slug: searchconsole-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: searchconsole-ai
tags:
- SEO
- Artificial Intelligence
- Search Console
- MCP
- Developer Tools
- Company
website: https://searchconsole.ai/
---
