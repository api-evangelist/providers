---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Findip provides AI‑powered semantic and vector patent search via a RESTful API as documented.
  name: Findip API
  slug: findip-api
- description: 'Findip API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Findip API
  slug: findip-ai-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/findip-ai/capabilities/findip-ai-capability-edges.yml
  title: Findip Business Capability Map
  type: CapabilityMap
  url: capabilities/findip-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/findip-ai/plans/findip-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findip-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findip-ai/rules/findip-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/findip-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/findip-ai/json-ld/findip-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findip-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/findip-ai/vocabulary/findip-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findip-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/findip-ai/data-model/findip-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findip-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/findip-ai/conformance/findip-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findip-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findip-ai/well-known/findip-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findip-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/findip-ai/hosts/findip-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findip-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findip.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findip.ai/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://findip.ai/ko/blog
- group: auth
  href: https://artifacts.apis.io/findip-ai/security/findip-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findip-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findip.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://findip.ai/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://findip.ai/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://findip.ai/en/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://findip.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://findip.ai/en/signup
- group: start
  title: ''
  type: Login
  url: https://findip.ai/en/login
- group: operate
  title: ''
  type: Contact
  url: https://findip.ai/en/contact
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://findip.ai/en/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Findip provides AI‑powered semantic and vector patent search across major jurisdictions including US, China, Japan, Korea, EPO, and PCT. It supports multilingual queries and offers a free tier. The platform also includes an MCP server for Claude, ChatGPT, Gemini, and Copilot, enabling developers to integrate patent search into AI applications.
image: https://findip.ai/en/opengraph-image
json_schemas:
- name: PostApiV1SearchSemanticAnalyticsRequest
  property_count: 8
  slug: findip-ai-post-api-v1-search-semantic-analytics-request
- name: PostApiV1SearchSemanticRequest
  property_count: 5
  slug: findip-ai-post-api-v1-search-semantic-request
jsonld:
- class_count: 2
  name: Findip Ai Context
  property_count: 12
  slug: findip-ai-context
layout: provider
modified: '2026-11-08'
name: Findip
nav: Providers
network: true
overview: 'Findip is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Patent Search, Semantic Search, Multilingual, and Free Tier.


  The Findip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Findip''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Findip Plans Pricing
  plan_count: 7
  slug: findip-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Findip API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: findip-ai-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 34.5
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
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findip Domain Security
  slug: findip-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: findip-ai
tags:
- Artificial Intelligence
- Patent Search
- Semantic Search
- Multilingual
- Free Tier
website: https://findip.ai/
---
