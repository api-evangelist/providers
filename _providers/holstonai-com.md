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
    markdown_negotiation: true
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public MCP server providing tools for AI visibility, quoting, ROI calculations, etc.
  name: Holston AI MCP
  slug: holston-ai-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/holstonai-com/llms/holstonai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holstonai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/holstonai-com/mcp/holstonai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/holstonai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/holstonai-com/well-known/holstonai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holstonai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/holstonai-com/hosts/holstonai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holstonai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/holstonai-com/vendors/holstonai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holstonai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/holstonai-com/security/holstonai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holstonai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holstonai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://holstonai.com/services
created: '2026-11-11'
description: Holston AI is a local AI partner based in East Tennessee, offering AI agents that handle phone calls, text follow‑ups, Google review requests, and custom AI solutions for small businesses. Their services include AI receptionists, lead intake agents, missed‑call text back, private LLM deployment, and workflow automation, aimed at boosting customer engagement and operational efficiency.
image: https://holstonai.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at holstonai.com.
  name: Holston AI MCP Server
  slug: holstonai-com-mcp-yml
modified: '2026-11-11'
name: Holston AI
nav: Providers
network: true
overview: 'Holston AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Local Business, Automation, Small Business, and East Tennessee.


  Holston AI''s developer surface includes pricing and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holstonai-com/holstonai-com-2026-12-08T214851.png
security:
- kind: domain-security
  name: Holston AI Domain Security
  slug: holstonai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holstonai-com
tags:
- Artificial Intelligence
- Local Business
- Automation
- Small Business
- East Tennessee
website: https://holstonai.com/
---
