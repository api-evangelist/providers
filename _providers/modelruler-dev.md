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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Model Ruler Agentic Access
  operation_count: 12
  slug: modelruler-dev-agentic-access
  summary_line: 12 operations · 12 acting
api_count: 1
apis:
- baseURL: https://modelruler.dev
  baseurl_source: declared
  description: The Calculate API from Model Ruler — 12 operation(s) for calculate.
  name: Model Ruler Calculate API
  slug: modelruler-dev-calculate-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/modelruler-dev/agentic-access/modelruler-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modelruler-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/modelruler-dev/rules/modelruler-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/modelruler-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/modelruler-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modelruler-dev/errors/modelruler-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modelruler-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modelruler-dev/conformance/modelruler-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modelruler-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modelruler-dev/llms/modelruler-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelruler-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/modelruler-dev/mcp/modelruler-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modelruler-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/modelruler-dev/hosts/modelruler-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modelruler-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/modelruler-dev/vendors/modelruler-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modelruler-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modelruler.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modelruler.dev/privacy/
- group: auth
  href: https://artifacts.apis.io/modelruler-dev/security/modelruler-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelruler-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelruler.dev/
created: '2026-11-19'
description: Model Ruler provides deterministic, source‑dated calculators for AI costs across LLM, RAG, evaluation, observability, self‑hosting, automation, and agent workflows. It offers transparent pricing without API keys, accounts, or data retention, helping users plan and compare provider expenses reliably.
layout: provider
mcp_servers:
- description: Remote MCP server at modelruler.dev.
  name: Model Ruler MCP Server
  slug: modelruler-dev-mcp-yml
modified: '2026-11-19'
name: Model Ruler
nav: Providers
network: true
overview: 'Model Ruler publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Calculate API. Tagged areas include Artificial Intelligence, Cost Calculator, LLM, RAG, and Automation.


  The Model Ruler catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Model Ruler API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: modelruler-dev-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 6.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Model Ruler Domain Security
  slug: modelruler-dev-domain-security
  summary_line: TLSv1.3
slug: modelruler-dev
tags:
- Artificial Intelligence
- Cost Calculator
- LLM
- RAG
- Automation
website: https://modelruler.dev/
---
