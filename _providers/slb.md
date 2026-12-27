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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://csi.slb.com
  baseurl_source: declared
  description: 'SLB API as documented publicly: 53 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: SLB API
  slug: slb-api
artifact_total: 13
asyncapis:
- description: ''
  name: Slb Webhooks
  slug: slb-webhooks
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developer.delfi.slb.com/
- group: design
  href: https://artifacts.apis.io/slb/rules/slb-rules.yml
  title: ''
  type: Spectral
  url: rules/slb-rules.yml
- group: design
  href: https://artifacts.apis.io/slb/json-ld/slb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slb-context.jsonld
- group: design
  href: https://artifacts.apis.io/slb/vocabulary/slb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slb/asyncapi/slb-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/slb-webhooks.yml
- group: design
  href: https://artifacts.apis.io/slb/data-model/slb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slb-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slb/changelog/slb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slb-changelog.yml
- group: auth
  href: https://artifacts.apis.io/slb/security/slb-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slb/authentication/slb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slb-authentication.yml
- group: operate
  href: https://artifacts.apis.io/slb/lifecycle/slb-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/slb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slb/lifecycle/slb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/slb/conformance/slb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slb/llms/slb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slb-llms.txt
- group: other
  href: https://artifacts.apis.io/slb/a2a/slb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/slb-a2a.yml
- group: auth
  href: https://artifacts.apis.io/slb/well-known/slb-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slb-www-security.txt
- group: auth
  href: https://artifacts.apis.io/slb/well-known/slb-engage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slb-engage-security.txt
- group: auth
  href: https://artifacts.apis.io/slb/well-known/slb-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slb-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/slb/well-known/slb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slb-well-known.yml
- group: other
  href: https://artifacts.apis.io/slb/hosts/slb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slb-hosts.yml
- group: other
  href: https://artifacts.apis.io/slb/vendors/slb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slb-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digital.slb.com/
- group: start
  title: ''
  type: Login
  url: https://www.slb.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.delfi.slb.com
- group: auth
  href: https://artifacts.apis.io/slb/security/slb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slb/security/slb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.slb.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.slb.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.slb.com/guides
- group: operate
  title: ''
  type: Support
  url: https://developer.slb.com/guides/cloud-apis/references/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.software.slb.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slb.com/privacy.aspx
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://developer.slb.com/mcp
  - status: 200
    url: https://developer.slb.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: SLB is a global leader in oilfield services and digital solutions, offering a comprehensive suite of APIs for drilling, well planning, data integration, and advanced analytics. Through its developer portal, SLB provides access to the DrillPlan, FDPlan, Ocean, and other platforms, enabling customers to embed simulation engines, retrieve subsurface data, and automate workflows across the energy lifecycle. The documentation includes guides, quickstarts, and reference specifications to help developers integrate SLB’s services into their applications efficiently.
json_schemas:
- name: GetDataspacesDataspaceidInfoResponse
  property_count: 5
  slug: slb-get-dataspaces-dataspaceid-info-response
- name: PostApiStorageV2QueryRecordsBatchResponse
  property_count: 3
  slug: slb-post-api-storage-v2-query-records-batch-response
- name: PostCardsQueryRequest
  property_count: 3
  slug: slb-post-cards-query-request
- name: PostManifestsBuildRequest
  property_count: 5
  slug: slb-post-manifests-build-request
- name: PutDataspacesDataspaceidResourcesArraysRequest
  property_count: 4
  slug: slb-put-dataspaces-dataspaceid-resources-arrays-request
- name: PutDataspacesDataspaceidResourcesRequest
  property_count: 5
  slug: slb-put-dataspaces-dataspaceid-resources-request
jsonld:
- class_count: 27
  name: Slb Context
  property_count: 55
  slug: slb-context
layout: provider
modified: '2026-11-09'
name: SLB
nav: Providers
network: true
overview: 'SLB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oilfield Services, and Engineering.


  The SLB catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SLB''s developer surface includes documentation, changelog, authentication, API reference, getting-started guide, support, and 25 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SLB API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: slb-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    base: 42.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 53.5
    discoverability: 71.4
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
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
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SLB Authentication
  slug: slb-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SLB Domain Security
  slug: slb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SLB Vulnerability Disclosure
  slug: slb-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slb
tags:
- Energy
- Oilfield Services
- Engineering
website: https://developer.slb.com/
---
