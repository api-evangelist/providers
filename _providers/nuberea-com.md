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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: nuberea-com Agentic Access
  operation_count: 1
  slug: nuberea-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.nuberea.com/v1
  baseurl_source: declared
  description: Send messages and receive streamed AI responses.
  name: nuberea-com Chat API
  slug: nuberea-com-chat-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/nuberea-com/capabilities/nuberea-com-capability-edges.yml
  title: nuberea-com Business Capability Map
  type: CapabilityMap
  url: capabilities/nuberea-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuberea-com/agentic-access/nuberea-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuberea-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nuberea-com/plans/nuberea-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuberea-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nuberea-com/rules/nuberea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nuberea-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nuberea-com/json-ld/nuberea-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nuberea-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nuberea-com/vocabulary/nuberea-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuberea-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nuberea-com/data-model/nuberea-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuberea-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nuberea-com/errors/nuberea-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuberea-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuberea-com/conformance/nuberea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuberea-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/nuberea-com/hosts/nuberea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuberea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuberea-com/vendors/nuberea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuberea-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://nuberea.com/support/
- group: docs
  title: ''
  type: Documentation
  url: https://nuberea.com/docs/
- group: auth
  href: https://artifacts.apis.io/nuberea-com/authentication/nuberea-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuberea-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nuberea-com/security/nuberea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuberea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuberea.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuberea.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuberea.com/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://nuberea.com/plans/
created: '2026-11-19'
description: NuBerea is an AI‑powered Bible study platform that provides answers sourced from named Bible editions and reference texts, citing the exact sources used. It aims to make deep theological study accessible, encouraging careful Scripture‑centered inquiry while leveraging modern technology to help believers explore, question, and grow in understanding of God’s Word. The service includes chat, articles, learning resources, and various plans for individuals and groups.
image: https://nuberea.com/android-chrome-512x512.png
json_schemas:
- name: ChatRequest
  property_count: 7
  slug: nuberea-com-chat-request
jsonld:
- class_count: 2
  name: Nuberea Com Context
  property_count: 10
  slug: nuberea-com-context
layout: provider
modified: '2026-11-19'
name: nuberea-com
nav: Providers
network: true
overview: 'nuberea-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Chat API. Tagged areas include Artificial Intelligence, Bible, Study, Theology, and Platform.


  The nuberea-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nuberea-com''s developer surface includes support, documentation, authentication, pricing, and 15 more developer resources.'
plans:
- name: nuberea-com Plans Pricing
  plan_count: 2
  slug: nuberea-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: nuberea-com API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: nuberea-com-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: nuberea-com Authentication
  slug: nuberea-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: nuberea-com Domain Security
  slug: nuberea-com-domain-security
  summary_line: TLSv1.3
slug: nuberea-com
tags:
- Artificial Intelligence
- Bible
- Study
- Theology
- Platform
- Company
website: https://nuberea.com/
---
