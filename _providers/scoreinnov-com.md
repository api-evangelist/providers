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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable tool list via MCP JSON-RPC endpoint.
  name: ScoreInnov MCP
  slug: scoreinnov-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/scoreinnov-com/llms/scoreinnov-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scoreinnov-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scoreinnov-com/mcp/scoreinnov-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scoreinnov-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scoreinnov-com/well-known/scoreinnov-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoreinnov-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoreinnov-com/hosts/scoreinnov-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scoreinnov-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoreinnov-com/vendors/scoreinnov-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scoreinnov-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scoreinnov.com/mentions-legales
- group: start
  title: ''
  type: Login
  url: https://scoreinnov.com/login
- group: company
  title: ''
  type: Blog
  url: https://scoreinnov.com/blog
- group: auth
  href: https://artifacts.apis.io/scoreinnov-com/security/scoreinnov-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoreinnov-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoreinnov.com/
created: '2026-11-23'
description: ScoreInnov provides free tools and a local software suite to measure a company’s dependence on key persons and its immaterial assets. It offers a 10‑question test, a public scanner using public SIREN data, and the ScoreInnov Studio for offline analysis, with published methods and limitations. The service targets French SMEs, offering transparent methodology and open‑source tools.
image: https://scoreinnov.com/static/img/scoreinnov-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at scoreinnov.com.
  name: ScoreInnov MCP Server
  slug: scoreinnov-com-mcp-yml
modified: '2026-11-23'
name: ScoreInnov
nav: Providers
network: true
overview: 'ScoreInnov is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Software-as-a-Service, French, Small Business, and Analytics.


  ScoreInnov''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScoreInnov Domain Security
  slug: scoreinnov-com-domain-security
  summary_line: TLSv1.3
slug: scoreinnov-com
tags:
- Finance
- Software-as-a-Service
- French
- Small Business
- Analytics
website: https://scoreinnov.com/
---
