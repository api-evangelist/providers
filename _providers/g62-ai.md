---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: G62 Agentic Access
  operation_count: 3
  slug: g62-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://g62.ai
  baseurl_source: declared
  description: The Searches API from G62 — 2 operation(s) for searches.
  name: G62 Searches API
  slug: g62-ai-searches-api
- baseURL: https://g62.ai
  baseurl_source: declared
  description: The Status API from G62 — 1 operation(s) for status.
  name: G62 Status API
  slug: g62-ai-status-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/g62-ai/agentic-access/g62-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/g62-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/g62-ai/plans/g62-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/g62-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/rules/g62-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/g62-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/json-ld/g62-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/g62-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/g62-ai/vocabulary/g62-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/g62-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/g62-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/data-model/g62-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/g62-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/conventions/g62-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/g62-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/conventions/g62-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/g62-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/errors/g62-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/g62-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/g62-ai/conformance/g62-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/g62-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/g62-ai/llms/g62-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/g62-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/g62-ai/hosts/g62-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/g62-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/g62-ai/vendors/g62-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/g62-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/g62-ai/authentication/g62-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/g62-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/g62-ai/security/g62-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/g62-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://g62.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://g62.ai/developers.html
- group: docs
  title: ''
  type: APIReference
  url: https://g62.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://g62.ai/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://g62.ai/openapi.json
  - status: 401
    url: https://g62.ai/mcp
  - status: 200
    url: https://g62.ai/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: G62 provides AI‑powered patent search across 25.5 million US and European patent documents. Developers can integrate public patent data into applications or AI assistants via a single token, using REST or MCP endpoints. The service offers ranked results, publication links, and coverage information, with transparent pricing and a developer workspace for token management.
image: https://g62.ai/og.png?v=atlas-20260905-1
json_schemas:
- name: SearchRequest
  property_count: 7
  slug: g62-ai-search-request
- name: Search
  property_count: 9
  slug: g62-ai-search
jsonld:
- class_count: 2
  name: G62 Ai Context
  property_count: 16
  slug: g62-ai-context
layout: provider
modified: '2026-11-09'
name: G62
nav: Providers
network: true
overview: 'G62 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Searches API and Status API. Tagged areas include Artificial Intelligence, Patent Search, Developer Tools, REST, and MCP.


  The G62 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  G62''s developer surface includes authentication, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: G62 Plans Pricing
  plan_count: 2
  slug: g62-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: G62 API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: g62-ai-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: G62 Authentication
  slug: g62-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: G62 Domain Security
  slug: g62-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: g62-ai-patent-search-workflow
  slug: g62-ai-patent-search-workflow
  url: https://artifacts.apis.io/g62-ai/skills/g62-ai-patent-search-workflow.md
slug: g62-ai
tags:
- Artificial Intelligence
- Patent Search
- Developer Tools
- REST
- MCP
website: https://g62.ai/
---
