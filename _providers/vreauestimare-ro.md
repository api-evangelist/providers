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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server providing tool list for VreauEstimare.ro business page lookup and claim operations.
  name: VreauEstimare MCP
  slug: vreauestimare-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/vreauestimare-ro/llms/vreauestimare-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vreauestimare-ro-llms.txt
- group: agent
  href: https://artifacts.apis.io/vreauestimare-ro/mcp/vreauestimare-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vreauestimare-ro-mcp.yml
- group: other
  href: https://artifacts.apis.io/vreauestimare-ro/hosts/vreauestimare-ro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vreauestimare-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/vreauestimare-ro/vendors/vreauestimare-ro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vreauestimare-ro-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vreauestimare
- group: auth
  href: https://artifacts.apis.io/vreauestimare-ro/security/vreauestimare-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vreauestimare-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vreauestimare.ro/
- group: docs
  title: ''
  type: Documentation
  url: https://vreauestimare.ro/mcp/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://vreauestimare.ro/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: VreauEstimare.ro is a Romanian online platform that provides free price estimations for various trades and services. Users can instantly calculate the approximate cost of a renovation, repair, or other service across Romania without creating an account. The site also recommends local specialists based on the calculated estimate, offering a convenient way to connect with professionals. It operates under the legal entity Ichim C.A. Alexandru Persoană Fizică Autorizată, and includes contact information and a range of social media links.
image: https://vreauestimare.ro/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vreauestimare.ro.
  name: VreauEstimare.ro MCP Server
  slug: vreauestimare-ro-mcp-yml
modified: '2026-12-20'
name: VreauEstimare.ro
nav: Providers
network: true
overview: 'VreauEstimare.ro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Estimation, Tradespeople, and Romania.


  VreauEstimare.ro''s developer surface includes documentation and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 4.8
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
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VreauEstimare.ro Domain Security
  slug: vreauestimare-ro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vreauestimare-ro
tags:
- Company
- Price Estimation
- Tradespeople
- Romania
website: https://vreauestimare.ro/
---
