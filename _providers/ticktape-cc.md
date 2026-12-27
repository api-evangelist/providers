---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TickTape Agentic Access
  operation_count: 8
  slug: ticktape-cc-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ticktape.cc
  baseurl_source: declared
  description: Credits and the x402 fast lane
  name: TickTape Payment API
  slug: ticktape-cc-payment-api
- baseURL: https://ticktape.cc
  baseurl_source: declared
  description: Pre-flight verdicts on live Polymarket orders
  name: TickTape Preflight API
  slug: ticktape-cc-preflight-api
- baseURL: https://ticktape.cc
  baseurl_source: declared
  description: Copy-trading wallet ratings (leaderboard and red list)
  name: TickTape Wallets API
  slug: ticktape-cc-wallets-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/ticktape-cc/capabilities/ticktape-cc-capability-edges.yml
  title: TickTape Business Capability Map
  type: CapabilityMap
  url: capabilities/ticktape-cc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ticktape-cc/agentic-access/ticktape-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ticktape-cc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ticktape-cc/plans/ticktape-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ticktape-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ticktape-cc/rules/ticktape-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/ticktape-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/ticktape-cc/json-ld/ticktape-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ticktape-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/ticktape-cc/vocabulary/ticktape-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ticktape-cc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ticktape-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ticktape-cc/data-model/ticktape-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ticktape-cc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ticktape-cc/authentication/ticktape-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ticktape-cc-authentication.yml
- group: design
  href: https://artifacts.apis.io/ticktape-cc/errors/ticktape-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ticktape-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ticktape-cc/conformance/ticktape-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ticktape-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ticktape-cc/llms/ticktape-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticktape-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/ticktape-cc/mcp/ticktape-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ticktape-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ticktape-cc/well-known/ticktape-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ticktape-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/ticktape-cc/hosts/ticktape-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticktape-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/ticktape-cc/vendors/ticktape-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ticktape-cc-vendors.yml
- group: build
  href: https://artifacts.apis.io/ticktape-cc/packages/ticktape-cc-packages.yml
  title: ''
  type: SDKs
  url: packages/ticktape-cc-packages.yml
- group: build
  href: https://artifacts.apis.io/ticktape-cc/packages/ticktape-cc-packages.yml
  title: ''
  type: Packages
  url: packages/ticktape-cc-packages.yml
- group: auth
  href: https://artifacts.apis.io/ticktape-cc/security/ticktape-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticktape-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticktape.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://ticktape.cc/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ticktape.cc/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ticktape.cc/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://ticktape.cc/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ticktape.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ticktape.cc/privacy
created: '2026-11-26'
description: TickTape provides an independent preflight safety layer for Polymarket trading agents and humans. It offers paid HTTP API tools that check proposed trades against live liquidity, fees, and historical wallet copyability, returning OK, CAUTION, or VETO verdicts. The service is billed per call in USDC, with optional credit packages, and requires no user accounts.
image: https://ticktape.cc/og-veto.png
json_schemas:
- name: CreditsPurchaseResponse
  property_count: 8
  slug: ticktape-cc-credits-purchase-response
- name: LeaderboardResponse
  property_count: 8
  slug: ticktape-cc-leaderboard-response
- name: PreflightCopyResponse
  property_count: 24
  slug: ticktape-cc-preflight-copy-response
- name: PreflightTradeRequest
  property_count: 8
  slug: ticktape-cc-preflight-trade-request
- name: RedListResponse
  property_count: 8
  slug: ticktape-cc-red-list-response
- name: RedeemResponse
  property_count: 7
  slug: ticktape-cc-redeem-response
jsonld:
- class_count: 13
  name: Ticktape Cc Context
  property_count: 60
  slug: ticktape-cc-context
layout: provider
mcp_servers:
- description: Remote MCP server at ticktape.cc.
  name: TickTape MCP Server
  slug: ticktape-cc-mcp-yml
modified: '2026-11-26'
name: TickTape
nav: Providers
network: true
overview: 'TickTape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Payment API, Preflight API, and Wallets API. Tagged areas include Preflight, Agents, Polymarket, USDC, and trading safety.


  The TickTape catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TickTape''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: TickTape Plans Pricing
  plan_count: 6
  slug: ticktape-cc-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: TickTape API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: ticktape-cc-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 77.5
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TickTape Authentication
  slug: ticktape-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TickTape Domain Security
  slug: ticktape-cc-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: preflight
  slug: ticktape-cc-preflight
  url: https://artifacts.apis.io/ticktape-cc/skills/ticktape-cc-preflight.md
slug: ticktape-cc
tags:
- Preflight
- Agents
- Polymarket
- USDC
- trading safety
- Cryptocurrency
website: https://ticktape.cc/
---
