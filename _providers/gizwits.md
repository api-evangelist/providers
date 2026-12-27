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
api_count: 2
apis:
- description: IoT development platform API (no public machine-readable contract discovered)
  name: Gizwits API
  slug: gizwits-api-2
- baseURL: https://api.gizwits.com
  baseurl_source: declared
  description: Gizwits API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Gizwits API
  slug: gizwits-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/gizwits/capabilities/gizwits-capability-edges.yml
  title: Gizwits Business Capability Map
  type: CapabilityMap
  url: capabilities/gizwits-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gizwits/rules/gizwits-rules.yml
  title: ''
  type: Spectral
  url: rules/gizwits-rules.yml
- group: design
  href: https://artifacts.apis.io/gizwits/json-ld/gizwits-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gizwits-context.jsonld
- group: design
  href: https://artifacts.apis.io/gizwits/vocabulary/gizwits-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gizwits-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gizwits/data-model/gizwits-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gizwits-data-model.yml
- group: design
  href: https://artifacts.apis.io/gizwits/conformance/gizwits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gizwits-conformance.yml
- group: other
  href: https://artifacts.apis.io/gizwits/hosts/gizwits-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gizwits-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gizwits.com/zh-cn/quickstart/LearnAboutGizwitsIn5Minutes.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gizwits.com/
- group: auth
  href: https://artifacts.apis.io/gizwits/security/gizwits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gizwits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iot.gizwits.com
coverage:
  checked: '2026-12-02'
  detail: Documentation is provided as HTML pages without a public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.gizwits.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gizwits provides an IoT development platform that enables manufacturers and developers to quickly connect devices to the cloud, manage device data, and build smart applications. Their services include device provisioning, data collection, OTA updates, and integration with major cloud providers. The platform offers SDKs for multiple hardware and software environments, a visual development console, and analytics tools to help businesses accelerate IoT product development and deployment.
json_schemas:
- name: GetAppMessagesResponse
  property_count: 11
  slug: gizwits-get-app-messages-response
- name: GetAppRulesResponse
  property_count: 11
  slug: gizwits-get-app-rules-response
- name: GetAppSceneResponse
  property_count: 16
  slug: gizwits-get-app-scene-response
- name: GetAppSharingResponse
  property_count: 19
  slug: gizwits-get-app-sharing-response
- name: PostAppSharingRequest
  property_count: 7
  slug: gizwits-post-app-sharing-request
- name: PutAppUsersRequest
  property_count: 13
  slug: gizwits-put-app-users-request
jsonld:
- class_count: 53
  name: Gizwits Context
  property_count: 89
  slug: gizwits-context
layout: provider
modified: '2026-12-02'
name: Gizwits
nav: Providers
network: true
overview: 'Gizwits is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Platform, Device Management, and Cloud.


  The Gizwits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gizwits'' developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Gizwits API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: gizwits-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 19.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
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
screenshot: https://apis.io/screenshots/gizwits/gizwits-2026-12-08T212433.png
security:
- kind: domain-security
  name: Gizwits Domain Security
  slug: gizwits-domain-security
  summary_line: TLSv1.2 · HSTS
slug: gizwits
tags:
- Company
- IoT
- Platform
- Device Management
- Cloud
website: https://iot.gizwits.com
---
