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
- description: API for querying Dubai property records via Model Context Protocol.
  name: Dubai Diligence API
  slug: dubai-diligence-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/dubaidiligence-com/llms/dubaidiligence-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dubaidiligence-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dubaidiligence-com/mcp/dubaidiligence-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dubaidiligence-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dubaidiligence-com/hosts/dubaidiligence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dubaidiligence-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dubaidiligence-com/vendors/dubaidiligence-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dubaidiligence-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dubaidiligence.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dubaidiligence.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://dubaidiligence.com/press
- group: start
  title: ''
  type: Login
  url: https://dubaidiligence.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dubaidiligence.com/developers
- group: company
  title: ''
  type: Blog
  url: https://dubaidiligence.com/blog
- group: auth
  href: https://artifacts.apis.io/dubaidiligence-com/security/dubaidiligence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dubaidiligence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dubaidiligence.com/
created: '2026-11-06'
description: 'Independent due diligence for Dubai real estate, built on verified Dubai Land Department transaction and rent data: developer track records, project analysis, and Diligence Reports. Provides free, commission‑free property price, rental yield, and market analysis tools for investors and professionals.'
layout: provider
mcp_servers:
- description: Remote MCP server at dubaidiligence.com.
  name: Dubai Diligence MCP Server
  slug: dubaidiligence-com-mcp-yml
modified: '2026-11-06'
name: Dubai Diligence
nav: Providers
network: true
overview: 'Dubai Diligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data, Analytics, Investment, and Dubai.


  Dubai Diligence''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dubai Diligence Domain Security
  slug: dubaidiligence-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dubaidiligence-com
tags:
- Real Estate
- Data
- Analytics
- Investment
- Dubai
website: https://dubaidiligence.com/
---
