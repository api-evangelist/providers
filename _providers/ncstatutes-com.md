---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ncstatutes-com/llms/ncstatutes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ncstatutes-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ncstatutes-com/mcp/ncstatutes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ncstatutes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ncstatutes-com/well-known/ncstatutes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ncstatutes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ncstatutes-com/hosts/ncstatutes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ncstatutes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ncstatutes-com/vendors/ncstatutes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ncstatutes-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ncstatutes-com/security/ncstatutes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncstatutes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ncstatutes.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://ncstatutes.com/examples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ncstatutes.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ncstatutes.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.ncstatutes.com/
coverage:
  checked: '2026-11-19'
  detail: MCP endpoint requires POST with specific Accept headers, blocking unauthenticated access.
  evidence:
  - status: 405
    url: https://mcp.ncstatutes.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-19'
description: SmartBump, Inc. provides a free, read‑only AI‑powered service that lets users query North Carolina statutes, session laws, the state constitution, court rules and agency rules via Claude, ChatGPT and other large language model assistants. The platform mirrors official legal texts from ncleg.gov, OAH and nccourts.gov, refreshing weekly, and offers endpoints for searching by topic or citation, retrieving definitions, amendment histories, and diff comparisons. It is intended for defense attorneys, paralegals, law students, journalists and the public, with no account required and no usage limits.
image: https://ncstatutes.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ncstatutes.com.
  name: SmartBump, Inc. MCP Server
  slug: ncstatutes-com-mcp-yml
modified: '2026-11-19'
name: SmartBump, Inc.
nav: Providers
network: true
overview: 'SmartBump, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Law, North Carolina, and Open Data.


  SmartBump, Inc.''s developer surface includes getting-started guide and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartBump, Inc. Domain Security
  slug: ncstatutes-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ncstatutes-com
tags:
- Legal Tech
- Artificial Intelligence
- Law
- North Carolina
- Open Data
website: https://ncstatutes.com/
---
