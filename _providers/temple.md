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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/temple/security/temple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temple-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.temple.capital/
- group: agent
  href: https://artifacts.apis.io/temple/llms/temple-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temple-llms.txt
- group: agent
  href: https://artifacts.apis.io/temple/mcp/temple-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/temple-mcp.yml
created: '2026-07-17'
description: Temple Capital is a cryptocurrency trading firm founded in 2018 that specializes in the algorithmic trading of liquid digital assets using machine learning technology. The firm has a seven-year live fund track record and manages over $75 million in assets on behalf of a diversified investor base, supported by a team of roughly 25 investment professionals across quantitative research, engineering, and operations. Backed by investors including Pantera Capital and Bain Capital, Temple Capital operates as a quantitative crypto hedge fund and does not currently publish a first-party developer API; its temple.capital marketing site is Wix-hosted and exposes a generic Wix Site MCP endpoint for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/temple.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.temple.capital over HTTP; 7 tools listed.
  name: Temple MCP Server
  slug: temple-capital-site
modified: '2026-07-21'
name: Temple
nav: Providers
network: true
overview: Temple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, Hedge Funds, and Algorithmic Trading.
random_paper: 7
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.6
      score: 2.0
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.04
  coverage:
    artifact_dirs: 5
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
  previous_composite: 3.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/temple/temple-2026-09-02T163041.png
security:
- kind: domain-security
  name: Temple Domain Security
  slug: temple-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: temple
tags:
- Company
- Cryptocurrency
- Digital Assets
- Hedge Funds
- Algorithmic Trading
- Quantitative Trading
- Machine Learning
- Asset Management
- Investment
website: https://www.temple.capital/
---
