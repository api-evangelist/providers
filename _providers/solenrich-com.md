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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: SolEnrich Agentic Access
  operation_count: 53
  slug: solenrich-com-agentic-access
  summary_line: 53 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.solenrich.com
  baseurl_source: declared
  description: The Entry Points API from SolEnrich — 53 operation(s) for entry points.
  name: SolEnrich Entry Points API
  slug: solenrich-com-entry-points-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/solenrich-com/capabilities/solenrich-com-capability-edges.yml
  title: SolEnrich Business Capability Map
  type: CapabilityMap
  url: capabilities/solenrich-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/solenrich-com/agentic-access/solenrich-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solenrich-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/solenrich-com/rules/solenrich-com-rules.yml
  title: ''
  type: Spectral
  url: rules/solenrich-com-rules.yml
- group: design
  href: https://artifacts.apis.io/solenrich-com/errors/solenrich-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solenrich-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solenrich-com/conformance/solenrich-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solenrich-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solenrich-com/llms/solenrich-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solenrich-com-llms.txt
- group: other
  href: https://artifacts.apis.io/solenrich-com/a2a/solenrich-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solenrich-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/solenrich-com/mcp/solenrich-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solenrich-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/solenrich-com/hosts/solenrich-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solenrich-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/solenrich-com/vendors/solenrich-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/solenrich-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solenrich-com/security/solenrich-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solenrich-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solenrich.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.solenrich.com/docs
created: '2026-11-24'
description: SolEnrich provides on‑chain intelligence APIs for Solana agents and LLMs. It offers 52 endpoints covering wallet profiling, risk scoring, token due‑diligence, whale tracking, cross‑venue perpetual market structure, tokenized‑stock basis, event alerts, portfolio time‑series, agent‑attention signals, trade‑lifecycle suite, and StonkFun reward‑coin intelligence. Pricing is pay‑per‑call via USDC on Solana or Base, or card via Stripe, with no API keys required.
image: https://www.solenrich.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.solenrich.com.
  name: SolEnrich MCP Server
  slug: solenrich-com-mcp-yml
modified: '2026-11-24'
name: SolEnrich
nav: Providers
network: true
overview: 'SolEnrich publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Entry Points API. Tagged areas include Blockchain, Solana, Onchain Intelligence, and Cryptocurrency.


  The SolEnrich catalog on APIs.io includes 1 Spectral governance ruleset.


  SolEnrich''s developer surface includes documentation and 12 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SolEnrich API Rules
  rule_count: 32
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 3
  slug: solenrich-com-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SolEnrich Domain Security
  slug: solenrich-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solenrich-com
tags:
- Blockchain
- Solana
- Onchain Intelligence
- Cryptocurrency
website: https://www.solenrich.com/
---
