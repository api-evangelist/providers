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
    operation_distinctiveness: mostly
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for entity enrichment, schema management, and record retrieval.
  name: Entity Enricher API
  slug: entity-enricher-api
- description: 'Entity Enricher API as documented publicly: 54 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Entity Enricher API
  slug: entityenricher-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/entityenricher-ai/capabilities/entityenricher-ai-capability-edges.yml
  title: Entity Enricher Business Capability Map
  type: CapabilityMap
  url: capabilities/entityenricher-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/entityenricher-ai/plans/entityenricher-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entityenricher-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entityenricher-ai/rules/entityenricher-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/entityenricher-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/entityenricher-ai/json-ld/entityenricher-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entityenricher-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/entityenricher-ai/vocabulary/entityenricher-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entityenricher-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/entityenricher-ai/data-model/entityenricher-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entityenricher-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/entityenricher-ai/changelog/entityenricher-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/entityenricher-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/entityenricher-ai/authentication/entityenricher-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entityenricher-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/entityenricher-ai/conformance/entityenricher-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entityenricher-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entityenricher-ai/llms/entityenricher-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entityenricher-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/entityenricher-ai/well-known/entityenricher-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entityenricher-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/entityenricher-ai/hosts/entityenricher-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entityenricher-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/entityenricher-ai/vendors/entityenricher-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entityenricher-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/entityenricher-ai/security/entityenricher-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entityenricher-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entityenricher.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://entityenricher.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://entityenricher.ai/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://entityenricher.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entityenricher.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entityenricher.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://entityenricher.ai/changelog
- group: start
  title: ''
  type: Login
  url: https://entityenricher.ai/login
coverage:
  checked: '2026-11-07'
  detail: API reference page is a JavaScript-rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://entityenricher.ai/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Entity Enricher provides an AI-powered platform that transforms unstructured documents, PDFs, images, and other data sources into clean, relational databases. It offers schema generation, enrichment workflows, and integration tools for developers and enterprises to automate data normalization and entity resolution.
image: https://entityenricher.ai/og/default-v2.png
json_schemas:
- name: GetLlmStreamIdResponse
  property_count: 2
  slug: entityenricher-ai-get-llm-stream-id-response
- name: PostApiBatchStartRequest
  property_count: 5
  slug: entityenricher-ai-post-api-batch-start-request
- name: PostApiSingleEnrichStreamRequest
  property_count: 4
  slug: entityenricher-ai-post-api-single-enrich-stream-request
- name: PostApiTunnelConfirmRequest
  property_count: 2
  slug: entityenricher-ai-post-api-tunnel-confirm-request
- name: PostApiTunnelPollResponse
  property_count: 4
  slug: entityenricher-ai-post-api-tunnel-poll-response
- name: PostApiTunnelResponse
  property_count: 3
  slug: entityenricher-ai-post-api-tunnel-response
jsonld:
- class_count: 19
  name: Entityenricher Ai Context
  property_count: 24
  slug: entityenricher-ai-context
layout: provider
modified: '2026-11-06'
name: Entity Enricher
nav: Providers
network: true
overview: 'Entity Enricher is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Enrichment, Platform, Automation, and Database.


  The Entity Enricher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Entity Enricher''s developer surface includes changelog, authentication, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: Entity Enricher Plans Pricing
  plan_count: 3
  slug: entityenricher-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Entity Enricher API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: entityenricher-ai-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 37.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Entity Enricher Authentication
  slug: entityenricher-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Entity Enricher Domain Security
  slug: entityenricher-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: entityenricher-ai
tags:
- Artificial Intelligence
- Data Enrichment
- Platform
- Automation
- Database
website: https://entityenricher.ai/
---
