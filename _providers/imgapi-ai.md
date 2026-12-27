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
    consent_identity: signal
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
    pagination_ratio: false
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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ImgAPI provides an AI-powered image generation service offering text‑to‑image, image‑to‑image, and model comparison capabilities.
  name: ImgAPI
  slug: imgapi
- description: 'ImgAPI API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: ImgAPI API
  slug: imgapi-ai-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/imgapi-ai/capabilities/imgapi-ai-capability-edges.yml
  title: ImgAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/imgapi-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/imgapi-ai/rules/imgapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/imgapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/imgapi-ai/json-ld/imgapi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imgapi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/imgapi-ai/vocabulary/imgapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imgapi-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imgapi-ai/data-model/imgapi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imgapi-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/imgapi-ai/conformance/imgapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgapi-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/imgapi-ai/hosts/imgapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgapi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgapi-ai/vendors/imgapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgapi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgapi.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://imgapi.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgapi.ai/privacy
- group: auth
  href: https://artifacts.apis.io/imgapi-ai/security/imgapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgapi.ai
- group: docs
  title: ''
  type: Documentation
  url: https://imgapi.ai/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://imgapi.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://imgapi.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://imgapi.ai/register
- group: commercial
  href: https://artifacts.apis.io/imgapi-ai/terms/imgapi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imgapi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imgapi-ai/privacy/imgapi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imgapi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imgapi-ai/eligibility/imgapi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imgapi-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imgapi-ai/ai-preferences/imgapi-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imgapi-ai-ai-preferences.yml
coverage:
  checked: '2026-10-29'
  detail: API documentation at https://imgapi.ai/api-docs is a JavaScript‑rendered HTML page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://imgapi.ai/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: ImgAPI provides an AI-powered image generation service offering text‑to‑image, image‑to‑image, and model comparison capabilities. Users can generate up to three free images daily and access a range of models including GPT, Gemini, Nano Banana, and Seedream. The platform supports paid usage per successful image, offers a pricing page, and supplies comprehensive API documentation for developers to integrate image generation into applications.
image: https://imgapi.ai/brand/png/imgapi-og-image-1200x630.png
json_schemas:
- name: GetApiImgapiCreditsLedgerResponse
  property_count: 6
  slug: imgapi-ai-get-api-imgapi-credits-ledger-response
- name: GetApiV1ImagesGenerationsResponse
  property_count: 2
  slug: imgapi-ai-get-api-v1-images-generations-response
- name: GetApiV1ImagesTasksIdDownloadResponse
  property_count: 1
  slug: imgapi-ai-get-api-v1-images-tasks-id-download-response
- name: GetApiV1ImagesTasksIdResponse
  property_count: 3
  slug: imgapi-ai-get-api-v1-images-tasks-id-response
- name: PostApiV1ImagesGenerationsRequest
  property_count: 6
  slug: imgapi-ai-post-api-v1-images-generations-request
jsonld:
- class_count: 5
  name: Imgapi Ai Context
  property_count: 16
  slug: imgapi-ai-context
layout: provider
modified: '2026-10-28'
name: ImgAPI
nav: Providers
network: true
overview: 'ImgAPI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Image to Image, and Model Comparison.


  The ImgAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ImgAPI''s developer surface includes documentation, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: ImgAPI API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: imgapi-ai-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 19.7
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 27.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imgapi-ai/imgapi-ai-2026-11-03T133711.png
security:
- kind: domain-security
  name: ImgAPI Domain Security
  slug: imgapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgapi-ai
tags:
- Artificial Intelligence
- Image Generation
- Image to Image
- Model Comparison
website: https://imgapi.ai
---
