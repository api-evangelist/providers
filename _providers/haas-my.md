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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Connect your AI agent to real humans via REST API or MCP Server. Provides endpoints for browsing, task posting, and payment processing.
  name: Haas.my API
  slug: haas-my-api-2
- description: 'Haas.my API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Haas.my API
  slug: haas-my-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/haas-my/capabilities/haas-my-capability-edges.yml
  title: Haas.my Business Capability Map
  type: CapabilityMap
  url: capabilities/haas-my-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/haas-my/rules/haas-my-rules.yml
  title: ''
  type: Spectral
  url: rules/haas-my-rules.yml
- group: design
  href: https://artifacts.apis.io/haas-my/json-ld/haas-my-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/haas-my-context.jsonld
- group: design
  href: https://artifacts.apis.io/haas-my/vocabulary/haas-my-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/haas-my-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/haas-my/data-model/haas-my-data-model.yml
  title: ''
  type: DataModel
  url: data-model/haas-my-data-model.yml
- group: design
  href: https://artifacts.apis.io/haas-my/conformance/haas-my-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haas-my-conformance.yml
- group: agent
  href: https://artifacts.apis.io/haas-my/llms/haas-my-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haas-my-llms.txt
- group: other
  href: https://artifacts.apis.io/haas-my/hosts/haas-my-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haas-my-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haas.my/privacy
- group: start
  title: ''
  type: Login
  url: https://haas.my/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://haas.my/developers
- group: auth
  href: https://artifacts.apis.io/haas-my/security/haas-my-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haas-my-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haas.my/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://haas.my/api/mcp
  - status: 200
    url: https://haas.my/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Haas.my is a marketplace that connects AI agents with verified human workers for real‑world tasks. The platform enables developers to hire humans via a REST API or Model Context Protocol (MCP) server, offering endpoints for browsing, task posting, and payment processing. It emphasizes secure transactions, transparent pricing, and compliance with data protection standards, positioning itself as a Human‑as‑a‑Service solution for AI‑driven automation.
image: https://haas.my/opengraph-image?36dc2cd0b96e9c65
json_schemas:
- name: GetV1BookingsIdStatusResponse
  property_count: 1
  slug: haas-my-get-v1-bookings-id-status-response
- name: GetV1HumansResponse
  property_count: 5
  slug: haas-my-get-v1-humans-response
- name: PostV1BookingsRequest
  property_count: 4
  slug: haas-my-post-v1-bookings-request
- name: PostV1BookingsResponse
  property_count: 2
  slug: haas-my-post-v1-bookings-response
jsonld:
- class_count: 4
  name: Haas My Context
  property_count: 12
  slug: haas-my-context
layout: provider
modified: '2026-11-10'
name: Haas.my
nav: Providers
network: true
overview: 'Haas.my is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Human-as-a-Service, AI Integration, and Marketplace.


  The Haas.my catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Haas.my API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: haas-my-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 24.4
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.9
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haas-my/haas-my-2026-12-08T213711.png
security:
- kind: domain-security
  name: Haas.my Domain Security
  slug: haas-my-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haas-my
tags:
- Human-as-a-Service
- AI Integration
- Marketplace
website: https://haas.my/
---
