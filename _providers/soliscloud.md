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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.soliscloud.com:13333
  baseurl_source: declared
  description: 'Ginlong Technologies Co., Ltd. API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Ginlong Technologies Co., Ltd. API
  slug: soliscloud-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/soliscloud/rules/soliscloud-rules.yml
  title: ''
  type: Spectral
  url: rules/soliscloud-rules.yml
- group: design
  href: https://artifacts.apis.io/soliscloud/json-ld/soliscloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soliscloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/soliscloud/vocabulary/soliscloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soliscloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soliscloud/data-model/soliscloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soliscloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/soliscloud/changelog/soliscloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soliscloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/soliscloud/authentication/soliscloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soliscloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/soliscloud/conformance/soliscloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soliscloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/soliscloud/hosts/soliscloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soliscloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/soliscloud/packages/soliscloud-packages.yml
  title: ''
  type: SDKs
  url: packages/soliscloud-packages.yml
- group: build
  href: https://artifacts.apis.io/soliscloud/packages/soliscloud-packages.yml
  title: ''
  type: Packages
  url: packages/soliscloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.soliscloud.com/guide/terms
- group: operate
  title: ''
  type: Support
  url: https://support.soliscloud.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.soliscloud.com/guide/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.soliscloud.com/guide/quick-start.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.soliscloud.com/
- group: auth
  href: https://artifacts.apis.io/soliscloud/security/soliscloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soliscloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soliscloud.com/
created: '2026-11-16'
description: Ginlong Technologies Co., Ltd., operating under the SolisCloud brand, provides solar monitoring and management solutions. Their platform offers real‑time data visualization, device management, and analytics for photovoltaic installations. The website presents login‑required access to documentation and user accounts, indicating a commercial SaaS offering for solar asset owners and installers.
json_schemas:
- name: PostApiAccessDataEpmdetailResponse
  property_count: 19
  slug: soliscloud-post-api-access-data-epmdetail-response
- name: PostApiAccessDataEpmlistResponse
  property_count: 14
  slug: soliscloud-post-api-access-data-epmlist-response
- name: PostApiAccessDataInverterlistResponse
  property_count: 23
  slug: soliscloud-post-api-access-data-inverterlist-response
- name: PostV1ApiAlarmlistResponse
  property_count: 11
  slug: soliscloud-post-v1-api-alarmlist-response
- name: PostV1ApiEpmDayResponse
  property_count: 15
  slug: soliscloud-post-v1-api-epm-day-response
- name: PostV1ApiEpmdetailResponse
  property_count: 19
  slug: soliscloud-post-v1-api-epmdetail-response
- name: PostV1ApiInverterlistResponse
  property_count: 11
  slug: soliscloud-post-v1-api-inverterlist-response
- name: PostV1ApiStationallResponse
  property_count: 8
  slug: soliscloud-post-v1-api-stationall-response
- name: PostV1ApiStationmonthenergylistResponse
  property_count: 10
  slug: soliscloud-post-v1-api-stationmonthenergylist-response
- name: PostV1ApiStationyearenergylistResponse
  property_count: 10
  slug: soliscloud-post-v1-api-stationyearenergylist-response
jsonld:
- class_count: 38
  name: Soliscloud Context
  property_count: 82
  slug: soliscloud-context
layout: provider
modified: '2026-11-16'
name: Ginlong Technologies Co., Ltd.
nav: Providers
network: true
overview: 'Ginlong Technologies Co., Ltd. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Monitoring, Software-as-a-Service, and Renewable Energy.


  The Ginlong Technologies Co., Ltd. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ginlong Technologies Co., Ltd.''s developer surface includes changelog, authentication, support, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ginlong Technologies Co., Ltd. API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: soliscloud-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 13.2
      score: 9.5
      weight: 0.15
    base: 25.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 24.7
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ginlong Technologies Co., Ltd. Authentication
  slug: soliscloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ginlong Technologies Co., Ltd. Domain Security
  slug: soliscloud-domain-security
  summary_line: TLSv1.2 · DMARC
slug: soliscloud
tags:
- Company
- Solar
- Monitoring
- Software-as-a-Service
- Renewable Energy
website: https://soliscloud.com/
---
