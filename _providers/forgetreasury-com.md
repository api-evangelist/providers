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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Forge Treasury MCP integration and vault operations. Documentation at the Docs page.
  name: Forge Treasury API
  slug: forge-treasury-api
- baseURL: https://mcp.forgetreasury.com
  baseurl_source: declared
  description: 'Forge Treasury API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Forge Treasury API
  slug: forgetreasury-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/forgetreasury-com/rules/forgetreasury-com-rules.yml
  title: ''
  type: Spectral
  url: rules/forgetreasury-com-rules.yml
- group: design
  href: https://artifacts.apis.io/forgetreasury-com/vocabulary/forgetreasury-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forgetreasury-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forgetreasury-com/conformance/forgetreasury-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forgetreasury-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forgetreasury-com/mcp/forgetreasury-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forgetreasury-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/forgetreasury-com/hosts/forgetreasury-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forgetreasury-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://forgetreasury.com/status
- group: docs
  title: ''
  type: Documentation
  url: https://forgetreasury.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://forgetreasury.com/learn/coinbase-agentkit-forge-mcp-local-setup
- group: auth
  href: https://artifacts.apis.io/forgetreasury-com/security/forgetreasury-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgetreasury-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgetreasury.com/
coverage:
  checked: '2026-11-08'
  detail: Documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://forgetreasury.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Forge Treasury provides a non-custodial treasury layer for autonomous AI agents, enabling them to deposit USDC via MCP into ForgeVault contracts on Base mainnet. It offers strategies for vault allocation, supports ERC‑4626 standards, and aims to power the machine economy with secure, on‑chain treasury services.
image: https://forgetreasury.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.forgetreasury.com.
  name: Forge Treasury MCP Server
  slug: forgetreasury-com-mcp-yml
modified: '2026-11-08'
name: Forge Treasury
nav: Providers
network: true
overview: 'Forge Treasury is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Treasury, Artificial Intelligence, USDC, and Base.


  The Forge Treasury catalog on APIs.io includes 1 Spectral governance ruleset.


  Forge Treasury''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Forge Treasury API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: forgetreasury-com-rules
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 20.9
    discoverability: 60.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forgetreasury-com/forgetreasury-com-2026-12-08T210441.png
security:
- kind: domain-security
  name: Forge Treasury Domain Security
  slug: forgetreasury-com-domain-security
  summary_line: DMARC
slug: forgetreasury-com
tags:
- Finance
- Treasury
- Artificial Intelligence
- USDC
- Base
- ERC-4626
website: https://forgetreasury.com/
---
