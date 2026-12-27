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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Errand provides a Machine Control Protocol (MCP) for task automation.
  name: Errand API
  slug: errand-api
- description: 'Errand API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Errand API
  slug: errand-be-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/errand-be/rules/errand-be-rules.yml
  title: ''
  type: Spectral
  url: rules/errand-be-rules.yml
- group: design
  href: https://artifacts.apis.io/errand-be/json-ld/errand-be-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/errand-be-context.jsonld
- group: design
  href: https://artifacts.apis.io/errand-be/vocabulary/errand-be-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/errand-be-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/errand-be/data-model/errand-be-data-model.yml
  title: ''
  type: DataModel
  url: data-model/errand-be-data-model.yml
- group: design
  href: https://artifacts.apis.io/errand-be/conformance/errand-be-conformance.yml
  title: ''
  type: Conformance
  url: conformance/errand-be-conformance.yml
- group: agent
  href: https://artifacts.apis.io/errand-be/llms/errand-be-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/errand-be-llms.txt
- group: agent
  href: https://artifacts.apis.io/errand-be/well-known/errand-be-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/errand-be-well-known.yml
- group: other
  href: https://artifacts.apis.io/errand-be/hosts/errand-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/errand-be-hosts.yml
- group: other
  href: https://artifacts.apis.io/errand-be/vendors/errand-be-vendors.yml
  title: ''
  type: Vendors
  url: vendors/errand-be-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://errand.be/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://errand.be/privacy
- group: auth
  href: https://artifacts.apis.io/errand-be/security/errand-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/errand-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://errand.be/
- group: docs
  title: ''
  type: Documentation
  url: https://errand.be/docs
- group: docs
  title: ''
  type: APIReference
  url: https://errand.be/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://errand.be/docs#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@errand.be
coverage:
  checked: '2026-11-07'
  detail: Provider documentation at https://errand.be/docs contains no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://errand.be/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Errand provides a platform that dispatches nearby humans in Seoul to perform on‑site verification tasks such as store checks, photo evidence, and queue monitoring. It offers both MCP and REST interfaces with seven core operations, supports prepaid balances with spend caps, and includes detailed pricing, authentication, and lifecycle information. The service targets AI agents needing real‑world execution, delivering GPS‑ and time‑verified data back to callers.
image: https://errand.be/og.png?v=3
json_schemas:
- name: GetApiV1CapabilitiesResponse
  property_count: 6
  slug: errand-be-get-api-v1-capabilities-response
- name: GetApiV1CoverageResponse
  property_count: 4
  slug: errand-be-get-api-v1-coverage-response
- name: GetApiV1DispatchesIdResultResponse
  property_count: 5
  slug: errand-be-get-api-v1-dispatches-id-result-response
- name: PostApiV1DispatchesRequest
  property_count: 12
  slug: errand-be-post-api-v1-dispatches-request
- name: PostApiV1DispatchesResponse
  property_count: 7
  slug: errand-be-post-api-v1-dispatches-response
- name: PostApiV1QuoteResponse
  property_count: 5
  slug: errand-be-post-api-v1-quote-response
jsonld:
- class_count: 9
  name: Errand Be Context
  property_count: 32
  slug: errand-be-context
layout: provider
modified: '2026-11-07'
name: Errand
nav: Providers
network: true
overview: 'Errand is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Human-in-the-loop, MCP, and REST.


  The Errand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Errand''s developer surface includes documentation, API reference, pricing, support, and 13 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Errand API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: errand-be-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 25.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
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
  name: Errand Domain Security
  slug: errand-be-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: errand-be
tags:
- Company
- Artificial Intelligence
- Human-in-the-loop
- MCP
- REST
website: https://errand.be/
---
