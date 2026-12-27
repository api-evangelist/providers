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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for FarmBot providing access to robot data and control operations.
  name: FarmBot GraphQL API
  slug: farmbot-graphql-api
- baseURL: https://my.farm.bot
  baseurl_source: declared
  description: Farmbot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Farmbot API
  slug: farmbot-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/farmbot/rules/farmbot-rules.yml
  title: ''
  type: Spectral
  url: rules/farmbot-rules.yml
- group: design
  href: https://artifacts.apis.io/farmbot/json-ld/farmbot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farmbot-context.jsonld
- group: design
  href: https://artifacts.apis.io/farmbot/vocabulary/farmbot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmbot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/farmbot/data-model/farmbot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farmbot-data-model.yml
- group: design
  href: https://artifacts.apis.io/farmbot/conformance/farmbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmbot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farmbot/llms/farmbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmbot-llms.txt
- group: agent
  href: https://artifacts.apis.io/farmbot/well-known/farmbot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farmbot-well-known.yml
- group: other
  href: https://artifacts.apis.io/farmbot/hosts/farmbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmbot-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmbot/vendors/farmbot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmbot-vendors.yml
- group: build
  href: https://artifacts.apis.io/farmbot/packages/farmbot-packages.yml
  title: ''
  type: SDKs
  url: packages/farmbot-packages.yml
- group: build
  href: https://artifacts.apis.io/farmbot/packages/farmbot-packages.yml
  title: ''
  type: Packages
  url: packages/farmbot-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://farm.bot/blogs/news
- group: auth
  href: https://artifacts.apis.io/farmbot/security/farmbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farm.bot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.farm.bot
created: '2026-12-01'
description: FarmBot is an open-source CNC farming robot platform that enables automated planting, watering, and monitoring of crops. It provides a web-based interface, API, and hardware kits for hobbyists, educators, and researchers to build and operate precision agriculture solutions. The company offers hardware kits, software tools, and community support to empower sustainable farming practices.
image: https://farm.bot/cdn/shop/files/DSC00260_2400x_87666fa7-02d0-41eb-9a12-0cc5938f39be_1349x630.jpg?v=1600237043
json_schemas:
- name: GetApiDeviceResponse
  property_count: 23
  slug: farmbot-get-api-device-response
- name: GetApiGlobalConfigResponse
  property_count: 9
  slug: farmbot-get-api-global-config-response
- name: GetApiLogsResponse
  property_count: 14
  slug: farmbot-get-api-logs-response
- name: GetApiPinBindingsIdResponse
  property_count: 8
  slug: farmbot-get-api-pin-bindings-id-response
- name: GetApiPlantTemplatesResponse
  property_count: 11
  slug: farmbot-get-api-plant-templates-response
- name: PostApiLogsResponse
  property_count: 14
  slug: farmbot-post-api-logs-response
jsonld:
- class_count: 90
  name: Farmbot Context
  property_count: 110
  slug: farmbot-context
layout: provider
modified: '2026-12-01'
name: Farmbot
nav: Providers
network: true
overview: 'Farmbot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Open Source, Robotics, Automation, and Community.


  The Farmbot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Farmbot''s developer surface includes documentation and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Farmbot API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: farmbot-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
  name: Farmbot Domain Security
  slug: farmbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farmbot
tags:
- Agriculture
- Open Source
- Robotics
- Automation
- Community
website: https://farm.bot
---
