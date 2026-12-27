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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/openflowmcp-com/llms/openflowmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openflowmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openflowmcp-com/mcp/openflowmcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openflowmcp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openflowmcp-com/well-known/openflowmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openflowmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openflowmcp-com/hosts/openflowmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openflowmcp-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://openflowmcp.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openflowmcp.com/terms
- group: start
  title: ''
  type: Login
  url: https://openflowmcp.com/login
- group: auth
  href: https://artifacts.apis.io/openflowmcp-com/security/openflowmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openflowmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openflowmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openflowmcp.com/#connect
- group: commercial
  title: ''
  type: Pricing
  url: https://openflowmcp.com/#pricing
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known endpoints.
  evidence:
  - status: 404
    url: https://openflowmcp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: openFlow provides an MCP server that generates Google Flow images and videos using AI models such as Claude Code and Cursor. Users can run the service on their own Google accounts, receiving a free quota of 200 images and 3 videos per week, with unlimited generation available for a subscription starting at $8 per month. The platform emphasizes privacy, allowing personal credits and avoiding browser-based interactions, and offers a straightforward API for developers to integrate image and video creation into their applications.
image: https://openflowmcp.com/motion/mcp-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at openflowmcp.com requiring an API key.
  name: openFlow MCP Server
  slug: openflowmcp-com-mcp-yml
modified: '2026-11-19'
name: openFlow
nav: Providers
network: true
overview: 'openFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, MCP, and Open Flow.


  openFlow''s developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.58
      facet: regulatory
      mean: 17.9
      score: 14.0
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: openFlow Domain Security
  slug: openflowmcp-com-domain-security
  summary_line: TLSv1.3
slug: openflowmcp-com
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- MCP
- Open Flow
website: https://openflowmcp.com/
---
