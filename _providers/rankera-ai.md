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
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rankera provides AI-driven brand visibility services via its API. Documentation is at the main website but no machine‑readable contract was found.
  name: Rankera API
  slug: rankera-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rankera-ai/llms/rankera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankera-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankera-ai/mcp/rankera-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankera-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rankera-ai/well-known/rankera-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankera-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankera-ai/hosts/rankera-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankera-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankera-ai/vendors/rankera-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankera-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rankera-ai/security/rankera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankera.ai/
- group: company
  title: ''
  type: Blog
  url: https://rankera.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rankera.ai/
coverage:
  checked: '2026-11-23'
  detail: The provider's website offers documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://rankera.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rankera provides AI-driven brand visibility services, ensuring that brands are cited in ChatGPT, Perplexity, and Google AI overviews. Their platform publishes brand mentions across multiple channels including Medium articles, YouTube videos, Shorts, Instagram Reels, and GitHub Gists, with daily tracking and reporting. Pricing starts at $250 per month, offering scalable plans for small businesses to enterprises, and includes competitor research, keyword tracking, and white‑label reporting.
layout: provider
mcp_servers:
- description: Remote MCP server at rankera.ai.
  name: Rankera MCP Server
  slug: rankera-ai-mcp-yml
modified: '2026-11-22'
name: Rankera
nav: Providers
network: true
overview: 'Rankera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, SEO, Brand Visibility, and Software-as-a-Service.


  Rankera''s developer surface includes engineering blog, pricing, and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rankera Domain Security
  slug: rankera-ai-domain-security
  summary_line: TLSv1.3
slug: rankera-ai
tags:
- Artificial Intelligence
- Marketing
- SEO
- Brand Visibility
- Software-as-a-Service
website: https://rankera.ai/
---
