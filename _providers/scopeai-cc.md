---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ScopeAI Agentic Access
  operation_count: 27
  slug: scopeai-cc-agentic-access
  summary_line: 27 operations · 10 acting
api_count: 1
apis:
- baseURL: https://scopeai.cc
  baseurl_source: declared
  description: The Account API from ScopeAI — 5 operation(s) for account.
  name: ScopeAI Account API
  slug: scopeai-cc-account-api
- baseURL: https://scopeai.cc
  baseurl_source: declared
  description: The Agents API from ScopeAI — 3 operation(s) for agents.
  name: ScopeAI Agents API
  slug: scopeai-cc-agents-api
- baseURL: https://scopeai.cc
  baseurl_source: declared
  description: The Geo API from ScopeAI — 15 operation(s) for geo.
  name: ScopeAI Geo API
  slug: scopeai-cc-geo-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/scopeai-cc/capabilities/scopeai-cc-capability-edges.yml
  title: ScopeAI Business Capability Map
  type: CapabilityMap
  url: capabilities/scopeai-cc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scopeai-cc/agentic-access/scopeai-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scopeai-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/rules/scopeai-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/scopeai-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/json-ld/scopeai-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scopeai-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/scopeai-cc/vocabulary/scopeai-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scopeai-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/data-model/scopeai-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scopeai-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/conventions/scopeai-cc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scopeai-cc-conventions.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/conventions/scopeai-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scopeai-cc-conventions.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/errors/scopeai-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scopeai-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scopeai-cc/conformance/scopeai-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scopeai-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scopeai-cc/llms/scopeai-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scopeai-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/scopeai-cc/hosts/scopeai-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scopeai-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/scopeai-cc/vendors/scopeai-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scopeai-cc-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ggml-org/llama.cpp/releases/tag/b11609
- group: docs
  title: ''
  type: APIReference
  url: https://scopeai.cc/agents/quickstart
- group: auth
  href: https://artifacts.apis.io/scopeai-cc/authentication/scopeai-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scopeai-cc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scopeai-cc/security/scopeai-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scopeai-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scopeai.cc/
created: '2026-11-23'
description: ScopeAI is a platform that aggregates and visualizes real‑time AI developments, including model releases, product updates, open‑source projects, funding events, and deep‑dive analyses. It provides curated AI timelines, rankings, geographic observations, and a searchable knowledge base, helping users stay informed about the rapidly evolving artificial intelligence ecosystem.
json_schemas:
- name: GEO Agent Service Profile 0.1-draft messages
  property_count: 0
  slug: scopeai-cc-agent-message
- name: Check
  property_count: 14
  slug: scopeai-cc-check
- name: PaidQuoteInput
  property_count: 8
  slug: scopeai-cc-paid-quote-input
- name: ProjectInput
  property_count: 8
  slug: scopeai-cc-project-input
- name: ProjectPatch
  property_count: 10
  slug: scopeai-cc-project-patch
- name: Project
  property_count: 13
  slug: scopeai-cc-project
jsonld:
- class_count: 18
  name: Scopeai Cc Context
  property_count: 62
  slug: scopeai-cc-context
layout: provider
modified: '2026-11-23'
name: ScopeAI
nav: Providers
network: true
overview: 'ScopeAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Agents API, and Geo API. Tagged areas include Company, Artificial Intelligence, Aggregator, Real-Time, and Analytics.


  The ScopeAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScopeAI''s developer surface includes changelog, API reference, authentication, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ScopeAI API Rules
  rule_count: 45
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 10
  slug: scopeai-cc-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScopeAI Authentication
  slug: scopeai-cc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ScopeAI Domain Security
  slug: scopeai-cc-domain-security
  summary_line: TLSv1.3
slug: scopeai-cc
tags:
- Company
- Artificial Intelligence
- Aggregator
- Real-Time
- Analytics
- Platform
website: https://scopeai.cc/
---
