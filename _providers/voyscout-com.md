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
    consent_identity: signal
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/voyscout-com/llms/voyscout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyscout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/voyscout-com/mcp/voyscout-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voyscout-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/voyscout-com/hosts/voyscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voyscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voyscout-com/vendors/voyscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voyscout-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voyscout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyscout.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://voyscout.com/blog
- group: auth
  href: https://artifacts.apis.io/voyscout-com/security/voyscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voyscout.com/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on discovered hosts.
  evidence:
  - status: dns_error
    url: https://api.voyscout.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Voyscout provides a price‑watching service for airline tickets and travel packages. It tracks historical price data and offers users alerts on the best time to buy, with free accounts and optional paid features. The platform also integrates a ChatGPT plugin for price queries and presents open data on travel costs.
image: https://voyscout.com/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at voyscout.com.
  name: Voyscout MCP Server
  slug: voyscout-com-mcp-yml
modified: '2026-11-28'
name: Voyscout
nav: Providers
network: true
overview: 'Voyscout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Price‑watching, Airline Tickets, Chat Gpt Plugin, and Open Data.


  Voyscout''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voyscout Domain Security
  slug: voyscout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: voyscout-com
tags:
- Travel
- Price‑watching
- Airline Tickets
- Chat Gpt Plugin
- Open Data
website: https://voyscout.com/
---
