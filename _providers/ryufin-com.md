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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ryufin provides a free API for stock data, offering endpoints such as get_stock_overview and get_financial_history as described on the developer portal.
  name: Ryufin API
  slug: ryufin-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/ryufin-com/conformance/ryufin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ryufin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ryufin-com/llms/ryufin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ryufin-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ryufin-com/mcp/ryufin-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ryufin-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ryufin-com/hosts/ryufin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ryufin-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://ryufin.com/world/eu/registered-number-03564138
- group: auth
  href: https://artifacts.apis.io/ryufin-com/security/ryufin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryufin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ryufin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ryufin.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ryufin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ryufin.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://ryufin.com/imprint
created: '2026-11-23'
description: Ryufin provides free stock research and data aggregation directly from primary sources such as IEX, SEC EDGAR, and macroeconomic databases. The platform offers tools to explore the entire stock universe, compare sectors, view ETFs, and access company fundamentals, filings, and macro indicators. It aims to empower investors and analysts with transparent, up-to-date financial information without cost, while complying with data provider terms. Ryufin’s services include a searchable explore interface, customizable screens, and API access for developers.
image: https://ryufin.com/opengraph-image?06543a50dde715b2
layout: provider
mcp_servers:
- description: Remote MCP server at ryufin.com.
  name: Ryufin MCP Server
  slug: ryufin-com-mcp-yml
modified: '2026-11-23'
name: Ryufin
nav: Providers
network: true
overview: 'Ryufin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Research, Data Aggregation, and Investment Tools.


  Ryufin''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Ryufin Domain Security
  slug: ryufin-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ryufin-com
tags:
- Finance
- Stock Research
- Data Aggregation
- Investment Tools
website: https://ryufin.com/
---
