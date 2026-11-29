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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://cdn.pixeldojo.ai
  baseurl_source: declared
  description: 'Pixel Dojo API as documented publicly: 22 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Pixel Dojo API
  slug: pixeldojo-ai-api
artifact_total: 11
common:
- group: docs
  title: ''
  type: Documentation
  url: https://pixeldojo.ai/guides
- group: commercial
  href: https://artifacts.apis.io/pixeldojo-ai/plans/pixeldojo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixeldojo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/rules/pixeldojo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pixeldojo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/json-ld/pixeldojo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixeldojo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/vocabulary/pixeldojo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixeldojo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/data-model/pixeldojo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixeldojo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixeldojo-ai/conformance/pixeldojo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixeldojo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/llms/pixeldojo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixeldojo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixeldojo-ai/well-known/pixeldojo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixeldojo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixeldojo-ai/hosts/pixeldojo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixeldojo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixeldojo-ai/vendors/pixeldojo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixeldojo-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pixeldojo.ai/trust
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@pixeldojo/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://pixeldojo.ai/news
- group: start
  title: ''
  type: Login
  url: https://pixeldojo.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://pixeldojo.ai/changelog
- group: auth
  href: https://artifacts.apis.io/pixeldojo-ai/security/pixeldojo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixeldojo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixeldojo.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://pixeldojo.ai/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://pixeldojo.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixeldojo.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixeldojo.ai/privacy/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were discoverable at the API host despite probing known endpoints.
  evidence:
  - status: 0
    url: https://api.pixeldojo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pixel Dojo is an AI-powered creative platform that offers image and video generation across 140+ models. Users can create visuals by describing prompts, with tools for editing, face swapping, and video production. The service provides subscription plans starting at $10/month, supports a community gallery, and integrates with various AI models like Flux, Ideogram, and Qwen. It targets creators, marketers, and developers looking to automate content creation.
image: https://pixeldojo.ai/images/pixeldojo-share-card.jpg
json_schemas:
- name: GetApiV1JobsJobidResponse
  property_count: 5
  slug: pixeldojo-ai-get-api-v1-jobs-jobid-response
- name: GetApiV1ModelsApiidSchemaResponse
  property_count: 4
  slug: pixeldojo-ai-get-api-v1-models-apiid-schema-response
- name: PostApiV1ModelsApiidRunRequest
  property_count: 3
  slug: pixeldojo-ai-post-api-v1-models-apiid-run-request
- name: PostApiV1ModelsApiidRunResponse
  property_count: 5
  slug: pixeldojo-ai-post-api-v1-models-apiid-run-response
- name: PostApiV1ModelsResponse
  property_count: 4
  slug: pixeldojo-ai-post-api-v1-models-response
- name: PostApiV1UploadResponse
  property_count: 2
  slug: pixeldojo-ai-post-api-v1-upload-response
jsonld:
- class_count: 20
  name: Pixeldojo Ai Context
  property_count: 34
  slug: pixeldojo-ai-context
layout: provider
modified: '2026-11-21'
name: Pixel Dojo
nav: Providers
network: true
overview: 'Pixel Dojo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Creative Platform, and Subscription.


  The Pixel Dojo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixel Dojo''s developer surface includes documentation, changelog, API reference, pricing, and 18 more developer resources.'
plans:
- name: Pixel Dojo Plans Pricing
  plan_count: 4
  slug: pixeldojo-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pixel Dojo API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: pixeldojo-ai-rules
score:
  band: developing
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 17.9
      score: 21.8
      weight: 0.15
    base: 38.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.8
    discoverability: 85.7
    operational_transparency: 14.3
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pixel Dojo Domain Security
  slug: pixeldojo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pixeldojo-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Creative Platform
- Subscription
website: https://pixeldojo.ai/
---
