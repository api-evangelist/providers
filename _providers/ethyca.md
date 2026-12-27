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
    agent_skills: documented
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
    operation_distinctiveness: mostly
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
  score: 17.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API reference for Ethyca's data privacy platform
  name: Ethyca API
  slug: ethyca-api
- description: Ethyca Overview API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Ethyca Overview API
  slug: consent-api
- description: Ethyca Overview API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Ethyca Overview API
  slug: data-mapping-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/ethyca/capabilities/ethyca-capability-edges.yml
  title: Ethyca Business Capability Map
  type: CapabilityMap
  url: capabilities/ethyca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ethyca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ethyca/rules/ethyca-rules.yml
  title: ''
  type: Spectral
  url: rules/ethyca-rules.yml
- group: design
  href: https://artifacts.apis.io/ethyca/json-ld/ethyca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ethyca-context.jsonld
- group: design
  href: https://artifacts.apis.io/ethyca/vocabulary/ethyca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ethyca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ethyca/data-model/ethyca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ethyca-data-model.yml
- group: design
  href: https://artifacts.apis.io/ethyca/conformance/ethyca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ethyca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ethyca/llms/ethyca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethyca-llms.txt
- group: auth
  href: https://artifacts.apis.io/ethyca/well-known/ethyca-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ethyca-support-security.txt
- group: agent
  href: https://artifacts.apis.io/ethyca/well-known/ethyca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ethyca-well-known.yml
- group: other
  href: https://artifacts.apis.io/ethyca/hosts/ethyca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ethyca-hosts.yml
- group: other
  href: https://artifacts.apis.io/ethyca/vendors/ethyca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ethyca-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ethyca.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ethyca.com/guides/terms-of-service-data-infrastructure
- group: auth
  title: ''
  type: Security
  url: https://www.ethyca.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ethyca.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ethyca.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://ethyca.com/docs/releases
- group: docs
  title: ''
  type: APIReference
  url: https://www.ethyca.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ethyca.com/open-source-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ethyca.com/
- group: auth
  href: https://artifacts.apis.io/ethyca/security/ethyca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethyca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ethyca.com/
coverage:
  checked: '2026-12-01'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://www.ethyca.com/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Ethyca provides a runtime AI and data governance platform that helps enterprises automate privacy compliance, consent orchestration, data subject requests, and policy enforcement at the point of data access. Their solutions include data inventory, automated DSR, and AI governance tools to ensure trustworthy AI deployment across cloud and on‑prem environments.
image: https://cdn.sanity.io/images/mh4fnehv/production/6600a06f58177452e3c34c3c8445463715c84421-5992x3910.jpg?rect=0,382,5992,3146&w=1200&h=630
json_schemas:
- name: GetApiV3PrivacyPreferencesCurrentResponse
  property_count: 3
  slug: ethyca-get-api-v3-privacy-preferences-current-response
- name: GetApiV3PrivacyPreferencesResponse
  property_count: 3
  slug: ethyca-get-api-v3-privacy-preferences-response
- name: PatchApiV1PlusDiscoveryMonitorMonitorconfigkeyResultsRequest
  property_count: 1
  slug: ethyca-patch-api-v1-plus-discovery-monitor-monitorconfigkey-results-request
- name: PatchApiV1PrivacyPreferencesRequest
  property_count: 2
  slug: ethyca-patch-api-v1-privacy-preferences-request
- name: PostApiV1PlusDiscoveryMonitorMonitorconfigkeyContentClassifi
  property_count: 4
  slug: ethyca-post-api-v1-plus-discovery-monitor-monitorconfigkey-content-classifi
- name: PostApiV1PlusDiscoveryMonitorMonitorconfigkeyContentClassifi2
  property_count: 2
  slug: ethyca-post-api-v1-plus-discovery-monitor-monitorconfigkey-content-classifi2
- name: PostApiV1PlusDiscoveryMonitorMonitorconfigkeyFieldSamplesReq
  property_count: 1
  slug: ethyca-post-api-v1-plus-discovery-monitor-monitorconfigkey-field-samples-req
- name: PostApiV1PlusDiscoveryMonitorMonitorconfigkeyPathRulesReques
  property_count: 4
  slug: ethyca-post-api-v1-plus-discovery-monitor-monitorconfigkey-path-rules-reques
- name: PostApiV3PrivacyPreferencesFilterStatsRequest
  property_count: 4
  slug: ethyca-post-api-v3-privacy-preferences-filter-stats-request
- name: PostApiV3PrivacyPreferencesRequest
  property_count: 3
  slug: ethyca-post-api-v3-privacy-preferences-request
- name: PostApiV3PrivacyPreferencesResponse
  property_count: 3
  slug: ethyca-post-api-v3-privacy-preferences-response
- name: PutApiV1PlusDiscoveryMonitorRequest
  property_count: 13
  slug: ethyca-put-api-v1-plus-discovery-monitor-request
jsonld:
- class_count: 19
  name: Ethyca Context
  property_count: 39
  slug: ethyca-context
layout: provider
modified: '2026-12-01'
name: Ethyca
nav: Providers
network: true
overview: 'Ethyca is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Overview API, and 2 more. Tagged areas include Company, Data Governance, Artificial Intelligence, Privacy, and Compliance.


  The Ethyca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ethyca''s developer surface includes changelog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Ethyca API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: ethyca-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 32.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.2
    discoverability: 82.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ethyca Domain Security
  slug: ethyca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ethyca
tags:
- Company
- Data Governance
- Artificial Intelligence
- Privacy
- Compliance
website: https://www.ethyca.com/
---
