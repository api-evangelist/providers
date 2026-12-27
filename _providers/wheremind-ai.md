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
- description: Wheremind provides a hosted MCP server offering real‑time maps, places, geocoding, and routing data for AI applications.
  name: Wheremind Maps MCP
  slug: wheremind-maps-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/wheremind-ai/llms/wheremind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wheremind-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wheremind-ai/mcp/wheremind-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wheremind-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wheremind-ai/well-known/wheremind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wheremind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wheremind-ai/hosts/wheremind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wheremind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/wheremind-ai/vendors/wheremind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wheremind-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wheremind-ai/security/wheremind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheremind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wheremind.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://wheremind.ai/faq
- group: docs
  title: ''
  type: APIReference
  url: https://wheremind.ai/maps-mcp
- group: operate
  title: ''
  type: Support
  url: https://wheremind.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wheremind.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wheremind.ai/privacy
- group: agent
  title: ''
  type: llms.txt
  url: https://wheremind.ai/llms.txt
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 0
    url: https://api.wheremind.ai/openapi.json
  - status: 404
    url: https://wheremind.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wheremind provides a hosted MCP (Model‑Connect‑Protocol) server that offers real‑time maps, places, geocoding, and turn‑by‑turn routing data to AI applications such as Claude, ChatGPT, Cursor, and Claude Code. Users can sign up for a free beta, obtain a bearer token, and integrate the service via a simple HTTP endpoint without managing API keys. The platform sources its location data from Google Maps Platform and presents it through a straightforward JSON API, enabling AI agents to retrieve accurate place information, address coordinates, and route directions instead of fabricating them.
image: https://wheremind.ai/og-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at wheremind.ai.
  name: Wheremind MCP Server
  slug: wheremind-ai-mcp-yml
modified: '2026-11-28'
name: Wheremind
nav: Providers
network: true
overview: 'Wheremind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mapping, Geocoding, Routing, and MCP.


  Wheremind''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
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
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wheremind Domain Security
  slug: wheremind-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wheremind-ai
tags:
- Artificial Intelligence
- Mapping
- Geocoding
- Routing
- MCP
- Free Beta
website: https://wheremind.ai/
---
