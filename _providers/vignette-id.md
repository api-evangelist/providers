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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox-api.vignette.id
  baseurl_source: declared
  description: vignette-id API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: vignette-id API
  slug: vignette-id-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/vignette-id/rules/vignette-id-rules.yml
  title: ''
  type: Spectral
  url: rules/vignette-id-rules.yml
- group: design
  href: https://artifacts.apis.io/vignette-id/json-ld/vignette-id-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vignette-id-context.jsonld
- group: design
  href: https://artifacts.apis.io/vignette-id/vocabulary/vignette-id-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vignette-id-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vignette-id/data-model/vignette-id-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vignette-id-data-model.yml
- group: design
  href: https://artifacts.apis.io/vignette-id/conformance/vignette-id-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vignette-id-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vignette-id/llms/vignette-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vignette-id-llms.txt
- group: agent
  href: https://artifacts.apis.io/vignette-id/well-known/vignette-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vignette-id-well-known.yml
- group: other
  href: https://artifacts.apis.io/vignette-id/hosts/vignette-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vignette-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/vignette-id/vendors/vignette-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vignette-id-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vignette.id/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vignette.id/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://vignette.id/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eu-vignette
- group: docs
  title: ''
  type: Documentation
  url: https://api.vignette.id/docs
- group: auth
  href: https://artifacts.apis.io/vignette-id/security/vignette-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vignette-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vignette.id/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://vignette-api-main-e74ac77.zuplo.site/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'vignette-id is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://vignette.id/img/thumbnail.png
json_schemas:
- name: GetPublicExternalOrdersResponse
  property_count: 5
  slug: vignette-id-get-public-external-orders-response
- name: GetPublicProductsResponse
  property_count: 1
  slug: vignette-id-get-public-products-response
- name: PostPublicExternalOrdersRequest
  property_count: 2
  slug: vignette-id-post-public-external-orders-request
- name: PostPublicOrdersRequest
  property_count: 5
  slug: vignette-id-post-public-orders-request
- name: PostPublicOrdersValidateRequest
  property_count: 1
  slug: vignette-id-post-public-orders-validate-request
- name: PostPublicValidateVehicleRequest
  property_count: 1
  slug: vignette-id-post-public-validate-vehicle-request
jsonld:
- class_count: 8
  name: Vignette Id Context
  property_count: 10
  slug: vignette-id-context
layout: provider
modified: '2026-11-27'
name: vignette-id
nav: Providers
network: true
overview: 'vignette-id is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The vignette-id catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  vignette-id''s developer surface includes documentation and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: vignette-id API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: vignette-id-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vignette-id Domain Security
  slug: vignette-id-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vignette-id
tags:
- Company
website: https://vignette.id/
---
