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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StateMind.AI Agentic Access
  operation_count: 2
  slug: statemind-ai-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.statemind.ai
  baseurl_source: declared
  description: The Info API from StateMind.AI — 1 operation(s) for info.
  name: StateMind.AI Info API
  slug: statemind-ai-info-api
- baseURL: https://api.statemind.ai
  baseurl_source: declared
  description: The Validate API from StateMind.AI — 1 operation(s) for validate.
  name: StateMind.AI Validate API
  slug: statemind-ai-validate-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/statemind-ai/capabilities/statemind-ai-capability-edges.yml
  title: StateMind.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/statemind-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/statemind-ai/agentic-access/statemind-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statemind-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/statemind-ai/rules/statemind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/statemind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/statemind-ai/json-ld/statemind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statemind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/statemind-ai/vocabulary/statemind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statemind-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statemind-ai/data-model/statemind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statemind-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/statemind-ai/changelog/statemind-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/statemind-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/statemind-ai/errors/statemind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statemind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statemind-ai/conformance/statemind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statemind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statemind-ai/llms/statemind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statemind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/statemind-ai/a2a/statemind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/statemind-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/statemind-ai/mcp/statemind-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/statemind-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/statemind-ai/well-known/statemind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statemind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/statemind-ai/hosts/statemind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statemind-ai-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.statemind.ai/v1/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.statemind.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/statemind-ai/security/statemind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statemind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statemind.ai/
created: '2026-11-25'
description: StateMind.AI designs and builds concept AI systems that go beyond prototypes to working implementations. It creates intermediate representations (SMIR) for AI‑generated code, validates and runs them, and offers domain‑specific solutions such as maritime risk assessment (Tide). The company focuses on explainable, accountable AI that integrates data pipelines, model inference, and user‑operable interfaces.
image: https://statemind.ai/logo.svg?v=1f76cda7
json_schemas:
- name: ServiceInfo
  property_count: 10
  slug: statemind-ai-service-info
- name: ValidateRequest
  property_count: 4
  slug: statemind-ai-validate-request
- name: ValidateResponse
  property_count: 9
  slug: statemind-ai-validate-response
jsonld:
- class_count: 14
  name: Statemind Ai Context
  property_count: 59
  slug: statemind-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.statemind.ai.
  name: StateMind.AI MCP Server
  slug: statemind-ai-mcp-yml
modified: '2026-11-25'
name: StateMind.AI
nav: Providers
network: true
overview: 'StateMind.AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Info API and Validate API. Tagged areas include Artificial Intelligence, Concept Design, Code Generation, Maritime Risk, and Explainable AI.


  The StateMind.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StateMind.AI''s developer surface includes changelog, API reference, and 16 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: StateMind.AI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: statemind-ai-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 27.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: StateMind.AI Domain Security
  slug: statemind-ai-domain-security
  summary_line: TLSv1.3
slug: statemind-ai
tags:
- Artificial Intelligence
- Concept Design
- Code Generation
- Maritime Risk
- Explainable AI
website: https://statemind.ai/
---
