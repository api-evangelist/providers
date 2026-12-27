---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LeapMemory platform providing memory services.
  name: LeapMemory API
  slug: leapmemory-api
- description: 'LeapMemory Api API: 105 operations.'
  name: LeapMemory Api API
  slug: leapmemory-api-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/leapmemory-com/capabilities/leapmemory-com-capability-edges.yml
  title: LeapMemory Business Capability Map
  type: CapabilityMap
  url: capabilities/leapmemory-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/leapmemory-com/plans/leapmemory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leapmemory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leapmemory-com/rules/leapmemory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leapmemory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leapmemory-com/json-ld/leapmemory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leapmemory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leapmemory-com/vocabulary/leapmemory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leapmemory-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leapmemory-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leapmemory-com/data-model/leapmemory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leapmemory-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leapmemory-com/authentication/leapmemory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leapmemory-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/leapmemory-com/errors/leapmemory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leapmemory-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leapmemory-com/conformance/leapmemory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leapmemory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leapmemory-com/llms/leapmemory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leapmemory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/leapmemory-com/well-known/leapmemory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leapmemory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leapmemory-com/hosts/leapmemory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leapmemory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leapmemory-com/vendors/leapmemory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leapmemory-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://leapmemory.com/developers
- group: auth
  href: https://artifacts.apis.io/leapmemory-com/security/leapmemory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapmemory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leapmemory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://leapmemory.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://leapmemory.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://leapmemory.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://leapmemory.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leapmemory.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leapmemory.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://leapmemory.com/support
created: '2026-11-15'
description: LeapMemory provides AI memory services that allow large language models to retain and recall user-specific data across sessions. Their platform offers a persistent memory graph, isolation of user data, and multilingual support, enabling developers to integrate long-term contextual awareness into AI applications. Based in Tallinn, Estonia, LeapMemory targets developers and organizations seeking to enhance AI interactions with reliable, private memory storage.
image: https://leapmemory.com/og.png
json_schemas:
- name: Body_oauth_consent_oauth_consent_post
  property_count: 8
  slug: leapmemory-com-body-oauth-consent-oauth-consent-post
- name: Body_oauth_token_oauth_token_post
  property_count: 7
  slug: leapmemory-com-body-oauth-token-oauth-token-post
- name: DocumentRequest
  property_count: 6
  slug: leapmemory-com-document-request
- name: GetV1UsageResponse
  property_count: 4
  slug: leapmemory-com-get-v1-usage-response
- name: PatchTenantsIdRequest
  property_count: 4
  slug: leapmemory-com-patch-tenants-id-request
- name: PostRulesRequest
  property_count: 3
  slug: leapmemory-com-post-rules-request
- name: PostV1TenantsResponse
  property_count: 4
  slug: leapmemory-com-post-v1-tenants-response
- name: PostV1TenantsTenantidRulesRequest
  property_count: 3
  slug: leapmemory-com-post-v1-tenants-tenantid-rules-request
- name: PostV1TenantsTenantidTurnsRequest
  property_count: 8
  slug: leapmemory-com-post-v1-tenants-tenantid-turns-request
- name: RecallRequest
  property_count: 6
  slug: leapmemory-com-recall-request
- name: TurnRequest
  property_count: 8
  slug: leapmemory-com-turn-request
- name: UpdateTenantRequest
  property_count: 4
  slug: leapmemory-com-update-tenant-request
jsonld:
- class_count: 38
  name: Leapmemory Com Context
  property_count: 68
  slug: leapmemory-com-context
layout: provider
modified: '2026-11-15'
name: LeapMemory
nav: Providers
network: true
overview: 'LeapMemory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Artificial Intelligence, Memory, Platform, Developer Tools, and Tallinn.


  The LeapMemory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeapMemory''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 18 more developer resources.'
plans:
- name: LeapMemory Plans Pricing
  plan_count: 4
  slug: leapmemory-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: LeapMemory API Rules
  rule_count: 37
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 7
  slug: leapmemory-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 41.7
    developer_ergonomics: 59.8
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 41.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leapmemory-com/leapmemory-com-2026-12-08T224212.png
security:
- kind: authentication
  name: LeapMemory Authentication
  slug: leapmemory-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LeapMemory Domain Security
  slug: leapmemory-com-domain-security
  summary_line: TLSv1.3
slug: leapmemory-com
tags:
- Artificial Intelligence
- Memory
- Platform
- Developer Tools
- Tallinn
website: https://leapmemory.com/
---
