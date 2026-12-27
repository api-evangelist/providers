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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Routescore DeFi route checking platform
  name: Routescore API
  slug: routescore-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/routescore-io/plans/routescore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/routescore-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/routescore-io/llms/routescore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routescore-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/routescore-io/mcp/routescore-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/routescore-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/routescore-io/well-known/routescore-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/routescore-io-security.txt
- group: auth
  href: https://artifacts.apis.io/routescore-io/well-known/routescore-io-routescore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/routescore-io-routescore-security.txt
- group: agent
  href: https://artifacts.apis.io/routescore-io/well-known/routescore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routescore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/routescore-io/hosts/routescore-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/routescore-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/routescore-io/vendors/routescore-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routescore-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.routescore.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.routescore.io/status
- group: auth
  title: ''
  type: Security
  url: https://www.routescore.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.routescore.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.routescore.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.routescore.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.routescore.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.routescore.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.routescore.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.routescore.io/developers
- group: auth
  href: https://artifacts.apis.io/routescore-io/security/routescore-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/routescore-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/routescore-io/security/routescore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routescore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routescore.io/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.routescore.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Routescore provides a DeFi route checking platform that evaluates transaction routes for MEV exposure, slippage, and wallet risk. Users can run free checks, view detailed reports, and access API and MCP tools for automated pre‑sign validation. The service offers tiered plans, including a free tier with 100 daily API checks, and premium options for higher limits. It is operated by Empyrean Labs FZE LLC, based in the UAE, and emphasizes non‑custodial, transparent risk analysis for decentralized finance activities.
image: https://www.routescore.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.routescore.io.
  name: Routescore MCP Server
  slug: routescore-io-mcp-yml
modified: '2026-11-23'
name: Routescore
nav: Providers
network: true
overview: 'Routescore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Finance, Risk Analysis, and Non-custodial.


  Routescore''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
plans:
- name: Routescore Plans Pricing
  plan_count: 3
  slug: routescore-io-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 28.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 29.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Routescore Domain Security
  slug: routescore-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Routescore Vulnerability Disclosure
  slug: routescore-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: routescore-io
tags:
- DeFi
- Finance
- Risk Analysis
- Non-custodial
website: https://routescore.io/
---
