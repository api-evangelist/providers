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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tape Agentic Access
  operation_count: 20
  slug: tapeperp-com-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://tapeperp.com
  baseurl_source: declared
  description: No x402 payment. Anonymous GET is enough unless a deployment note says an API key is required.
  name: Tape Free API
  slug: tapeperp-com-free-api
- baseURL: https://tapeperp.com
  baseurl_source: declared
  description: x402 USDC on Base. A call without payment returns HTTP 402 with the price and how to pay.
  name: Tape Paid API
  slug: tapeperp-com-paid-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/tapeperp-com/capabilities/tapeperp-com-capability-edges.yml
  title: Tape Business Capability Map
  type: CapabilityMap
  url: capabilities/tapeperp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tapeperp-com/agentic-access/tapeperp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tapeperp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tapeperp-com/plans/tapeperp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tapeperp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tapeperp-com/rules/tapeperp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tapeperp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tapeperp-com/vocabulary/tapeperp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tapeperp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tapeperp-com/errors/tapeperp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tapeperp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tapeperp-com/conformance/tapeperp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tapeperp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tapeperp-com/llms/tapeperp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapeperp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tapeperp-com/a2a/tapeperp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tapeperp-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/tapeperp-com/mcp/tapeperp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tapeperp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tapeperp-com/mcp/tapeperp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tapeperp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tapeperp-com/well-known/tapeperp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tapeperp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tapeperp-com/well-known/tapeperp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tapeperp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tapeperp-com/hosts/tapeperp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapeperp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapeperp-com/vendors/tapeperp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapeperp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tapeperp-com/authentication/tapeperp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tapeperp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tapeperp-com/security/tapeperp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tapeperp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tapeperp-com/security/tapeperp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapeperp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapeperp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tapeperp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tapeperp.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tapeperp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tapeperp.com/terms
- group: auth
  title: ''
  type: Security
  url: https://tapeperp.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://tapeperp.com/status
created: '2026-11-26'
description: Tape provides analytics and data visualizations for the Hyperliquid cryptocurrency market, offering real‑time funding rates, liquidations, whale activity, and treasury curve insights. The platform delivers a free read‑only terminal and a paid Pro tier with API access, AI‑enhanced wallet reads, and private alert feeds. Tape emphasizes independence, non‑custodial operation, and does not facilitate trades, focusing solely on market data for traders and researchers.
image: https://tapeperp.com/og.png?v=361
layout: provider
mcp_servers:
- description: Remote MCP server at tapeperp.com.
  name: Tape MCP Server
  slug: tapeperp-com-mcp-yml
modified: '2026-11-26'
name: Tape
nav: Providers
network: true
overview: 'Tape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Free API and Paid API. Tagged areas include Analytics, Cryptocurrency, Market Data, Real-Time, and Finance.


  The Tape catalog on APIs.io includes 1 Spectral governance ruleset.


  Tape''s developer surface includes authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: Tape Plans Pricing
  plan_count: 4
  slug: tapeperp-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Tape API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: tapeperp-com-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 20.6
      score: 37.7
      weight: 0.15
    base: 41.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 52.3
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 23.8
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tape Authentication
  slug: tapeperp-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tape Domain Security
  slug: tapeperp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tape Vulnerability Disclosure
  slug: tapeperp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tapeperp-com
tags:
- Analytics
- Cryptocurrency
- Market Data
- Real-Time
- Finance
website: https://tapeperp.com/
---
