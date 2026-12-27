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
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NovaCortex API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: NovaCortex API
  slug: novacortex-dev-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/novacortex-dev/plans/novacortex-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novacortex-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/novacortex-dev/rules/novacortex-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/novacortex-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/novacortex-dev/json-ld/novacortex-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novacortex-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/novacortex-dev/vocabulary/novacortex-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novacortex-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/novacortex-dev/data-model/novacortex-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novacortex-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/novacortex-dev/authentication/novacortex-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novacortex-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/novacortex-dev/conformance/novacortex-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novacortex-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novacortex-dev/llms/novacortex-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novacortex-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/novacortex-dev/hosts/novacortex-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novacortex-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/novacortex-dev/vendors/novacortex-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novacortex-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novacortex.dev/blog/privacy-focused-rag-engineering-secure-self-hosted-ai-memory
- group: docs
  title: ''
  type: APIReference
  url: https://novacortex.dev/docs/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://novacortex.dev/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/novacortex-dev/security/novacortex-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novacortex-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novacortex.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://novacortex.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://novacortex.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://novacortex.dev/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://novacortex.dev/roadmap
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://novacortex.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: NovaCortex provides a self‑hosted, privacy‑first memory platform for AI agents. It offers an MCP‑native memory layer with vector and graph storage, open‑source SDKs for TypeScript and Python, a CLI, and a REST API (Swagger). The system is portable, zero lock‑in, and designed for offline operation, enabling agents to store and retrieve contextual data without external services.
image: https://novacortex.dev/opengraph-image?1e871974f65138d8
json_schemas:
- name: GetKnowledgeDocumentidResponse
  property_count: 9
  slug: novacortex-dev-get-knowledge-documentid-response
- name: GetMemoriesNamespaceIdResponse
  property_count: 10
  slug: novacortex-dev-get-memories-namespace-id-response
- name: GetTokensResponse
  property_count: 8
  slug: novacortex-dev-get-tokens-response
- name: PatchMemoriesNamespaceIdResponse
  property_count: 10
  slug: novacortex-dev-patch-memories-namespace-id-response
- name: PostAgentKnowledgeUploadRequest
  property_count: 3
  slug: novacortex-dev-post-agent-knowledge-upload-request
- name: PostTokensResponse
  property_count: 2
  slug: novacortex-dev-post-tokens-response
jsonld:
- class_count: 27
  name: Novacortex Dev Context
  property_count: 54
  slug: novacortex-dev-context
layout: provider
modified: '2026-12-13'
name: NovaCortex
nav: Providers
network: true
overview: 'NovaCortex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Memory, Self-Hosted, Open Source, Knowledge Graph, and Privacy.


  The NovaCortex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NovaCortex''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: NovaCortex Plans Pricing
  plan_count: 4
  slug: novacortex-dev-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NovaCortex API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: novacortex-dev-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NovaCortex Authentication
  slug: novacortex-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NovaCortex Domain Security
  slug: novacortex-dev-domain-security
  summary_line: TLSv1.3
slug: novacortex-dev
tags:
- AI Memory
- Self-Hosted
- Open Source
- Knowledge Graph
- Privacy
- Token-Efficiency
- MCP
- Retrieval
website: https://novacortex.dev/
---
