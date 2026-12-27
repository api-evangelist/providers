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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/golfdata-online/llms/golfdata-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golfdata-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/golfdata-online/mcp/golfdata-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/golfdata-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/golfdata-online/well-known/golfdata-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golfdata-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/golfdata-online/hosts/golfdata-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golfdata-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/golfdata-online/vendors/golfdata-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golfdata-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/golfdata-online/security/golfdata-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golfdata-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://golfdata.online/
coverage:
  checked: '2026-11-10'
  detail: API reference URL https://golfdata.online/api returns 404, and no OpenAPI or other contract is published.
  evidence:
  - status: 404
    url: https://golfdata.online/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GolfData Online provides AI readiness checks for golf clubs, allowing users to assess whether AI tools like ChatGPT, Claude, Perplexity, Gemini, and Meta AI can read their club website. The service offers a free score and three actionable fixes within 30 seconds, aiming to help clubs improve digital accessibility and engagement.
image: https://golfdata.online/en/opengraph-image?123a47e19b5611c9
layout: provider
mcp_servers:
- description: Remote MCP server at golfdata.online.
  name: GolfData Online MCP Server
  slug: golfdata-online-mcp-yml
modified: '2026-11-10'
name: GolfData Online
nav: Providers
network: true
overview: GolfData Online is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Artificial Intelligence, Sports, Data, and Analytics.
random_paper: 4
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/golfdata-online/golfdata-online-2026-12-08T212815.png
security:
- kind: domain-security
  name: GolfData Online Domain Security
  slug: golfdata-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: golfdata-online
tags:
- Golf
- Artificial Intelligence
- Sports
- Data
- Analytics
website: https://golfdata.online/
---
