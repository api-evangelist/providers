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
api_count: 1
apis:
- description: XportL provides a public MCP server for GPU cluster fabric performance tools and calculators.
  name: XportL API
  slug: xportl-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/xportl-io/llms/xportl-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xportl-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/xportl-io/mcp/xportl-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xportl-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/xportl-io/hosts/xportl-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xportl-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/xportl-io/vendors/xportl-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xportl-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xportl-io/security/xportl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xportl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xportl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://xportl.io/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://xportl.io/calculator/
- group: operate
  title: ''
  type: Contact
  url: https://xportl.io/contact/
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://xportl.io/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: XportL builds reliability and performance software for GPU training clusters. It provides tools to detect slow GPUs, automatically fix issues, and protect against silent data corruption, power control failures, and crashes. The platform integrates with NVIDIA H100 GPUs and offers benchmarks, compatibility guides, and cost calculators to help enterprises optimize training workloads. XportL is a portfolio company of StoanHedge Fund and a member of the NVIDIA Inception Program, aiming to improve AI training efficiency and reliability.
image: https://xportl.io/brand/og-image.jpg?v=mvtqgtc2
layout: provider
mcp_servers:
- description: Remote MCP server at xportl.io.
  name: XportL MCP Server
  slug: xportl-io-mcp-yml
modified: '2026-11-28'
name: XportL
nav: Providers
network: true
overview: 'XportL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, GPU, Performance, and Reliability.


  XportL''s developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XportL Domain Security
  slug: xportl-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xportl-io
tags:
- Company
- Artificial Intelligence
- GPU
- Performance
- Reliability
website: https://xportl.io/
---
