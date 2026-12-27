---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RiskReward Pro Agentic Access
  operation_count: 3
  slug: riskreward-pro-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://riskreward.pro
  baseurl_source: declared
  description: The Performance API from RiskReward Pro — 1 operation(s) for performance.
  name: RiskReward Pro Performance API
  slug: riskreward-pro-performance-api
- baseURL: https://riskreward.pro
  baseurl_source: declared
  description: The Position Size API from RiskReward Pro — 1 operation(s) for position size.
  name: RiskReward Pro Position Size API
  slug: riskreward-pro-position-size-api
- baseURL: https://riskreward.pro
  baseurl_source: declared
  description: The Risk Reward API from RiskReward Pro — 1 operation(s) for risk reward.
  name: RiskReward Pro Risk Reward API
  slug: riskreward-pro-risk-reward-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/riskreward-pro/capabilities/riskreward-pro-capability-edges.yml
  title: RiskReward Pro Business Capability Map
  type: CapabilityMap
  url: capabilities/riskreward-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/riskreward-pro/agentic-access/riskreward-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riskreward-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/riskreward-pro/plans/riskreward-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riskreward-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riskreward-pro/rules/riskreward-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/riskreward-pro-rules.yml
- group: agent
  href: https://artifacts.apis.io/riskreward-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riskreward-pro/errors/riskreward-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riskreward-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riskreward-pro/conformance/riskreward-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riskreward-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riskreward-pro/llms/riskreward-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskreward-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/riskreward-pro/mcp/riskreward-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/riskreward-pro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/riskreward-pro/well-known/riskreward-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskreward-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskreward-pro/hosts/riskreward-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskreward-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/riskreward-pro/vendors/riskreward-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskreward-pro-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://riskreward.pro/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskreward.pro/terms
- group: operate
  title: ''
  type: Support
  url: https://riskreward.pro/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskreward.pro/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://riskreward.pro/developers/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://riskreward.pro/developers
- group: auth
  href: https://artifacts.apis.io/riskreward-pro/security/riskreward-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskreward-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskreward.pro/
- group: commercial
  title: ''
  type: Pricing
  url: https://riskreward.pro/pricing
- group: company
  title: ''
  type: Blog
  url: https://riskreward.pro/blog
- group: docs
  title: ''
  type: Documentation
  url: https://riskreward.pro/openapi.json
created: '2026-11-23'
description: RiskReward Pro provides a free crypto futures trading journal that helps traders plan fee‑aware position sizes, journal trades, and review net R. It offers risk‑first position sizing, AI‑powered analysis, and tools for disciplined futures trading without any subscription required.
image: https://riskreward.pro/og-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at riskreward.pro.
  name: RiskReward Pro MCP Server
  slug: riskreward-pro-mcp-yml
modified: '2026-11-23'
name: RiskReward Pro
nav: Providers
network: true
overview: 'RiskReward Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Performance API, Position Size API, and Risk Reward API. Tagged areas include Finance, Cryptocurrency, Trading, Risk Management, and Journals.


  The RiskReward Pro catalog on APIs.io includes 1 Spectral governance ruleset.


  RiskReward Pro''s developer surface includes support, getting-started guide, API reference, pricing, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: RiskReward Pro Plans Pricing
  plan_count: 1
  slug: riskreward-pro-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: RiskReward Pro API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: riskreward-pro-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.6
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 41.2
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RiskReward Pro Domain Security
  slug: riskreward-pro-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: getting-started
  slug: riskreward-pro-getting-started
  url: https://artifacts.apis.io/riskreward-pro/skills/riskreward-pro-getting-started.md
slug: riskreward-pro
tags:
- Finance
- Cryptocurrency
- Trading
- Risk Management
- Journals
website: https://riskreward.pro/
---
