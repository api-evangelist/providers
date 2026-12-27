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
- description: TrademarkMind offers trademark search and monitoring tools via its web interface.
  name: TrademarkMind API
  slug: trademarkmind-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/trademarkmind-com/llms/trademarkmind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trademarkmind-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trademarkmind-com/mcp/trademarkmind-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trademarkmind-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/trademarkmind-com/hosts/trademarkmind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trademarkmind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trademarkmind-com/vendors/trademarkmind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trademarkmind-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://trademarkmind.com/status
- group: start
  title: ''
  type: Login
  url: https://trademarkmind.com/login
- group: auth
  href: https://artifacts.apis.io/trademarkmind-com/security/trademarkmind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trademarkmind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trademarkmind.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trademarkmind.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trademarkmind.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://trademarkmind.com/tools
- group: operate
  title: ''
  type: Support
  url: https://trademarkmind.com/contact
created: '2026-11-26'
description: TrademarkMind provides a free online tool to check trademark availability for brand names and logos across the US federal register and international databases. Users can search a name or logo, see similarity matches, and get a quick verdict on potential conflicts without creating an account. The service also shows domain and social‑handle availability, helping businesses assess branding options early in the development process.
image: https://trademarkmind.com/assets/img/og-default.png?v=1790120414
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trademarkmind.com.
  name: TrademarkMind MCP Server
  slug: trademarkmind-com-mcp-yml
modified: '2026-11-26'
name: TrademarkMind
nav: Providers
network: true
overview: 'TrademarkMind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trademarks, Branding, and Search.


  TrademarkMind''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrademarkMind Domain Security
  slug: trademarkmind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trademarkmind-com
tags:
- Company
- Trademarks
- Branding
- Search
website: https://trademarkmind.com/
---
