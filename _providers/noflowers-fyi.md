---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: No Flowers Agentic Access
  operation_count: 15
  slug: noflowers-fyi-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the scoreboard and each paid game evaluator as an MCP tool.
  name: No Flowers MCP Server
  slug: noflowers-mcp-server
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Carry.json API from No Flowers, for carry.json.
  name: No Flowers Carry.json API
  slug: noflowers-fyi-carry-json-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Funnel API from No Flowers, for funnel.
  name: No Flowers Funnel API
  slug: noflowers-fyi-funnel-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Health API from No Flowers, for health.
  name: No Flowers Health API
  slug: noflowers-fyi-health-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Holosol.json API from No Flowers, for holosol.json.
  name: No Flowers Holosol.json API
  slug: noflowers-fyi-holosol-json-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Live.json API from No Flowers, for live.json.
  name: No Flowers Live.json API
  slug: noflowers-fyi-live-json-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Mcp API from No Flowers, for mcp.
  name: No Flowers MCP API
  slug: noflowers-fyi-mcp-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The Myield.json API from No Flowers, for myield.json.
  name: No Flowers Myield.json API
  slug: noflowers-fyi-myield-json-api
- baseURL: https://noflowers.fyi
  baseurl_source: declared
  description: The X402 API from No Flowers, for x402.
  name: No Flowers X402 API
  slug: noflowers-fyi-x402-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/noflowers-fyi/integrations/noflowers-fyi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noflowers-fyi-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/noflowers-fyi/agentic-access/noflowers-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noflowers-fyi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/noflowers-fyi/rate-limits/noflowers-fyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noflowers-fyi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noflowers-fyi/plans/noflowers-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noflowers-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noflowers-fyi/rules/noflowers-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/noflowers-fyi-rules.yml
- group: agent
  href: https://artifacts.apis.io/noflowers-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/noflowers-fyi/conventions/noflowers-fyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noflowers-fyi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noflowers-fyi/authentication/noflowers-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noflowers-fyi-authentication.yml
- group: design
  href: https://artifacts.apis.io/noflowers-fyi/lifecycle/noflowers-fyi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noflowers-fyi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noflowers-fyi/errors/noflowers-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noflowers-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noflowers-fyi/conformance/noflowers-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noflowers-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noflowers-fyi/llms/noflowers-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noflowers-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/noflowers-fyi/a2a/noflowers-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/noflowers-fyi-a2a.yml
- group: build
  href: https://artifacts.apis.io/noflowers-fyi/mcp/noflowers-fyi-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/noflowers-fyi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/noflowers-fyi/well-known/noflowers-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noflowers-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/noflowers-fyi/hosts/noflowers-fyi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noflowers-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/noflowers-fyi/vendors/noflowers-fyi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noflowers-fyi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/staccDOTsol
- group: auth
  href: https://artifacts.apis.io/noflowers-fyi/security/noflowers-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noflowers-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noflowers.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://noflowers.fyi/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noflowers.fyi/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/staccDOTsol/qwencoin
- group: commercial
  title: ''
  type: Pricing
  url: https://noflowers.fyi/llms.txt
created: '2026-12-23'
description: No Flowers (noflowers.fyi, NOFLOWERS) runs verifiable on-chain capital-allocation "games" on the Elysium 99901 chain, backed by Elysium RPC, Montra Markets and Hyperliquid perps data. A free scoreboard API returns live expected-value, Kelly sizing and max-loss math for each game, while paid game endpoints, priced per call over the x402 v2 payment protocol in USDC, return evaluations and strictly unsigned EVM calldata. The same surface is exposed as a remote Streamable HTTP MCP server and an A2A agent card. It is operated alongside the Holosol (holosol.xyz) and aichat.fyi properties.
image: https://noflowers.fyi/og.svg
layout: provider
mcp_servers:
- description: Remote MCP server at noflowers.fyi over streamable HTTP; 7 tools listed.
  name: No Flowers MCP server
  slug: no-flowers-mcp-server
modified: '2026-12-23'
name: No Flowers
nav: Providers
network: true
overview: 'No Flowers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carry.json API, Funnel API, Health API, and 6 more. Tagged areas include Company, Cryptocurrency, DeFi, x402, and MCP.


  The No Flowers catalog on APIs.io includes 1 Spectral governance ruleset.


  No Flowers'' developer surface includes authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: No Flowers Plans Pricing
  plan_count: 7
  slug: noflowers-fyi-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: No Flowers Rate Limits
  slug: noflowers-fyi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: No Flowers API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: noflowers-fyi-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 19.5
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.5
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: No Flowers Authentication
  slug: noflowers-fyi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: No Flowers Domain Security
  slug: noflowers-fyi-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: kelly-allocate
  slug: noflowers-fyi-kelly-allocate
  url: https://artifacts.apis.io/noflowers-fyi/skills/noflowers-fyi-kelly-allocate.md
- name: read-games-scoreboard
  slug: noflowers-fyi-read-games-scoreboard
  url: https://artifacts.apis.io/noflowers-fyi/skills/noflowers-fyi-read-games-scoreboard.md
slug: noflowers-fyi
tags:
- Company
- Cryptocurrency
- DeFi
- x402
- MCP
- Payments
- Blockchain
- AI Agents
website: https://noflowers.fyi/
---
