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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only price data for sealed Pokémon TCG products via MCP.
  name: Zardix MCP API
  slug: zardix-mcp-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/zardix-com/llms/zardix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zardix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zardix-com/mcp/zardix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zardix-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/zardix-com/hosts/zardix-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zardix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zardix-com/vendors/zardix-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zardix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zardix.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zardix.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://zardix.com/releases
- group: auth
  href: https://artifacts.apis.io/zardix-com/security/zardix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zardix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zardix.com
- group: docs
  title: ''
  type: Documentation
  url: https://zardix.com/agents
- group: docs
  title: ''
  type: APIReference
  url: https://zardix.com/mcp
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://zardix.com/mcp
  - status: 200
    url: https://zardix.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Zardix provides verified pricing data for sealed Pokémon TCG products sourced from eBay and TCGplayer. Through its remote MCP server, it offers read‑only access to up‑to‑date market prices for over 1,270 product listings, covering multiple languages and regions. The service is intended for developers building price‑comparison tools, market analytics, or inventory management solutions for the trading‑card community.
examples:
- key_count: 3
  name: Zardix Mcp Tools
  slug: zardix-com-mcp-tools
image: https://zardix.com/api/og/home.png?v=5
layout: provider
mcp_servers:
- description: Remote MCP server at zardix.com.
  name: Zardix MCP Server
  slug: zardix-com-mcp-yml
modified: '2026-12-23'
name: Zardix
nav: Providers
network: true
overview: 'Zardix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Price Tracking, Pokémon TCG, and sealed products.


  Zardix''s developer surface includes changelog, documentation, API reference, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 14.3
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zardix Domain Security
  slug: zardix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zardix-com
tags:
- Price Tracking
- Pokémon TCG
- sealed products
website: https://zardix.com
---
