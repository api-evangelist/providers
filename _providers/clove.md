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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/clove/llms/clove-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clove-llms.txt
- group: agent
  href: https://artifacts.apis.io/clove/mcp/clove-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clove-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clove/well-known/clove-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clove-app-security.txt
- group: agent
  href: https://artifacts.apis.io/clove/well-known/clove-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clove-well-known.yml
- group: other
  href: https://artifacts.apis.io/clove/hosts/clove-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clove-hosts.yml
- group: other
  href: https://artifacts.apis.io/clove/vendors/clove-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clove-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clove.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.clove.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clove.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.clove.com/blog
- group: auth
  href: https://artifacts.apis.io/clove/security/clove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clove.com/
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine-readable contract was found for Clove.
  evidence:
  - status: 404
    url: https://api.clove.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Clove is a financial technology company building a modern financial institution that simplifies money management for individuals and businesses. It aims to make money make sense by offering integrated banking, payments, and financial services tailored to contemporary living and work. The platform emphasizes transparency, user-friendly design, and innovative solutions to everyday financial challenges.
image: https://www.clove.com/api/og/?title=Make%20money%20make%20sense.
layout: provider
mcp_servers:
- description: Remote MCP server at api.clove.com.
  name: Clove MCP Server
  slug: clove-mcp-yml
modified: '2026-12-14'
name: Clove
nav: Providers
network: true
overview: 'Clove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking, Payments, and Money Management.


  Clove''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 20.4
      score: 18.4
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 10.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clove Domain Security
  slug: clove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clove
tags:
- Fintech
- Banking
- Payments
- Money Management
website: https://www.clove.com/
---
