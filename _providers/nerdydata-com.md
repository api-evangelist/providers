---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nerdydata-com/plans/nerdydata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nerdydata-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nerdydata-com/llms/nerdydata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nerdydata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nerdydata-com/mcp/nerdydata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nerdydata-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/nerdydata-com/hosts/nerdydata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nerdydata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nerdydata-com/vendors/nerdydata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nerdydata-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.nerdydata.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nerdydata
- group: auth
  href: https://artifacts.apis.io/nerdydata-com/security/nerdydata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nerdydata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nerdydata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nerdydata.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nerdydata.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nerdydata.com/terms
created: '2026-11-19'
description: NerdyData provides a searchable database of source code across the web, allowing users to discover technologies, scripts, and HTML used by millions of live domains. The platform indexes over 14.7 million domains and tracks more than 1,130 technologies, offering tools for prospecting, competitor analysis, and market sizing. Users can explore reports, access API documentation, and integrate NerdyData into AI assistants for automated lead generation and technology lookup.
image: https://static.nerdydata.com/img/explorer.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.nerdydata.com requiring an API key.
  name: NerdyData MCP Server
  slug: nerdydata-com-mcp-yml
modified: '2026-11-19'
name: NerdyData
nav: Providers
network: true
overview: 'NerdyData is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Search, and Technology.


  NerdyData''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: NerdyData Plans Pricing
  plan_count: 3
  slug: nerdydata-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NerdyData Domain Security
  slug: nerdydata-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nerdydata-com
tags:
- Company
- Data
- Search
- Technology
website: https://nerdydata.com/
---
