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
- description: 'SourceMedium API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SourceMedium API
  slug: sourcemedium-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/sourcemedium-com/rules/sourcemedium-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sourcemedium-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sourcemedium-com/json-ld/sourcemedium-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sourcemedium-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sourcemedium-com/vocabulary/sourcemedium-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sourcemedium-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sourcemedium-com/data-model/sourcemedium-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sourcemedium-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sourcemedium-com/changelog/sourcemedium-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sourcemedium-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/sourcemedium-com/conformance/sourcemedium-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcemedium-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sourcemedium-com/llms/sourcemedium-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcemedium-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sourcemedium-com/a2a/sourcemedium-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sourcemedium-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/sourcemedium-com/hosts/sourcemedium-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sourcemedium-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sourcemedium-com/vendors/sourcemedium-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sourcemedium-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sourcemedium-com/security/sourcemedium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcemedium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcemedium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sourcemedium.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sourcemedium.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sourcemedium.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcemedium.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sourcemedium.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcemedium.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcemedium.com/legal/privacy-policy/
coverage:
  checked: '2026-11-25'
  detail: Documentation is present but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://docs.sourcemedium.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SourceMedium provides a unified data foundation that connects commerce data to AI, reports, and applications. It maintains the connections, models, and definitions underneath, enabling businesses to put their data to work in analytics, AI agents, and custom applications. The platform offers rapid deployment, typically within two weeks, and supports integration across various data sources to create a trusted, single source of truth for dashboards and AI-driven insights.
image: https://sourcemedium.com/open-graph/index.png
json_schemas:
- name: GetV1ExportsDataExportResultExportidResponse
  property_count: 2
  slug: sourcemedium-com-get-v1-exports-data-export-result-exportid-response
jsonld:
- class_count: 1
  name: Sourcemedium Com Context
  property_count: 2
  slug: sourcemedium-com-context
layout: provider
modified: '2026-11-25'
name: SourceMedium
nav: Providers
network: true
overview: 'SourceMedium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Artificial Intelligence, Integration, Analytics, and Platform.


  The SourceMedium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SourceMedium''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 13 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SourceMedium API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sourcemedium-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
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
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SourceMedium Domain Security
  slug: sourcemedium-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sourcemedium-com
tags:
- Data
- Artificial Intelligence
- Integration
- Analytics
- Platform
- Company
website: https://sourcemedium.com/
---
