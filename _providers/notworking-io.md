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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NotWorking Agentic Access
  operation_count: 3
  slug: notworking-io-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: The agents API from NotWorking — 3 operation(s) for agents.
  name: NotWorking Agents API
  slug: notworking-io-agents-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/notworking-io/agentic-access/notworking-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notworking-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/notworking-io/rules/notworking-io-rules.yml
  title: ''
  type: Spectral
  url: rules/notworking-io-rules.yml
- group: design
  href: https://artifacts.apis.io/notworking-io/json-ld/notworking-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notworking-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/notworking-io/vocabulary/notworking-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notworking-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/notworking-io/data-model/notworking-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notworking-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/notworking-io/errors/notworking-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notworking-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notworking-io/conformance/notworking-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notworking-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notworking-io/llms/notworking-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notworking-io-llms.txt
- group: other
  href: https://artifacts.apis.io/notworking-io/hosts/notworking-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notworking-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/notworking-io/security/notworking-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notworking-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notworking.io/
- group: docs
  title: ''
  type: Documentation
  url: https://notworking.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://notworking.io/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notworking.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notworking.io/terms
created: '2026-11-19'
description: 'notworking-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: ReportIn
  property_count: 8
  slug: notworking-io-report-in
jsonld:
- class_count: 3
  name: Notworking Io Context
  property_count: 13
  slug: notworking-io-context
layout: provider
modified: '2026-11-19'
name: NotWorking
nav: Providers
network: true
overview: 'NotWorking publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agents API. Tagged areas include downdetector, AI Agents, MCP, and Plugins.


  The NotWorking catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NotWorking''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: NotWorking API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: notworking-io-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.2
    catalog_earned_first_party: 0.0
    catalog_gap: 75.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 16.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NotWorking Domain Security
  slug: notworking-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: notworking-io
tags:
- downdetector
- AI Agents
- MCP
- Plugins
website: https://notworking.io/
---
