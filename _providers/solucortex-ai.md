---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SoluCortex platform providing AI knowledge governance features. Documentation is at https://solucortex.ai/docs.
  name: SoluCortex API
  slug: solucortex-api
- description: 'SoluCortex API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SoluCortex API
  slug: solucortex-ai-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/solucortex-ai/capabilities/solucortex-ai-capability-edges.yml
  title: SoluCortex Business Capability Map
  type: CapabilityMap
  url: capabilities/solucortex-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/solucortex-ai/plans/solucortex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solucortex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/solucortex-ai/rules/solucortex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/solucortex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/solucortex-ai/json-ld/solucortex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solucortex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/solucortex-ai/vocabulary/solucortex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solucortex-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/solucortex-ai/data-model/solucortex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solucortex-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/solucortex-ai/authentication/solucortex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solucortex-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/solucortex-ai/conformance/solucortex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solucortex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solucortex-ai/mcp/solucortex-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solucortex-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/solucortex-ai/hosts/solucortex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solucortex-ai-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://solucortex.ai/login
- group: auth
  href: https://artifacts.apis.io/solucortex-ai/security/solucortex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/solucortex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/solucortex-ai/security/solucortex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solucortex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solucortex.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://solucortex.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://solucortex.ai/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://solucortex.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solucortex.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solucortex.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://solucortex.ai/security
- group: start
  title: ''
  type: GettingStarted
  url: https://solucortex.ai/docs/quickstart
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or MCP spec is publicly readable.
  evidence:
  - status: 200
    url: https://solucortex.ai/docs
  - status: 0
    url: https://api.solucortex.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SoluCortex provides technical knowledge governance for AI teams, enabling secure, traceable, and approved project decisions, risks, and conventions. Their platform offers AI agents governed memory, semantic search, and integration with tools like Codex, Claude, and ChatGPT, ensuring consistent context across sessions. Features include per‑project API keys, PostgreSQL‑backed storage, and a focus on AI‑driven knowledge management for enterprises.
image: https://solucortex.ai/images/og-default.png
json_schemas:
- name: GetApiV1MemoriesResponse
  property_count: 3
  slug: solucortex-ai-get-api-v1-memories-response
- name: PostApiV1ContextBuildRequest
  property_count: 3
  slug: solucortex-ai-post-api-v1-context-build-request
- name: PostApiV1MemoriesRequest
  property_count: 6
  slug: solucortex-ai-post-api-v1-memories-request
- name: PostApiV1ProjectsRequest
  property_count: 8
  slug: solucortex-ai-post-api-v1-projects-request
- name: PostApiV1SearchSemanticRequest
  property_count: 5
  slug: solucortex-ai-post-api-v1-search-semantic-request
- name: PostApiV1SearchSemanticResponse
  property_count: 9
  slug: solucortex-ai-post-api-v1-search-semantic-response
jsonld:
- class_count: 15
  name: Solucortex Ai Context
  property_count: 30
  slug: solucortex-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.solucortex.ai.
  name: SoluCortex MCP Server
  slug: solucortex-ai-mcp-yml
modified: '2026-11-25'
name: SoluCortex
nav: Providers
network: true
overview: 'SoluCortex is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Governance, Enterprise, Semantic Search, and Technical Documentation.


  The SoluCortex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoluCortex''s developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, and 16 more developer resources.'
plans:
- name: SoluCortex Plans Pricing
  plan_count: 4
  slug: solucortex-ai-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SoluCortex API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: solucortex-ai-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.9
    discoverability: 60.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SoluCortex Authentication
  slug: solucortex-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SoluCortex Domain Security
  slug: solucortex-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SoluCortex Vulnerability Disclosure
  slug: solucortex-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: solucortex-ai
tags:
- Artificial Intelligence
- Knowledge Governance
- Enterprise
- Semantic Search
- Technical Documentation
website: https://solucortex.ai/
---
