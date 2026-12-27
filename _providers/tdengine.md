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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'TDengine API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: TDengine API
  slug: tdengine-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/tdengine/rules/tdengine-rules.yml
  title: ''
  type: Spectral
  url: rules/tdengine-rules.yml
- group: design
  href: https://artifacts.apis.io/tdengine/json-ld/tdengine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tdengine-context.jsonld
- group: design
  href: https://artifacts.apis.io/tdengine/vocabulary/tdengine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tdengine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tdengine/data-model/tdengine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tdengine-data-model.yml
- group: design
  href: https://artifacts.apis.io/tdengine/conformance/tdengine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tdengine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tdengine/llms/tdengine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tdengine-llms.txt
- group: other
  href: https://artifacts.apis.io/tdengine/hosts/tdengine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tdengine-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://tdengine.com/security/
- group: build
  title: ''
  type: SDKs
  url: https://tdengine.com/client-libraries/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tdengine.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tdengine.com/media/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tdengine.com/reference/connector/go/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tdengine.com/quick-start/
- group: auth
  href: https://artifacts.apis.io/tdengine/security/tdengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tdengine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tdengine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tdengine.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tdengine.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://tdengine.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tdengine.com/contact/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://docs.tdengine.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: TDengine provides an AI-native industrial data platform that unifies data ingestion, storage, analytics, modeling, visualization, and AI applications. It offers a high-performance time-series database (TSDB) and an industrial data management platform (IDMP) for IoT, connected vehicles, industrial IoT, finance, and IT operations. The platform includes free tier options, cloud and on‑premise deployments, extensive documentation, and integrations with major industrial systems.
image: https://eujqw4hwudm.exactdn.com/wp-content/uploads/TDengine-free-forever-feature-image.jpg
json_schemas:
- name: GetPingResponse
  property_count: 2
  slug: tdengine-get-ping-response
- name: GetRecordSqlResponse
  property_count: 7
  slug: tdengine-get-record-sql-response
- name: GetRecordStmtResponse
  property_count: 7
  slug: tdengine-get-record-stmt-response
- name: GetResponse
  property_count: 4
  slug: tdengine-get-response
- name: PostInputJsonV1Rule1Request
  property_count: 3
  slug: tdengine-post-input-json-v1-rule1-request
- name: PostRestSqlDbVgidResponse
  property_count: 2
  slug: tdengine-post-rest-sql-db-vgid-response
jsonld:
- class_count: 17
  name: Tdengine Context
  property_count: 17
  slug: tdengine-context
layout: provider
modified: '2026-11-15'
name: TDengine
nav: Providers
network: true
overview: 'TDengine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Series Database, Industrial IoT, AI Platform, and Open Source.


  The TDengine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TDengine''s developer surface includes API reference, getting-started guide, documentation, pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: TDengine API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: tdengine-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TDengine Domain Security
  slug: tdengine-domain-security
  summary_line: TLSv1.2 · DMARC
slug: tdengine
tags:
- Company
- Time Series Database
- Industrial IoT
- AI Platform
- Open Source
website: https://tdengine.com/
---
