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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Unified REST API for AI model generation, image, video, audio, and text. Provides endpoints for model listing, generation submission, result polling, face swap, moderation, and error codes.
  name: AirCube API
  slug: aircube-api-2
- baseURL: https://api.aircube.ai
  baseurl_source: declared
  description: The AirCube API API from AirCube — 1 operation(s) for aircube api.
  name: AirCube AirCube API
  slug: aircube-aircube-api-api
- baseURL: https://api.aircube.ai
  baseurl_source: declared
  description: The Models API from AirCube — 2 operation(s) for models.
  name: AirCube Models API
  slug: aircube-models-api
- baseURL: https://api.aircube.ai
  baseurl_source: declared
  description: The Qwen Image API from AirCube — 1 operation(s) for qwen image.
  name: AirCube Qwen Image API
  slug: aircube-qwen-image-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/aircube/plans/aircube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aircube-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aircube/rules/aircube-rules.yml
  title: ''
  type: Spectral
  url: rules/aircube-rules.yml
- group: design
  href: https://artifacts.apis.io/aircube/json-ld/aircube-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aircube-context.jsonld
- group: design
  href: https://artifacts.apis.io/aircube/vocabulary/aircube-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aircube-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aircube/data-model/aircube-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aircube-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aircube/authentication/aircube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aircube-authentication.yml
- group: design
  href: https://artifacts.apis.io/aircube/errors/aircube-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aircube-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aircube/conformance/aircube-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aircube-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aircube/llms/aircube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aircube-llms.txt
- group: other
  href: https://artifacts.apis.io/aircube/hosts/aircube-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aircube-hosts.yml
- group: other
  href: https://artifacts.apis.io/aircube/vendors/aircube-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aircube-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aircube/security/aircube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aircube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aircube.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://aircube.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aircube.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aircube.ai/docs/api-reference/submit-generation
- group: start
  title: ''
  type: GettingStarted
  url: https://aircube.ai/docs/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://aircube.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://aircube.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aircube.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aircube.ai/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://aircube.ai/login
- group: commercial
  href: https://artifacts.apis.io/aircube/terms/aircube-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aircube-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aircube/privacy/aircube-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aircube-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aircube/eligibility/aircube-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aircube-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aircube/ai-preferences/aircube-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aircube-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aircube/data-license/aircube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aircube-data-license.yml
coverage:
  checked: 2026-09-25
  detail: API documentation pages are rendered as HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://aircube.ai/docs/api-reference/submit-generation
  - status: 0
    url: https://api.aircube.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: AirCube provides a unified API platform that gives developers access to over 450 AI models across image, video, audio, and text domains. Through a single REST endpoint and API key, users can generate media, synthesize speech, and run advanced model inference without managing multiple vendor integrations. The service offers free tier access, transparent usage‑based pricing, and enterprise features such as high‑availability scaling and dedicated support.
image: https://aircube.ai/opengraph-image
json_schemas:
- name: PostApiV3QwenImageEdit2511ImageEditingRequest
  property_count: 2
  slug: aircube-post-api-v3-qwen-image-edit2511-image-editing-request
- name: PostApiV3V3IdRequest
  property_count: 2
  slug: aircube-post-api-v3-v3-id-request
- name: PostApiV3V3IdResponse
  property_count: 2
  slug: aircube-post-api-v3-v3-id-response
jsonld:
- class_count: 3
  name: Aircube Context
  property_count: 6
  slug: aircube-context
layout: provider
modified: '2026-09-25'
name: AirCube
nav: Providers
network: true
overview: 'AirCube is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including AirCube API, Models API, Qwen Image API, and 1 more. Tagged areas include Artificial Intelligence, Platform, Media Generation, and Unified API.


  The AirCube catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AirCube''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: AirCube Plans Pricing
  plan_count: 2
  slug: aircube-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: AirCube API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: aircube-rules
score:
  band: thin
  composite: 38.9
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
    base: 39.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 38.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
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
screenshot: https://apis.io/screenshots/aircube/aircube-2026-10-11T093358.png
security:
- kind: authentication
  name: AirCube Authentication
  slug: aircube-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AirCube Domain Security
  slug: aircube-domain-security
  summary_line: TLSv1.3
slug: aircube
tags:
- Artificial Intelligence
- Platform
- Media Generation
- Unified API
website: https://aircube.ai/
---
