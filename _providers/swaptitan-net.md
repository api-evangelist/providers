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
    agent_card: flavored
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SwapTitan provides a non-custodial cryptocurrency swap aggregator API with REST endpoints for prices, swaps, AI agent, and MCP server.
  name: SwapTitan API
  slug: swaptitan-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://terafabpay.de/security
- group: auth
  href: https://artifacts.apis.io/swaptitan-net/well-known/swaptitan-net-terafabpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swaptitan-net-terafabpay-security.txt
- group: commercial
  href: https://artifacts.apis.io/swaptitan-net/plans/swaptitan-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swaptitan-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swaptitan-net/conformance/swaptitan-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swaptitan-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swaptitan-net/llms/swaptitan-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swaptitan-net-llms.txt
- group: other
  href: https://artifacts.apis.io/swaptitan-net/a2a/swaptitan-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swaptitan-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/swaptitan-net/mcp/swaptitan-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swaptitan-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/swaptitan-net/well-known/swaptitan-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swaptitan-net-security.txt
- group: auth
  href: https://artifacts.apis.io/swaptitan-net/well-known/swaptitan-net-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swaptitan-net-api-security.txt
- group: agent
  href: https://artifacts.apis.io/swaptitan-net/well-known/swaptitan-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swaptitan-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/swaptitan-net/hosts/swaptitan-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swaptitan-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/swaptitan-net/vendors/swaptitan-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swaptitan-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/swaptitan-net/security/swaptitan-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swaptitan-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swaptitan-net/security/swaptitan-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swaptitan-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swaptitan.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://swaptitan.net/developers
- group: docs
  title: ''
  type: Documentation
  url: https://swaptitan.net/v1/riftbeam/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://swaptitan.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://swaptitan.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swaptitan.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swaptitan.net/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polsolbridge/solana-swap-api
created: '2026-11-25'
description: SwapTitan is a non-custodial cryptocurrency swap aggregator that enables users to exchange assets without creating an account or undergoing KYC. The service operates the swaptitan.net domain and provides a public API for swapping tokens, pricing information, and transaction status. It emphasizes privacy, security, and does not store user funds, while offering support via its website.
image: https://swaptitan.net/libs/og-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at swaptitan.net.
  name: SwapTitan MCP Server
  slug: swaptitan-net-mcp-yml
modified: '2026-11-25'
name: SwapTitan
nav: Providers
network: true
overview: 'SwapTitan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Swap, Non-custodial, and Finance.


  SwapTitan''s developer surface includes documentation, pricing, support, and 19 more developer resources.'
plans:
- name: SwapTitan Plans Pricing
  plan_count: 6
  slug: swaptitan-net-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 25.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwapTitan Domain Security
  slug: swaptitan-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SwapTitan Vulnerability Disclosure
  slug: swaptitan-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swaptitan-net
tags:
- Cryptocurrency
- Swap
- Non-custodial
- Finance
website: https://swaptitan.net/
---
