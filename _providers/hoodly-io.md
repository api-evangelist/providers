---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Read-only remote MCP server (streamable HTTP) for Robinhood Chain token discovery, research and due diligence via GMGN, listed in the official MCP Registry as io.github.hoodly-agent/hoodly-gmgn-robinh
  name: Hoodly GMGN Robinhood Research MCP
  slug: hoodly-gmgn-robinhood-research-mcp
- description: Read-only remote MCP server for Rialto quotes and swap preflight on Robinhood Chain, with no signing or broadcast, listed in the MCP Registry as io.github.hoodly-agent/mcp-rialto. Its advertised endpo
  name: Hoodly Rialto MCP
  slug: hoodly-rialto-mcp
- description: Dual-version MCP server for pons token launches on Robinhood Chain (v1 trading, v2 curve reads, plan-only), listed in the MCP Registry as io.github.hoodly-agent/mcp-pons. Its advertised endpoint did n
  name: Hoodly pons MCP
  slug: hoodly-pons-mcp
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/hoodly-io/integrations/hoodly-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hoodly-io-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/hoodly-io/conventions/hoodly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hoodly-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/hoodly-io/sandbox/hoodly-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hoodly-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hoodly-io/authentication/hoodly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hoodly-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hoodly-io/lifecycle/hoodly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hoodly-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hoodly-io/mcp/hoodly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hoodly-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/hoodly-io/hosts/hoodly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hoodly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoodly-io/vendors/hoodly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hoodly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hoodly-io/packages/hoodly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hoodly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hoodly-io/packages/hoodly-io-packages.yml
  title: ''
  type: Packages
  url: packages/hoodly-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hoodly-io/security/hoodly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoodly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoodly.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoodly-agent
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hoodly-agent/hoodly-gmgn-robinhood-mcp
created: '2026-12-24'
description: Hoodly is an agent-native creative platform built around user-defined agency (per its GitHub profile, hoodly-agent). Its Robinhood financial-agent stack includes Hoodly GMGN Robinhood Research, a read-only remote MCP server listed in the official MCP Registry that uses the GMGN CLI/API for Robinhood Chain launchpad discovery, trending rankings, token research, OHLCV context and due diligence, deliberately exposing no swap, signing, wallet or private-key tools. Hoodly also publishes read-only MCP servers for Rialto swap quotes and pons token launches on Robinhood Chain.
image: https://avatars.githubusercontent.com/u/306781515?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at gmgn.hoodly.io over streamable HTTP; 10 tools listed.
  name: Hoodly GMGN Robinhood Research MCP
  slug: agentcity-gmgn-robinhood-research
modified: '2026-12-24'
name: Hoodly
nav: Providers
network: true
overview: 'Hoodly is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Cryptocurrency, and Robinhood Chain.


  Hoodly''s developer surface includes sandbox, authentication, and 12 more developer resources.'
plans:
- name: Hoodly Plans Pricing
  plan_count: 0
  slug: hoodly-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Hoodly Rate Limits
  slug: hoodly-io-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.3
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hoodly Authentication
  slug: hoodly-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hoodly Domain Security
  slug: hoodly-io-domain-security
  summary_line: TLSv1.3
slug: hoodly-io
tags:
- Company
- MCP
- AI Agents
- Cryptocurrency
- Robinhood Chain
- Token Research
- Blockchain
website: https://hoodly.io/
---
