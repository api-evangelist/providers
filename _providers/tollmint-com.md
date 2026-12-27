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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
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
    idempotency: derived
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
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pay-per-call data and capability API for autonomous agents.
  name: Tollmint API
  slug: tollmint-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/tollmint-com/rules/tollmint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tollmint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/json-ld/tollmint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tollmint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tollmint-com/vocabulary/tollmint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tollmint-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tollmint-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/data-model/tollmint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tollmint-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/conventions/tollmint-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tollmint-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/conventions/tollmint-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tollmint-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/errors/tollmint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tollmint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tollmint-com/conformance/tollmint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tollmint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tollmint-com/llms/tollmint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tollmint-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tollmint-com/a2a/tollmint-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tollmint-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tollmint-com/mcp/tollmint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tollmint-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tollmint-com/hosts/tollmint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tollmint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tollmint-com/vendors/tollmint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tollmint-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tollmint-com/security/tollmint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tollmint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tollmint.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.tollmint.com/openapi.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.tollmint.com/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://api.tollmint.com/llms.txt
- group: other
  title: ''
  type: Health
  url: https://api.tollmint.com/health
- group: commercial
  title: ''
  type: Pricing
  url: https://tollmint.com/
created: '2026-11-26'
description: Tollmint provides a pay‑per‑call data and analysis API designed for autonomous agents. It offers on‑demand access to curated datasets without requiring accounts or invoices. Pricing is quoted per request and paid via blockchain transactions on Base Sepolia testnet. The service emphasizes machine‑readable documentation, including an OpenAPI 3.1 spec, plain‑language llms.txt catalog, and health endpoint. It targets developers building AI agents that need up‑to‑date regulatory and behavioural data.
jsonld:
- class_count: 4
  name: Tollmint Com Context
  property_count: 15
  slug: tollmint-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tollmint.com.
  name: Tollmint MCP Server
  slug: tollmint-com-mcp-yml
modified: '2026-11-26'
name: Tollmint
nav: Providers
network: true
overview: 'Tollmint publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Autonomous Agents, Pay-per-call, and Machine Learning.


  The Tollmint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tollmint''s developer surface includes API reference, pricing, and 19 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Tollmint API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: tollmint-com-rules
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 8.7
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tollmint Domain Security
  slug: tollmint-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: tollmint-com-score-and-humanize-content
  slug: tollmint-com-score-and-humanize-content
  url: https://artifacts.apis.io/tollmint-com/skills/tollmint-com-score-and-humanize-content.md
slug: tollmint-com
tags:
- Data
- Autonomous Agents
- Pay-per-call
- Machine Learning
website: https://tollmint.com/
---
