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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Wan 2.7 image and video generation, providing endpoints for creating generations, retrieving generations, listing models, and account information.
  name: Wan 2.7 API
  slug: wan-27-api
- baseURL: https://wan2-7.io
  baseurl_source: declared
  description: Wan 2.7 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Wan 2.7 API
  slug: wan2-7-io-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/wan2-7-io/plans/wan2-7-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wan2-7-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/rules/wan2-7-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wan2-7-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/json-ld/wan2-7-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wan2-7-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/wan2-7-io/vocabulary/wan2-7-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wan2-7-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/data-model/wan2-7-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wan2-7-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/conventions/wan2-7-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wan2-7-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/conventions/wan2-7-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wan2-7-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wan2-7-io/authentication/wan2-7-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wan2-7-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/errors/wan2-7-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wan2-7-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wan2-7-io/conformance/wan2-7-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wan2-7-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/wan2-7-io/hosts/wan2-7-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wan2-7-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wan2-7-io/vendors/wan2-7-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wan2-7-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://wan2-7.io/auth/register
- group: auth
  href: https://artifacts.apis.io/wan2-7-io/security/wan2-7-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wan2-7-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wan2-7.io/
- group: docs
  title: ''
  type: Documentation
  url: https://wan2-7.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://wan2-7.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://wan2-7.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wan2-7.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wan2-7.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://wan2-7.io/contact/
created: '2026-12-24'
description: Wan27 MCP — AI Image and Video Generation provides an AI‑native video and image creation suite that lets users generate, edit, and enhance multimedia content directly in the browser. The platform offers tools such as free AI image generation, video generation without sign‑up, background removal, image editing, and a range of AI models for stylization, motion consistency, and audio integration. It targets creators, marketers, and developers looking for quick, high‑quality visual assets, with a free tier and paid plans for higher resolution and commercial use.
image: https://wan2-7.io/og.jpg?v=3
json_schemas:
- name: GetApiOpenV1GenerationsIdExampleResponse
  property_count: 10
  slug: wan2-7-io-get-api-open-v1-generations-id-example-response
- name: GetApiOpenV1ModelsResponse
  property_count: 1
  slug: wan2-7-io-get-api-open-v1-models-response
- name: GetApiOpenV1ModelsResponse2
  property_count: 1
  slug: wan2-7-io-get-api-open-v1-models-response2
- name: PostApiOpenV1GenerationsRequest
  property_count: 5
  slug: wan2-7-io-post-api-open-v1-generations-request
- name: PostApiOpenV1GenerationsRequest2
  property_count: 8
  slug: wan2-7-io-post-api-open-v1-generations-request2
- name: PostApiOpenV1GenerationsResponse2
  property_count: 9
  slug: wan2-7-io-post-api-open-v1-generations-response2
jsonld:
- class_count: 9
  name: Wan2 7 Io Context
  property_count: 19
  slug: wan2-7-io-context
layout: provider
modified: '2026-12-24'
name: Wan 2.7
nav: Providers
network: true
overview: 'Wan 2.7 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Generation, Video Generation, and Multimedia.


  The Wan 2.7 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wan 2.7''s developer surface includes authentication, signup flow, documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Wan 2.7 Plans Pricing
  plan_count: 3
  slug: wan2-7-io-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wan 2.7 API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: wan2-7-io-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wan 2.7 Authentication
  slug: wan2-7-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wan 2.7 Domain Security
  slug: wan2-7-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wan2-7-io
tags:
- Company
- Artificial Intelligence
- Image Generation
- Video Generation
- Multimedia
- Creative Tools
website: https://wan2-7.io/
---
