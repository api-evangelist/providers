---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pumpdata-fun/plans/pumpdata-fun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pumpdata-fun-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pumpdata-fun/llms/pumpdata-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pumpdata-fun-llms.txt
- group: other
  href: https://artifacts.apis.io/pumpdata-fun/a2a/pumpdata-fun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pumpdata-fun-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pumpdata-fun/mcp/pumpdata-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pumpdata-fun-mcp.yml
- group: other
  href: https://artifacts.apis.io/pumpdata-fun/hosts/pumpdata-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pumpdata-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/pumpdata-fun/vendors/pumpdata-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pumpdata-fun-vendors.yml
- group: build
  href: https://artifacts.apis.io/pumpdata-fun/packages/pumpdata-fun-packages.yml
  title: ''
  type: SDKs
  url: packages/pumpdata-fun-packages.yml
- group: build
  href: https://artifacts.apis.io/pumpdata-fun/packages/pumpdata-fun-packages.yml
  title: ''
  type: Packages
  url: packages/pumpdata-fun-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pumpdata.fun/status
- group: auth
  href: https://artifacts.apis.io/pumpdata-fun/security/pumpdata-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pumpdata-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pumpdata.fun/
- group: docs
  title: ''
  type: APIReference
  url: https://pumpdata.fun/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://pumpdata.fun/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pumpdata.fun/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pumpdata.fun/privacy
created: '2026-11-22'
description: pumpdata.fun provides a comprehensive, publicly sourced dataset of every pump.fun trade since its inception on the Solana blockchain. It offers free and key‑authenticated endpoints for querying coin histories, deployer activity, wallet balances, and aggregate statistics, supporting developers building trading agents and analytics tools.
image: https://pumpdata.fun/logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at pumpdata.fun.
  name: pumpdata.fun MCP Server
  slug: pumpdata-fun-mcp-yml
modified: '2026-11-22'
name: pumpdata.fun
nav: Providers
network: true
overview: 'pumpdata.fun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Data, Analytics, and Trading.


  pumpdata.fun''s developer surface includes API reference, pricing, and 13 more developer resources.'
plans:
- name: pumpdata.fun Plans Pricing
  plan_count: 3
  slug: pumpdata-fun-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: pumpdata.fun Domain Security
  slug: pumpdata-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pumpdata-fun
tags:
- Blockchain
- Data
- Analytics
- Trading
website: https://pumpdata.fun/
---
