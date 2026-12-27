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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Alpha Sim Lab Agentic Access
  operation_count: 2
  slug: measmony-me-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Real-time quantitative risk gating, macro regime classification, and trap shield execution telemetry for autonomous agents.
  name: Sim Lab Alpha Intelligence API
  slug: sim-lab-alpha-intelligence-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/measmony-me/agentic-access/measmony-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/measmony-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/measmony-me/rules/measmony-me-rules.yml
  title: ''
  type: Spectral
  url: rules/measmony-me-rules.yml
- group: design
  href: https://artifacts.apis.io/measmony-me/errors/measmony-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/measmony-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/measmony-me/conformance/measmony-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/measmony-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/measmony-me/llms/measmony-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measmony-me-llms.txt
- group: other
  href: https://artifacts.apis.io/measmony-me/a2a/measmony-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/measmony-me-a2a.yml
- group: agent
  href: https://artifacts.apis.io/measmony-me/mcp/measmony-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/measmony-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/measmony-me/well-known/measmony-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/measmony-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/measmony-me/hosts/measmony-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measmony-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/measmony-me/vendors/measmony-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/measmony-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/measmony-me/security/measmony-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measmony-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alpha.measmony.me
- group: docs
  title: ''
  type: Documentation
  url: https://alpha.measmony.me/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://alpha.measmony.me/openapi.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://alpha.measmony.me/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://measmony.me/.well-known/agent-skills/index.json
created: '2026-12-04'
description: Alpha Sim Lab provides Sim Lab, a zero‑hallucination pre‑trade risk firewall for AI trading agents. It offers quantitative intelligence layers that evaluate trade ideas, enforce safety limits, and supply market regime insights. The service is accessed via JSON‑RPC over HTTP or Server‑Sent Events, with optional x402 payment extensions. Documentation, API reference, and llms.txt are hosted on the alpha.measmony.me domain. The platform emphasizes transparent pricing, idempotent calls, and real‑time on‑chain telemetry to protect principals.
image: https://alpha.measmony.me/fav.png
layout: provider
mcp_servers:
- description: Remote MCP server at simlab.measmony.me.
  name: Alpha Sim Lab MCP Server
  slug: measmony-me-mcp-yml
modified: '2026-12-04'
name: Alpha Sim Lab
nav: Providers
network: true
overview: 'Alpha Sim Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trading, Risk Management, and Fintech.


  The Alpha Sim Lab catalog on APIs.io includes 1 Spectral governance ruleset.


  Alpha Sim Lab''s developer surface includes documentation, API reference, and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Alpha Sim Lab API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: measmony-me-rules
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 20.6
      score: 11.0
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 91.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/measmony-me/measmony-me-2026-12-08T230525.png
security:
- kind: domain-security
  name: Alpha Sim Lab Domain Security
  slug: measmony-me-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: measmony-me
tags:
- Company
- Artificial Intelligence
- Trading
- Risk Management
- Fintech
- Pre-Trade
website: https://alpha.measmony.me
---
