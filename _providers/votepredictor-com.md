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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/votepredictor-com/llms/votepredictor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/votepredictor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/votepredictor-com/mcp/votepredictor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/votepredictor-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/votepredictor-com/hosts/votepredictor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/votepredictor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/votepredictor-com/vendors/votepredictor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/votepredictor-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/votepredictor-com/security/votepredictor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/votepredictor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://votepredictor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://votepredictor.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://votepredictor.com/developers
coverage:
  checked: '2026-11-28'
  detail: The developer portal at https://votepredictor.com/developers is a JavaScript‑rendered Next.js site, providing no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://votepredictor.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: VotePredictor provides a public API and MCP server delivering daily election forecasts for U.S. Senate, House, and Governor races, along with detailed congressional and Supreme Court predictions. The service offers free JSON endpoints without authentication, covering race data, pollster information, methodology, and political issue scores, supporting AI assistants and developers.
image: https://votepredictor.com/opengraph-image?85c1272b440be70b
layout: provider
mcp_servers:
- description: Remote MCP server at votepredictor.com.
  name: VotePredictor MCP Server
  slug: votepredictor-com-mcp-yml
modified: '2026-11-28'
name: VotePredictor
nav: Providers
network: true
overview: 'VotePredictor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Election, Forecast, and Politics.


  VotePredictor''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VotePredictor Domain Security
  slug: votepredictor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: votepredictor-com
tags:
- Company
- Election
- Forecast
- Politics
website: https://votepredictor.com/
---
