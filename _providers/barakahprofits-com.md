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
- description: MCP API offering halal stock screening tools.
  name: Barakah Profits MCP
  slug: barakah-profits-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/barakahprofits-com/mcp/barakahprofits-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/barakahprofits-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/barakahprofits-com/hosts/barakahprofits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/barakahprofits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/barakahprofits-com/vendors/barakahprofits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/barakahprofits-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/barakahprofits-com/security/barakahprofits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barakahprofits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://barakahprofits.com/
- group: company
  title: ''
  type: Blog
  url: https://barakahprofits.com/blog
created: '2026-11-02'
description: Barakah Profits teaches a comprehensive Halal Value Investing framework that combines compliance with Islamic principles and rigorous value investing analysis. Most Muslim investors only get one half—either compliance or value—but our approach delivers both, offering evidence‑based, patient investment strategies. Visitors can take the free Halal Stock Scorecard to assess stocks against our dual criteria.
image: https://assets.cdn.filesafe.space/iFZ6mY63zyailRiIBIsc/media/362b2963-6b9c-4aaa-858f-27feed0ff14a.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.barakahprofits.com.
  name: Barakah Profits MCP Server
  slug: barakahprofits-com-mcp-yml
modified: '2026-11-02'
name: Barakah Profits
nav: Providers
network: true
overview: 'Barakah Profits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Halal, Investing, Finance, Education, and Ethics.


  Barakah Profits'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 7.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Barakah Profits Domain Security
  slug: barakahprofits-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: barakahprofits-com
tags:
- Halal
- Investing
- Finance
- Education
- Ethics
website: https://barakahprofits.com/
---
