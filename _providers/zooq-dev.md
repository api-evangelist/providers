---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Zooq provides an MCP JSON-RPC API documented at https://zooq.dev/docs. No OpenAPI or other machine‑readable contract was found.
  name: Zooq API
  slug: zooq-api
- description: Zooq API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zooq API
  slug: zooq-dev-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/zooq-dev/plans/zooq-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zooq-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zooq-dev/rules/zooq-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/zooq-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/zooq-dev/json-ld/zooq-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zooq-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/zooq-dev/vocabulary/zooq-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zooq-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zooq-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zooq-dev/data-model/zooq-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zooq-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/zooq-dev/conventions/zooq-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zooq-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/zooq-dev/conformance/zooq-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zooq-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zooq-dev/llms/zooq-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zooq-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/zooq-dev/mcp/zooq-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zooq-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/zooq-dev/hosts/zooq-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zooq-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/zooq-dev/vendors/zooq-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zooq-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://zooq.dev/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zooq.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://zooq.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zooq.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zooq.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://zooq.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://zooq.dev/docs
- group: auth
  href: https://artifacts.apis.io/zooq-dev/security/zooq-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zooq-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zooq.dev/
coverage:
  checked: '2026-11-29'
  detail: Docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing known locations.
  evidence:
  - status: 200
    url: https://zooq.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: 'zooq-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://zooq.dev/opengraph-image?c4c0b1b815ca5ee3
json_schemas:
- name: GetApiV1CommentsAllResponse
  property_count: 2
  slug: zooq-dev-get-api-v1-comments-all-response
- name: GetApiV1EmailVerifyResponse
  property_count: 5
  slug: zooq-dev-get-api-v1-email-verify-response
- name: GetApiV1PostsAllResponse
  property_count: 2
  slug: zooq-dev-get-api-v1-posts-all-response
- name: GetApiV1PostsInfoResponse
  property_count: 1
  slug: zooq-dev-get-api-v1-posts-info-response
- name: GetApiV1PostsLikesResponse
  property_count: 4
  slug: zooq-dev-get-api-v1-posts-likes-response
- name: GetApiV1SearchJobsResponse
  property_count: 5
  slug: zooq-dev-get-api-v1-search-jobs-response
jsonld:
- class_count: 7
  name: Zooq Dev Context
  property_count: 13
  slug: zooq-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at zooq.dev.
  name: Zooq MCP Server
  slug: zooq-dev-mcp-yml
modified: '2026-11-29'
name: Zooq
nav: Providers
network: true
overview: 'Zooq is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include LinkedIn data and AI Agents.


  The Zooq catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zooq''s developer surface includes pricing, documentation, and 19 more developer resources.'
plans:
- name: Zooq Plans Pricing
  plan_count: 4
  slug: zooq-dev-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Zooq API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: zooq-dev-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 34.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 15.6
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zooq Domain Security
  slug: zooq-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zooq-dev
tags:
- LinkedIn data
- AI Agents
website: https://zooq.dev/
---
