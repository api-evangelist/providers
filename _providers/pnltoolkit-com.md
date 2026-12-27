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
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pnltoolkit-com/llms/pnltoolkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pnltoolkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pnltoolkit-com/mcp/pnltoolkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pnltoolkit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pnltoolkit-com/hosts/pnltoolkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pnltoolkit-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pnltoolkit-com/security/pnltoolkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pnltoolkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pnltoolkit.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pnltoolkit.com/privacy
coverage:
  checked: '2026-11-21'
  detail: The provider offers financial calculators via a web app but provides no public API or developer documentation.
  evidence:
  - status: 200
    url: https://pnltoolkit.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: PNL Toolkit provides a suite of web‑based financial calculators and a screenshot maker for investors and traders. Users can model investment returns, dollar‑cost averaging, compound interest, position sizing, trade expectancy, drawdown recovery, spread and fees, and inventory skew. The platform offers free calculators and premium templates, exporting results as PNG or GIF images. It targets individuals and professionals seeking quick, visual financial analysis without needing spreadsheet software.
image: https://pnltoolkit.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at pnltoolkit.com.
  name: PNL Toolkit MCP Server
  slug: pnltoolkit-com-mcp-yml
modified: '2026-11-21'
name: PNL Toolkit
nav: Providers
network: true
overview: PNL Toolkit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Calculator, Investment, Trading, and Web App.
random_paper: 28
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.6
      score: 5.6
      weight: 0.15
    base: 7.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PNL Toolkit Domain Security
  slug: pnltoolkit-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pnltoolkit-com
tags:
- Finance
- Calculator
- Investment
- Trading
- Web App
website: https://pnltoolkit.com/
---
