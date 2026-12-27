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
- description: Manitist API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Manitist API
  slug: manitist-io-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/manitist-io/rules/manitist-io-rules.yml
  title: ''
  type: Spectral
  url: rules/manitist-io-rules.yml
- group: design
  href: https://artifacts.apis.io/manitist-io/json-ld/manitist-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/manitist-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/manitist-io/vocabulary/manitist-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/manitist-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/manitist-io/data-model/manitist-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/manitist-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/manitist-io/conformance/manitist-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manitist-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/manitist-io/llms/manitist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manitist-io-llms.txt
- group: other
  href: https://artifacts.apis.io/manitist-io/hosts/manitist-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manitist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/manitist-io/vendors/manitist-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/manitist-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manitist.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/manitist-io/security/manitist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manitist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manitist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://manitist.api-docs.info/
- group: docs
  title: ''
  type: APIReference
  url: https://manitist.api-docs.info/
- group: company
  title: ''
  type: Blog
  url: https://www.manitist.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.manitist.io/developers
coverage:
  checked: '2026-12-23'
  detail: API reference pages are rendered HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://manitist.api-docs.info/gateway-api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Manitist is a payment orchestration platform serving Latin America, offering a unified REST API for pay‑ins and payouts across twelve markets. It supports local payment methods such as SPEI, PSE, and Nequi, provides hosted payment pages, webhooks, and a sandbox environment on request. The service includes risk and compliance features like AML/KYC checks, velocity controls, and AI scoring, backed by 24/7 support.
image: https://cdn.prod.website-files.com/6ae54ef82ebf2d3c4677d939/6aecf00ff138138fc3a698e1_manitist-og-share.jpg
json_schemas:
- name: GetApiV1PaymentsIdResponse
  property_count: 19
  slug: manitist-io-get-api-v1-payments-id-response
- name: PatchApiV1PaymentsIdResponse
  property_count: 1
  slug: manitist-io-patch-api-v1-payments-id-response
- name: PostApiV1PaymentsRequest
  property_count: 1
  slug: manitist-io-post-api-v1-payments-request
- name: PostApiV1PaymentsResponse
  property_count: 2
  slug: manitist-io-post-api-v1-payments-response
- name: PostHooksRequest
  property_count: 3
  slug: manitist-io-post-hooks-request
- name: PostV1PayInsRequest
  property_count: 5
  slug: manitist-io-post-v1-pay-ins-request
jsonld:
- class_count: 7
  name: Manitist Io Context
  property_count: 30
  slug: manitist-io-context
layout: provider
modified: '2026-12-23'
name: Manitist
nav: Providers
network: true
overview: 'Manitist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Latin America, Payment Orchestration, and Fintech.


  The Manitist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Manitist''s developer surface includes documentation, API reference, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Manitist API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: manitist-io-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Manitist Domain Security
  slug: manitist-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manitist-io
tags:
- Payments
- Latin America
- Payment Orchestration
- Fintech
website: https://www.manitist.io/
---
