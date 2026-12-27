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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides price index data for cloud GPUs
  name: GPU Economy API
  slug: gpu-economy-api
- description: 'GPU Economy API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GPU Economy API
  slug: gpueconomy-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/gpueconomy-com/rules/gpueconomy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gpueconomy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gpueconomy-com/json-ld/gpueconomy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpueconomy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpueconomy-com/vocabulary/gpueconomy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpueconomy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gpueconomy-com/data-model/gpueconomy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpueconomy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gpueconomy-com/changelog/gpueconomy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gpueconomy-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gpueconomy-com/conformance/gpueconomy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpueconomy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpueconomy-com/llms/gpueconomy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpueconomy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gpueconomy-com/hosts/gpueconomy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpueconomy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpueconomy-com/vendors/gpueconomy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpueconomy-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpueconomy.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gpueconomy.com/changelog
- group: auth
  href: https://artifacts.apis.io/gpueconomy-com/security/gpueconomy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpueconomy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpueconomy.com/
coverage:
  checked: '2026-11-10'
  detail: Provider only offers downloadable JSON datasets and HTML pages, no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://gpueconomy.com/price-index
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GPU Economy aggregates cloud and retail GPU pricing data, providing up-to-date hourly rates for a wide range of NVIDIA, AMD, and Intel GPUs across major cloud providers and retail outlets. The site normalizes prices to USD per GPU‑hour, links each figure to its source, and offers downloadable JSON datasets for analysis. Updated daily, it serves developers, researchers, and cost‑optimisation teams seeking transparent GPU cost information.
image: https://gpueconomy.com/og.png
json_schemas:
- name: GetMcpResponse
  property_count: 4
  slug: gpueconomy-com-get-mcp-response
jsonld:
- class_count: 1
  name: Gpueconomy Com Context
  property_count: 4
  slug: gpueconomy-com-context
layout: provider
modified: '2026-11-10'
name: GPU Economy
nav: Providers
network: true
overview: 'GPU Economy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GPU, Cloud, Pricing, Data, and Open Data.


  The GPU Economy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GPU Economy''s developer surface includes changelog and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: GPU Economy API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: gpueconomy-com-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 17.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 16.6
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpueconomy-com/gpueconomy-com-2026-12-08T213032.png
security:
- kind: domain-security
  name: GPU Economy Domain Security
  slug: gpueconomy-com-domain-security
  summary_line: TLSv1.3
slug: gpueconomy-com
tags:
- GPU
- Cloud
- Pricing
- Data
- Open Data
website: https://gpueconomy.com/
---
