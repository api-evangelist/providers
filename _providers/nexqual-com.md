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
    agent_skills: documented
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nexqual-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nexqual-com/llms/nexqual-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexqual-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexqual-com/mcp/nexqual-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexqual-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nexqual-com/hosts/nexqual-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexqual-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexqual-com/vendors/nexqual-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexqual-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexqual.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexqual.com/privacy
- group: start
  title: ''
  type: Login
  url: https://nexqual.com/login
- group: auth
  href: https://artifacts.apis.io/nexqual-com/security/nexqual-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexqual-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexqual.com/
coverage:
  checked: '2026-11-19'
  detail: Docs page at https://nexqual.com/DOCS contains only stock analysis, no API documentation.
  evidence:
  - status: 200
    url: https://nexqual.com/DOCS
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: Nexqual provides a market intelligence platform that aggregates stock, ETF, and insider data, offering AI‑driven analysis, real‑time feeds, and community discussion tools. Users can explore market trends, receive AI‑generated briefings, and access detailed filings and earnings information across US equities. The service includes features such as Sonar feeds, customizable alerts, and a suite of AI assistants for personalized insights.
image: https://nexqual.com/img/hero/nexqual-hero-poster.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nexqual.com.
  name: Nexqual MCP Server
  slug: nexqual-com-mcp-yml
modified: '2026-11-19'
name: Nexqual
nav: Providers
network: true
overview: Nexqual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Artificial Intelligence, Community, and Stock Analysis.
random_paper: 10
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 20.6
      score: 7.5
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexqual Domain Security
  slug: nexqual-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nexqual-com
tags:
- Finance
- Market Data
- Artificial Intelligence
- Community
- Stock Analysis
website: https://nexqual.com/
---
