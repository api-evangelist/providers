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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 14.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TANDIU Agentic Access
  operation_count: 1
  slug: tandiu-cn-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public static JSON feeds providing AI model pricing, GPU costs, benchmarks and procurement data.
  name: TANDIU Open Data Feeds
  slug: tandiu-open-data-feeds
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/tandiu-cn/agentic-access/tandiu-cn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tandiu-cn-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tandiu-cn/plans/tandiu-cn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tandiu-cn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tandiu-cn/rules/tandiu-cn-rules.yml
  title: ''
  type: Spectral
  url: rules/tandiu-cn-rules.yml
- group: design
  href: https://artifacts.apis.io/tandiu-cn/conformance/tandiu-cn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tandiu-cn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tandiu-cn/llms/tandiu-cn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandiu-cn-llms.txt
- group: other
  href: https://artifacts.apis.io/tandiu-cn/a2a/tandiu-cn-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tandiu-cn-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tandiu-cn/mcp/tandiu-cn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tandiu-cn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tandiu-cn/well-known/tandiu-cn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tandiu-cn-well-known.yml
- group: other
  href: https://artifacts.apis.io/tandiu-cn/hosts/tandiu-cn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tandiu-cn-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tandiu-cn/security/tandiu-cn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandiu-cn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tandiu.cn/
- group: docs
  title: ''
  type: APIReference
  url: https://tandiu.cn/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://tandiu.cn/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tandiu.cn/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tandiu.cn/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tandiu.cn/token-market
created: '2026-11-26'
description: TANDIU (钽铥) is a data platform focused on AI infrastructure pricing, evaluation, and procurement. It aggregates model token pricing, GPU hardware costs, cloud rental rates, and on‑premise deployment expenses, providing daily updated metrics and market analysis for enterprises and developers. The service also tracks MCP access status of major AI providers and offers tools for budgeting and procurement decisions.
image: https://www.tandiu.cn/og-tandiu.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at tandiu.cn.
  name: TANDIU MCP Server
  slug: tandiu-cn-mcp-yml
modified: '2026-11-26'
name: TANDIU
nav: Providers
network: true
overview: 'TANDIU is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Infrastructure, Pricing, and Data.


  The TANDIU catalog on APIs.io includes 1 Spectral governance ruleset.


  TANDIU''s developer surface includes API reference, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: TANDIU Plans Pricing
  plan_count: 2
  slug: tandiu-cn-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: TANDIU API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: tandiu-cn-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TANDIU Domain Security
  slug: tandiu-cn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tandiu-cn
tags:
- Company
- Artificial Intelligence
- Infrastructure
- Pricing
- Data
website: https://tandiu.cn/
---
