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
    auth_clarity: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public JSON API and MCP server for AI agents providing size comparisons and visualizations.
  name: VisualizeVolume API
  slug: visualizevolume-api
- description: VisualizeVolume API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VisualizeVolume API
  slug: visualizevolume-com-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/visualizevolume-com/rules/visualizevolume-com-rules.yml
  title: ''
  type: Spectral
  url: rules/visualizevolume-com-rules.yml
- group: design
  href: https://artifacts.apis.io/visualizevolume-com/json-ld/visualizevolume-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/visualizevolume-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/visualizevolume-com/vocabulary/visualizevolume-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visualizevolume-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/visualizevolume-com/data-model/visualizevolume-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visualizevolume-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/visualizevolume-com/conformance/visualizevolume-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visualizevolume-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/visualizevolume-com/llms/visualizevolume-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visualizevolume-com-llms.txt
- group: other
  href: https://artifacts.apis.io/visualizevolume-com/hosts/visualizevolume-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visualizevolume-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/visualizevolume-com/vendors/visualizevolume-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visualizevolume-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://visualizevolume.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visualizevolume.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://visualizevolume.com/developers
- group: auth
  href: https://artifacts.apis.io/visualizevolume-com/security/visualizevolume-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visualizevolume-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://visualizevolume.com/
coverage:
  checked: '2026-11-28'
  detail: Developer portal provides API description but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or WSDL spec.
  evidence:
  - status: 200
    url: https://visualizevolume.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VisualizeVolume provides a public JSON API and MCP server that lets AI agents and developers ask "how big is it really?" to receive exact numbers, plain‑language size descriptions, and true‑to‑scale photos of animals, objects, crowds and more. The service offers real‑time comparisons and visualizations for a wide range of everyday items.
image: https://visualizevolume.com/opengraph-image?f0cb70e06a813b9f
json_schemas:
- name: GetApiV1AnswerResponse
  property_count: 9
  slug: visualizevolume-com-get-api-v1-answer-response
- name: PostApiV1AnswerRequest
  property_count: 2
  slug: visualizevolume-com-post-api-v1-answer-request
- name: PostApiV1AnswerResponse
  property_count: 9
  slug: visualizevolume-com-post-api-v1-answer-response
jsonld:
- class_count: 3
  name: Visualizevolume Com Context
  property_count: 11
  slug: visualizevolume-com-context
layout: provider
modified: '2026-11-28'
name: VisualizeVolume
nav: Providers
network: true
overview: 'VisualizeVolume is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Visualization, Data, and Comparison.


  The VisualizeVolume catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: VisualizeVolume API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: visualizevolume-com-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 20.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VisualizeVolume Domain Security
  slug: visualizevolume-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: visualizevolume-com
tags:
- Company
- Artificial Intelligence
- Visualization
- Data
- Comparison
website: https://visualizevolume.com/
---
