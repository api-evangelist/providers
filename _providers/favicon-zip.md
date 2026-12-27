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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'favicon.zip API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: favicon.zip API
  slug: favicon-zip-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/favicon-zip/rules/favicon-zip-rules.yml
  title: ''
  type: Spectral
  url: rules/favicon-zip-rules.yml
- group: design
  href: https://artifacts.apis.io/favicon-zip/json-ld/favicon-zip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/favicon-zip-context.jsonld
- group: design
  href: https://artifacts.apis.io/favicon-zip/vocabulary/favicon-zip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/favicon-zip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/favicon-zip/data-model/favicon-zip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/favicon-zip-data-model.yml
- group: design
  href: https://artifacts.apis.io/favicon-zip/conformance/favicon-zip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/favicon-zip-conformance.yml
- group: agent
  href: https://artifacts.apis.io/favicon-zip/llms/favicon-zip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/favicon-zip-llms.txt
- group: other
  href: https://artifacts.apis.io/favicon-zip/hosts/favicon-zip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/favicon-zip-hosts.yml
- group: other
  href: https://artifacts.apis.io/favicon-zip/vendors/favicon-zip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/favicon-zip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/favicon-zip/security/favicon-zip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favicon-zip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://favicon.zip/
coverage:
  checked: '2026-11-07'
  detail: API documentation is provided as HTML pages without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://favicon.zip/favicon-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: 'favicon-zip is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://favicon.zip/og.png
json_schemas:
- name: GetApiCheckResponse
  property_count: 1
  slug: favicon-zip-get-api-check-response
- name: GetApiFetchIconResponse
  property_count: 2
  slug: favicon-zip-get-api-fetch-icon-response
- name: GetApiGenerateResponse
  property_count: 1
  slug: favicon-zip-get-api-generate-response
- name: PostApiGenerateRequest
  property_count: 5
  slug: favicon-zip-post-api-generate-request
- name: PostApiGenerateResponse
  property_count: 4
  slug: favicon-zip-post-api-generate-response
jsonld:
- class_count: 5
  name: Favicon Zip Context
  property_count: 10
  slug: favicon-zip-context
layout: provider
modified: '2026-11-07'
name: favicon.zip
nav: Providers
network: true
overview: 'favicon.zip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Icons, Developer Tools, MCP Server, and PWA.


  The favicon.zip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: favicon.zip API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: favicon-zip-rules
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 12.6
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
  name: favicon.zip Domain Security
  slug: favicon-zip-domain-security
  summary_line: TLSv1.3 · DMARC
slug: favicon-zip
tags:
- Web Icons
- Developer Tools
- MCP Server
- PWA
website: https://favicon.zip/
---
