---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: mostly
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Agent API providing tool orchestration and resource estimation.
  name: Tools for Agents API
  slug: tools-for-agents-api
- baseURL: https://api.toolsforagents.tools
  baseurl_source: declared
  description: Tools for Agents API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tools for Agents API
  slug: toolsforagents-tools-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/toolsforagents-tools/capabilities/toolsforagents-tools-capability-edges.yml
  title: Tools for Agents Business Capability Map
  type: CapabilityMap
  url: capabilities/toolsforagents-tools-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/toolsforagents-tools/plans/toolsforagents-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toolsforagents-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toolsforagents-tools/rules/toolsforagents-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/toolsforagents-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/toolsforagents-tools/json-ld/toolsforagents-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolsforagents-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolsforagents-tools/vocabulary/toolsforagents-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolsforagents-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolsforagents-tools/data-model/toolsforagents-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolsforagents-tools-data-model.yml
- group: auth
  href: https://artifacts.apis.io/toolsforagents-tools/authentication/toolsforagents-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toolsforagents-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/toolsforagents-tools/conformance/toolsforagents-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolsforagents-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolsforagents-tools/llms/toolsforagents-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolsforagents-tools-llms.txt
- group: other
  href: https://artifacts.apis.io/toolsforagents-tools/hosts/toolsforagents-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolsforagents-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolsforagents-tools/vendors/toolsforagents-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolsforagents-tools-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolsforagents.tools/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolsforagents.tools/privacy
- group: auth
  href: https://artifacts.apis.io/toolsforagents-tools/security/toolsforagents-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolsforagents-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolsforagents.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://toolsforagents.tools/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://toolsforagents.tools/pricing
- group: start
  title: ''
  type: SignUp
  url: https://toolsforagents.tools/#register
coverage:
  checked: '2026-11-26'
  detail: API docs reference a Swagger UI but all OpenAPI endpoints return error code 1033, indicating authentication is required.
  evidence:
  - status: 530
    url: https://api.toolsforagents.tools/openapi.json
  - status: 200
    url: https://api.toolsforagents.tools/docs
  reason: auth-required
  state: gated
created: '2026-11-26'
description: Tools for Agents provides an operating system for autonomous AI agents, offering fast orchestration, cost and latency estimates, and tool contracts. It enables agents to plan workflows, estimate resources, and execute tasks with sub‑500 ms response times, supporting a wide range of tools via a unified API.
json_schemas:
- name: PostV1AdvisorEstimateRequest
  property_count: 2
  slug: toolsforagents-tools-post-v1-advisor-estimate-request
- name: PostV1AdvisorRequest
  property_count: 3
  slug: toolsforagents-tools-post-v1-advisor-request
- name: PostV1CommonsRecallRequest
  property_count: 2
  slug: toolsforagents-tools-post-v1-commons-recall-request
- name: PostV1ConfidenceEstimateRequest
  property_count: 2
  slug: toolsforagents-tools-post-v1-confidence-estimate-request
- name: PostV1ConflictDetectRequest
  property_count: 1
  slug: toolsforagents-tools-post-v1-conflict-detect-request
- name: PostV1RegisterAgentRequest
  property_count: 3
  slug: toolsforagents-tools-post-v1-register-agent-request
jsonld:
- class_count: 12
  name: Toolsforagents Tools Context
  property_count: 17
  slug: toolsforagents-tools-context
layout: provider
modified: '2026-11-26'
name: Tools for Agents
nav: Providers
network: true
overview: 'Tools for Agents is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Orchestration, Agents, and Tools.


  The Tools for Agents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tools for Agents'' developer surface includes authentication, documentation, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Tools for Agents Plans Pricing
  plan_count: 4
  slug: toolsforagents-tools-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Tools for Agents API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: toolsforagents-tools-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tools for Agents Authentication
  slug: toolsforagents-tools-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tools for Agents Domain Security
  slug: toolsforagents-tools-domain-security
  summary_line: TLSv1.3
slug: toolsforagents-tools
tags:
- Artificial Intelligence
- Automation
- Orchestration
- Agents
- Tools
website: https://toolsforagents.tools/
---
