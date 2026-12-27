---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- baseURL: https://platform.datingapi.io
  baseurl_source: declared
  description: Dating API API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Dating API API
  slug: datingapi-io-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/datingapi-io/plans/datingapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datingapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datingapi-io/rules/datingapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/datingapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/datingapi-io/json-ld/datingapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datingapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/datingapi-io/vocabulary/datingapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datingapi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datingapi-io/data-model/datingapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datingapi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/datingapi-io/conformance/datingapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datingapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datingapi-io/llms/datingapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datingapi-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/datingapi-io/well-known/datingapi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datingapi-io-security.txt
- group: auth
  href: https://artifacts.apis.io/datingapi-io/well-known/datingapi-io-datingapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datingapi-io-datingapi-security.txt
- group: agent
  href: https://artifacts.apis.io/datingapi-io/well-known/datingapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datingapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/datingapi-io/hosts/datingapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datingapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/datingapi-io/vendors/datingapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datingapi-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.datingapi.io/trust
- group: auth
  title: ''
  type: Security
  url: https://www.datingapi.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datingapi.io/trust/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datingapi.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.datingapi.io/developers
- group: auth
  href: https://artifacts.apis.io/datingapi-io/security/datingapi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datingapi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datingapi-io/security/datingapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datingapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datingapi.io/
coverage:
  checked: '2026-12-23'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.datingapi.io/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Dating API is a white‑label dating platform and app backend that powers established dating applications. It offers a REST API for managing members, photos, discovery, likes, matches, messages, ID checks and billing, with sandbox keys for testing. The service connects apps to a shared network of real members and includes trust‑and‑safety features, age assurance, and industry data insights.
image: https://www.datingapi.io/og/page-home.png
json_schemas:
- name: PostV1MeReactionsIdResponse
  property_count: 1
  slug: datingapi-io-post-v1-me-reactions-id-response
- name: PostV1MeSearchDeckRequest
  property_count: 3
  slug: datingapi-io-post-v1-me-search-deck-request
- name: PostV1MeSearchDeckResponse
  property_count: 1
  slug: datingapi-io-post-v1-me-search-deck-response
- name: PutV1MeLikesIdRequest
  property_count: 1
  slug: datingapi-io-put-v1-me-likes-id-request
- name: PutV1MeLikesIdResponse
  property_count: 3
  slug: datingapi-io-put-v1-me-likes-id-response
jsonld:
- class_count: 5
  name: Datingapi Io Context
  property_count: 7
  slug: datingapi-io-context
layout: provider
modified: '2026-12-23'
name: Dating API
nav: Providers
network: true
overview: 'Dating API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dating, White Label, Backend, and Matchmaking.


  The Dating API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dating API''s developer surface includes pricing and 19 more developer resources.'
plans:
- name: Dating API Plans Pricing
  plan_count: 3
  slug: datingapi-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Dating API API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: datingapi-io-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dating API Domain Security
  slug: datingapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dating API Vulnerability Disclosure
  slug: datingapi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: datingapi-io
tags:
- Dating
- White Label
- Backend
- Matchmaking
website: https://datingapi.io/
---
