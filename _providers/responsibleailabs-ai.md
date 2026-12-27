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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'responsibleailabs-ai API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: responsibleailabs-ai API
  slug: responsibleailabs-ai-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/responsibleailabs-ai/vendors/responsibleailabs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/responsibleailabs-ai-vendors.yml
- group: design
  href: https://artifacts.apis.io/responsibleailabs-ai/rules/responsibleailabs-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/responsibleailabs-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/responsibleailabs-ai/json-ld/responsibleailabs-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/responsibleailabs-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/responsibleailabs-ai/vocabulary/responsibleailabs-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/responsibleailabs-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/responsibleailabs-ai/data-model/responsibleailabs-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/responsibleailabs-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/responsibleailabs-ai/conformance/responsibleailabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/responsibleailabs-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/responsibleailabs-ai/a2a/responsibleailabs-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/responsibleailabs-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/responsibleailabs-ai/hosts/responsibleailabs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/responsibleailabs-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/responsibleailabs-ai/packages/responsibleailabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/responsibleailabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/responsibleailabs-ai/packages/responsibleailabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/responsibleailabs-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.responsibleailabs.ai/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.responsibleailabs.ai/
- group: auth
  href: https://artifacts.apis.io/responsibleailabs-ai/security/responsibleailabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/responsibleailabs-ai-domain-security.yml
coverage:
  checked: '2026-11-23'
  detail: Documentation is provided as markdown pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.responsibleailabs.ai/api-reference/overview.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: 'responsibleailabs-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetRailscoreV1ConfigResponse
  property_count: 3
  slug: responsibleailabs-ai-get-railscore-v1-config-response
- name: PostRailscoreV1ComplianceCheckResponse
  property_count: 2
  slug: responsibleailabs-ai-post-railscore-v1-compliance-check-response
- name: PostRailscoreV1ComplianceDpdpEmitRequest
  property_count: 2
  slug: responsibleailabs-ai-post-railscore-v1-compliance-dpdp-emit-request
- name: PostRailscoreV1ComplianceDpdpEmitResponse
  property_count: 2
  slug: responsibleailabs-ai-post-railscore-v1-compliance-dpdp-emit-response
- name: PostRailscoreV1ComplianceDpdpScanResponse
  property_count: 10
  slug: responsibleailabs-ai-post-railscore-v1-compliance-dpdp-scan-response
- name: PostRailscoreV1EvalResponse
  property_count: 3
  slug: responsibleailabs-ai-post-railscore-v1-eval-response
jsonld:
- class_count: 10
  name: Responsibleailabs Ai Context
  property_count: 27
  slug: responsibleailabs-ai-context
layout: provider
modified: '2026-11-23'
name: responsibleailabs-ai
nav: Providers
network: true
overview: 'responsibleailabs-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The responsibleailabs-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  responsibleailabs-ai''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: responsibleailabs-ai API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: responsibleailabs-ai-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 27.9
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: responsibleailabs-ai Domain Security
  slug: responsibleailabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: responsibleailabs-ai
tags:
- Company
---
