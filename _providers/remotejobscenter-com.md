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
- description: API reference (currently unavailable)
  name: Remote Jobs Center API
  slug: remote-jobs-center-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/remotejobscenter-com/llms/remotejobscenter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remotejobscenter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/remotejobscenter-com/mcp/remotejobscenter-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remotejobscenter-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/remotejobscenter-com/hosts/remotejobscenter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remotejobscenter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remotejobscenter-com/vendors/remotejobscenter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remotejobscenter-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remotejobscenter-com/security/remotejobscenter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remotejobscenter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remotejobscenter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://remotejobscenter.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remotejobscenter.com/privacy/
- group: agent
  title: ''
  type: llms.txt
  url: https://remotejobscenter.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://remotejobscenter.com/remote-jobs/
coverage:
  checked: '2026-11-23'
  detail: API reference page https://remotejobscenter.com/api returns 404 and no OpenAPI spec is available.
  evidence:
  - status: 404
    url: https://remotejobscenter.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Remote Jobs Center exists to make finding legitimate remote work simpler and safer. It cuts through scams, ghost listings, and noise, curating vetted remote job boards and services, providing practical guides, and clearly disclosing any affiliate relationships. The platform helps remote job seekers focus on real opportunities and offers a hiring index, company listings, and a remote‑jobs marketplace.
layout: provider
mcp_servers:
- description: Remote MCP server at remotejobscenter.com.
  name: Remote Jobs Center MCP Server
  slug: remotejobscenter-com-mcp-yml
modified: '2026-11-23'
name: Remote Jobs Center
nav: Providers
network: true
overview: 'Remote Jobs Center is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Work, Job Board, Marketplace, Careers, and Company.


  Remote Jobs Center''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 63.3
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
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remote Jobs Center Domain Security
  slug: remotejobscenter-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remotejobscenter-com
tags:
- Remote Work
- Job Board
- Marketplace
- Careers
- Company
website: https://remotejobscenter.com/
---
