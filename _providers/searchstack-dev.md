---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Search Stack API provides REST endpoints for search, analytics, and data management as documented in the Reference page.
  name: Search Stack API
  slug: search-stack-api
- baseURL: https://api.searchstack.dev
  baseurl_source: declared
  description: 'Search Stack API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Search Stack API
  slug: searchstack-dev-api
artifact_total: 14
asyncapis:
- description: ''
  name: Searchstack Dev Webhooks
  slug: searchstack-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/searchstack-dev/capabilities/searchstack-dev-capability-edges.yml
  title: Search Stack Business Capability Map
  type: CapabilityMap
  url: capabilities/searchstack-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/searchstack-dev/plans/searchstack-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searchstack-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/rules/searchstack-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/searchstack-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/json-ld/searchstack-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searchstack-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/searchstack-dev/vocabulary/searchstack-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searchstack-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/asyncapi/searchstack-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/searchstack-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/data-model/searchstack-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searchstack-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/searchstack-dev/authentication/searchstack-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searchstack-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/lifecycle/searchstack-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/searchstack-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/searchstack-dev/conformance/searchstack-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searchstack-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searchstack-dev/llms/searchstack-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchstack-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/searchstack-dev/well-known/searchstack-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searchstack-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/searchstack-dev/hosts/searchstack-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searchstack-dev-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://searchstack.dev/lessons/sync-your-api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searchstack.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searchstack.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://searchstack.dev/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://searchstack.dev/reference
- group: auth
  href: https://artifacts.apis.io/searchstack-dev/security/searchstack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchstack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchstack.dev/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI or other machine‑readable contract found; attempts to fetch common spec URLs on api.searchstack.dev returned 404.
  evidence:
  - status: 404
    url: https://api.searchstack.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Search Stack provides a searchable data platform that lets users import JSON or CSV files, sync live feeds, and instantly query data via a powerful API. It offers full‑text search, faceted filtering, geo‑search, and multimodal capabilities including text, vector, image, and video. Plans are flat‑rate with no per‑search metering, and the service includes built‑in evaluation, reranking, and embedding models accessible through both REST endpoints and an MCP server for AI agents.
image: https://searchstack.dev/img/og-banner.png
json_schemas:
- name: GetAskLadderAccountAccountResponse
  property_count: 4
  slug: searchstack-dev-get-ask-ladder-account-account-response
- name: PostAskAccountListVersionRequest
  property_count: 15
  slug: searchstack-dev-post-ask-account-list-version-request
- name: PostAskAccountListVersionResponse
  property_count: 11
  slug: searchstack-dev-post-ask-account-list-version-response
- name: PostAskAccountListVersionStreamRequest
  property_count: 15
  slug: searchstack-dev-post-ask-account-list-version-stream-request
- name: PostAskAccountListVersionStreamResponse
  property_count: 4
  slug: searchstack-dev-post-ask-account-list-version-stream-response
- name: PostListRequest
  property_count: 4
  slug: searchstack-dev-post-list-request
jsonld:
- class_count: 29
  name: Searchstack Dev Context
  property_count: 52
  slug: searchstack-dev-context
layout: provider
modified: '2026-11-23'
name: Search Stack
nav: Providers
network: true
overview: 'Search Stack is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Data, and Platform.


  The Search Stack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Search Stack''s developer surface includes authentication, pricing, API reference, and 17 more developer resources.'
plans:
- name: Search Stack Plans Pricing
  plan_count: 4
  slug: searchstack-dev-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Search Stack API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: searchstack-dev-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Search Stack Authentication
  slug: searchstack-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Search Stack Domain Security
  slug: searchstack-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: searchstack-dev
tags:
- Search
- Data
- Platform
website: https://searchstack.dev/
---
