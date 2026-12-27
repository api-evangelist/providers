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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/habitus-associates-co-ltd/mcp/habitus-associates-co-ltd-mcp.yml
  title: Artue MCP server (search_artworks)
  type: MCPServer
  url: mcp/habitus-associates-co-ltd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/habitus-associates-co-ltd/llms/habitus-associates-co-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/habitus-associates-co-ltd-llms.txt
- group: auth
  href: https://artifacts.apis.io/habitus-associates-co-ltd/security/habitus-associates-co-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habitus-associates-co-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artue.io
created: '2026-07-17'
description: 'Habitus Associates Co., Ltd. is the company behind Artue (artue.io), an AI-powered online marketplace for original artworks by Korean and international artists. Artue lets collectors discover, purchase, and resell paintings, photography, sculptures, and prints, with natural-language search that finds works by mood, color, style, room type, or budget. The platform is explicitly agent-native: it publishes an llms.txt and ships a hosted Model Context Protocol (MCP) server so AI assistants such as Claude and ChatGPT can search its collection directly. Backed by 500 Global and surfaced into the API Evangelist network from that portfolio.'
image: https://artue.io/favicon/favicon-96x96.png
layout: provider
mcp_servers:
- description: Remote MCP server at artue.io over HTTP; 1 tool listed.
  name: Artue MCP server (search_artworks)
  slug: artue-mcp
modified: '2026-07-19'
name: Artue
nav: Providers
network: true
overview: Artue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Art, Marketplace, E-Commerce, and Artificial Intelligence.
random_paper: 12
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 6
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/habitus-associates-co-ltd/habitus-associates-co-ltd-2026-07-25T220515.png
security:
- kind: domain-security
  name: Artue Domain Security
  slug: habitus-associates-co-ltd-domain-security
  summary_line: TLSv1.3
slug: habitus-associates-co-ltd
tags:
- Company
- Art
- Marketplace
- E-Commerce
- Artificial Intelligence
- MCP
- South Korea
- Discovery
website: https://artue.io
---
