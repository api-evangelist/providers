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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ModelRight Agentic Access
  operation_count: 1
  slug: modelright-dev-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://modelright.dev
  baseurl_source: declared
  description: The Models API from ModelRight — 1 operation(s) for models.
  name: ModelRight Models API
  slug: modelright-dev-models-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/modelright-dev/vocabulary/modelright-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modelright-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/modelright-dev/data-model/modelright-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modelright-dev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/modelright-dev/agentic-access/modelright-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modelright-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/modelright-dev/rules/modelright-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/modelright-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/modelright-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modelright-dev/errors/modelright-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modelright-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modelright-dev/conformance/modelright-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modelright-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/modelright-dev/llms/modelright-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelright-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/modelright-dev/a2a/modelright-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/modelright-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/modelright-dev/mcp/modelright-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modelright-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/modelright-dev/well-known/modelright-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modelright-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/modelright-dev/hosts/modelright-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modelright-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/modelright-dev/security/modelright-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelright-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelright.dev/
created: '2026-11-19'
description: ModelRight provides a live registry of AI model specifications, context window sizes, and per‑million‑token pricing across top providers. It offers rankings, comparisons, a cost calculator, and a public API for developers to integrate up‑to‑date model data into their applications and services.
json_schemas:
- name: Model
  property_count: 0
  slug: modelright-dev-model
layout: provider
mcp_servers:
- description: Remote MCP server at modelright.dev.
  name: ModelRight MCP Server
  slug: modelright-dev-mcp-yml
modified: '2026-11-19'
name: ModelRight
nav: Providers
network: true
overview: 'ModelRight publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Models API. Tagged areas include Artificial Intelligence, Registry, Pricing, Models, and Open Data.


  The ModelRight catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: ModelRight API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: modelright-dev-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.16
      facet: regulatory
      mean: 13.3
      score: 5.6
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 48.0
    developer_ergonomics: 6.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 21.9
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ModelRight Domain Security
  slug: modelright-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: modelright-dev-lookup-model
  slug: modelright-dev-lookup-model
  url: https://artifacts.apis.io/modelright-dev/skills/modelright-dev-lookup-model.md
slug: modelright-dev
tags:
- Artificial Intelligence
- Registry
- Pricing
- Models
- Open Data
website: https://modelright.dev/
---
