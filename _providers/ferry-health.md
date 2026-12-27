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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ferry.health
  baseurl_source: declared
  description: Ferry Health API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Ferry Health API
  slug: ferry-health-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/ferry-health/rules/ferry-health-rules.yml
  title: ''
  type: Spectral
  url: rules/ferry-health-rules.yml
- group: design
  href: https://artifacts.apis.io/ferry-health/json-ld/ferry-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ferry-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/ferry-health/vocabulary/ferry-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ferry-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ferry-health/data-model/ferry-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ferry-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/ferry-health/conformance/ferry-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ferry-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ferry-health/well-known/ferry-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ferry-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/ferry-health/hosts/ferry-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ferry-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/ferry-health/vendors/ferry-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ferry-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ferry.health/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ferry.health/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://ferry.health/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ferry.health/
- group: auth
  href: https://artifacts.apis.io/ferry-health/security/ferry-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferry-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ferry.health
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.ferry.health/openapi.json
  - status: 401
    url: https://api.ferry.health/mcp
  - status: 200
    url: https://ferry.health
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Ferry Health provides an AI-powered concierge service that helps patients navigate healthcare options, schedule appointments, and understand medical information. Leveraging advanced natural language processing, the platform offers personalized guidance, integrates with provider systems, and aims to simplify the complex healthcare journey for users across the United States. The service is designed for both consumers and healthcare organizations seeking to improve patient engagement and outcomes.
image: https://framerusercontent.com/images/vVIpn6Fpr4X7DLzFYyeewnnLJc.png
json_schemas:
- name: GetV1AppointmentTasksResponse
  property_count: 2
  slug: ferry-health-get-v1-appointment-tasks-response
- name: GetV1AppointmentTasksStringCommentsResponse
  property_count: 1
  slug: ferry-health-get-v1-appointment-tasks-string-comments-response
- name: GetV1AppointmentTasksStringResponse
  property_count: 11
  slug: ferry-health-get-v1-appointment-tasks-string-response
- name: PostV1AppointmentTasksCreateRequest
  property_count: 7
  slug: ferry-health-post-v1-appointment-tasks-create-request
- name: PostV1AppointmentTasksSearchRequest
  property_count: 2
  slug: ferry-health-post-v1-appointment-tasks-search-request
- name: PostV1AppointmentTasksSearchResponse
  property_count: 2
  slug: ferry-health-post-v1-appointment-tasks-search-response
jsonld:
- class_count: 10
  name: Ferry Health Context
  property_count: 25
  slug: ferry-health-context
layout: provider
modified: '2026-12-16'
name: Ferry Health
nav: Providers
network: true
overview: 'Ferry Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Concierge, Patient Engagement, and Navigation.


  The Ferry Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ferry Health''s developer surface includes documentation and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Ferry Health API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 1
  slug: ferry-health-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 12.1
      score: 16.5
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ferry Health Domain Security
  slug: ferry-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ferry-health
tags:
- Healthcare
- Artificial Intelligence
- Concierge
- Patient Engagement
- Navigation
- Company
website: https://ferry.health
---
