---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SafeSwap Global Agentic Access
  operation_count: 1
  slug: safeswapglobal-online-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Real-time non-custodial cryptocurrency swap rates and routing parameters.
  name: Quote API
  slug: quote-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/safeswapglobal-online/agentic-access/safeswapglobal-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safeswapglobal-online-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/safeswapglobal-online/rules/safeswapglobal-online-rules.yml
  title: ''
  type: Spectral
  url: rules/safeswapglobal-online-rules.yml
- group: agent
  href: https://artifacts.apis.io/safeswapglobal-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://safeswapglobal.online/terms.html
- group: design
  href: https://artifacts.apis.io/safeswapglobal-online/conformance/safeswapglobal-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safeswapglobal-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safeswapglobal-online/llms/safeswapglobal-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safeswapglobal-online-llms.txt
- group: build
  href: https://artifacts.apis.io/safeswapglobal-online/mcp/safeswapglobal-online-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/safeswapglobal-online-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/safeswapglobal-online/mcp/safeswapglobal-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/safeswapglobal-online-mcp.yml
- group: auth
  href: https://artifacts.apis.io/safeswapglobal-online/well-known/safeswapglobal-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safeswapglobal-online-security.txt
- group: auth
  href: https://artifacts.apis.io/safeswapglobal-online/well-known/safeswapglobal-online-rates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safeswapglobal-online-rates-security.txt
- group: agent
  href: https://artifacts.apis.io/safeswapglobal-online/well-known/safeswapglobal-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safeswapglobal-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/safeswapglobal-online/hosts/safeswapglobal-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safeswapglobal-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/safeswapglobal-online/vendors/safeswapglobal-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safeswapglobal-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/safeswapglobal-online/security/safeswapglobal-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safeswapglobal-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/safeswapglobal-online/security/safeswapglobal-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safeswapglobal-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safeswapglobal.online/
- group: docs
  title: ''
  type: Documentation
  url: https://safeswapglobal.online/guides
- group: company
  title: ''
  type: About
  url: https://safeswapglobal.online/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safeswapglobal.online/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safeswapglobal.online/terms
created: '2026-11-23'
description: SafeSwap Global is a non-custodial cryptocurrency exchange and routing terminal that enables direct wallet‑to‑wallet swaps across hundreds of blockchain assets without registration or KYC. It aggregates liquidity from multiple providers, offering real‑time rates and routing across over 400 regions, supporting assets such as Bitcoin, Monero, USDT, TON and many others. The platform emphasizes privacy, security, and open‑source verification, providing users with a decentralized swap experience without holding custodial balances.
image: https://safeswapglobal.online/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at rates.safeswapglobal.online.
  name: SafeSwap Global MCP Server
  slug: safeswapglobal-online-mcp-yml
modified: '2026-11-23'
name: SafeSwap Global
nav: Providers
network: true
overview: 'SafeSwap Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Exchange, Non-custodial, DeFi, and Global.


  The SafeSwap Global catalog on APIs.io includes 1 Spectral governance ruleset.


  SafeSwap Global''s developer surface includes documentation and 19 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: SafeSwap Global API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: safeswapglobal-online-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SafeSwap Global Domain Security
  slug: safeswapglobal-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SafeSwap Global Vulnerability Disclosure
  slug: safeswapglobal-online-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: safeswapglobal-online
tags:
- Cryptocurrency
- Exchange
- Non-custodial
- DeFi
- Global
website: https://safeswapglobal.online/
---
