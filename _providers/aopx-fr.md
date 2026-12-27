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
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: aopx-fr Agentic Access
  operation_count: 5
  slug: aopx-fr-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.aopx.fr
  baseurl_source: declared
  description: The AOPX Recommend v0 API from aopx-fr — 5 operation(s) for aopx recommend v0.
  name: aopx-fr AOPX Recommend v0 API
  slug: aopx-fr-aopx-recommend-v0-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/aopx-fr/capabilities/aopx-fr-capability-edges.yml
  title: aopx-fr Business Capability Map
  type: CapabilityMap
  url: capabilities/aopx-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aopx-fr/agentic-access/aopx-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aopx-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aopx-fr/rules/aopx-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/aopx-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/aopx-fr/json-ld/aopx-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aopx-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/aopx-fr/vocabulary/aopx-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aopx-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aopx-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aopx-fr/data-model/aopx-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aopx-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/aopx-fr/errors/aopx-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aopx-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aopx-fr/conformance/aopx-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aopx-fr-conformance.yml
- group: build
  href: https://artifacts.apis.io/aopx-fr/mcp/aopx-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aopx-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aopx-fr/mcp/aopx-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aopx-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/aopx-fr/hosts/aopx-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aopx-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/aopx-fr/vendors/aopx-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aopx-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aopx-fr/security/aopx-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aopx-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aopx.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://aopx.fr/api-reference.html
- group: docs
  title: ''
  type: APIReference
  url: https://aopx.fr/api-reference.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aopx.fr/legals.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aopx.fr/legals.html
- group: commercial
  href: https://artifacts.apis.io/aopx-fr/terms/aopx-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aopx-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aopx-fr/privacy/aopx-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aopx-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aopx-fr/eligibility/aopx-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aopx-fr-eligibility.yml
created: '2026-10-30'
description: AOPX Labs provides an evidence‑based provider‑selection layer for software agents, routing search API requests through measured benchmarks, fallback logic, and reported production outcomes. Originating from a token experiment, the project now focuses on AI agent routing, MCP tools, public benchmarks, and transparent evidence of provider performance.
image: https://aopx.fr/bonhomme.png
json_schemas:
- name: OutcomeRequest
  property_count: 2
  slug: aopx-fr-outcome-request
- name: OutcomeResponse
  property_count: 5
  slug: aopx-fr-outcome-response
- name: RecommendRequest
  property_count: 6
  slug: aopx-fr-recommend-request
- name: RecommendResponse
  property_count: 11
  slug: aopx-fr-recommend-response
jsonld:
- class_count: 7
  name: Aopx Fr Context
  property_count: 30
  slug: aopx-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.aopx.fr.
  name: aopx-fr MCP Server
  slug: aopx-fr-mcp-yml
modified: '2026-10-30'
name: aopx-fr
nav: Providers
network: true
overview: 'aopx-fr publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: AOPX Recommend v0 API. Tagged areas include Search, Artificial Intelligence, Routing, Benchmarks, and Evidence.


  The aopx-fr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aopx-fr''s developer surface includes documentation, API reference, and 20 more developer resources.'
plans:
- name: aopx-fr Plans Pricing
  plan_count: 0
  slug: aopx-fr-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: aopx-fr Rate Limits
  slug: aopx-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: aopx-fr API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: aopx-fr-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.76
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 22.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aopx-fr/aopx-fr-2026-11-03T120910.png
security:
- kind: authentication
  name: aopx-fr Authentication
  slug: aopx-fr-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: aopx-fr Domain Security
  slug: aopx-fr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: aopx-fr-recommend-provider
  slug: aopx-fr-recommend-provider
  url: https://artifacts.apis.io/aopx-fr/skills/aopx-fr-recommend-provider.md
slug: aopx-fr
tags:
- Search
- Artificial Intelligence
- Routing
- Benchmarks
- Evidence
website: https://aopx.fr/
---
