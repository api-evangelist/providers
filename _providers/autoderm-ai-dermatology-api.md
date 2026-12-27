---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Autoderm – AI Dermatology API Agentic Access
  operation_count: 17
  slug: autoderm-ai-dermatology-api-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.autoderm.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The device API from Autoderm – AI Dermatology API — 1 operation(s) for device.
  name: Autoderm – AI Dermatology API Device API
  phrasing_intents:
  - id: get_label_v1_label_get
    intent: Get the medical device label
    question: Where can I read the medical device label for my device?
  phrasing_ops: 1
  slug: autoderm-ai-dermatology-api-device-api
- baseURL: https://api.autoderm.ai
  baseurl_source: declared
  description: The inference API from Autoderm – AI Dermatology API — 5 operation(s) for inference.
  name: Autoderm – AI Dermatology API Inference API
  phrasing_intents:
  - id: infer_genitals_v1_v1_infer_genitals_v1_post
    intent: Detect genitalia in an image
    question: Does this image contain genitalia?
  - id: infer_age_v1_v1_infer_age_v1_post
    intent: Predict the age in an image
    question: How old is the person in this photo?
  - id: infer_diseases_v1_v1_infer_diseases_v1_post
    intent: Detect the top skin diseases in an image
    question: What skin diseases does this image show?
  - id: get_disease_catalog_v1_v1_infer_diseases_v1_diseases_get
    intent: List the skin disease catalog
    question: Which skin diseases can the model predict?
  - id: infer_skin_tone_v1_v1_infer_skin_tone_v1_post
    intent: Predict Fitzpatrick skin type
    question: What Fitzpatrick skin type does this image show?
  phrasing_ops: 5
  slug: autoderm-ai-dermatology-api-inference-api
- baseURL: https://api.autoderm.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The system API from Autoderm – AI Dermatology API — 6 operation(s) for system.
  name: Autoderm – AI Dermatology API System API
  phrasing_intents:
  - id: get_health_healthz_get
    intent: Check the API health with a GET request
    question: Is the Autoderm API up right now?
  - id: get_health_healthz_head
    intent: Check the API health with a HEAD request
    question: Can I check the API health with a HEAD request?
  - id: get_health_health_get
    intent: Check the plain API health status
    question: Is the Autoderm service running at the plain /health path?
  - id: get_health_health_head
    intent: Check API availability with a HEAD request
    question: Can I run a HEAD request to check if the API is reachable?
  - id: get_version_version_get
    intent: Get the global app name and version
    question: What is the global app name and version of the service?
  - id: get_health_v1_system_healthz_get
    intent: Check the v1 system health with a GET request
    question: Is the v1 system health endpoint responding?
  - id: get_health_v1_system_healthz_head
    intent: Check the v1 system health with a HEAD request
    question: Can I check the v1 system health with a HEAD request?
  - id: get_health_v1_system_health_get
    intent: Check the v1 system health status
    question: Is the service running according to the /v1/system/health path?
  phrasing_ops: 10
  slug: autoderm-ai-dermatology-api-system-api
- baseURL: https://api.autoderm.ai
  baseurl_source: declared
  description: The utils API from Autoderm – AI Dermatology API — 1 operation(s) for utils.
  name: Autoderm – AI Dermatology API Utils API
  phrasing_intents:
  - id: detect_blur_v1_utils_detect_blur_post
    intent: Detect whether an image is blurry
    question: Is this photo too blurry for dermatology analysis?
  phrasing_ops: 1
  slug: autoderm-ai-dermatology-api-utils-api
artifact_total: 41
collections:
- collection_type: open
  name: Autoderm Device API
  slug: open-autoderm-ai-dermatology-api-device-api
- collection_type: open
  name: Autoderm Inference API
  slug: open-autoderm-ai-dermatology-api-inference-api
- collection_type: open
  name: Autoderm System API
  slug: open-autoderm-ai-dermatology-api-system-api
- collection_type: open
  name: Autoderm Utils API
  slug: open-autoderm-ai-dermatology-api-utils-api
common:
- group: other
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/capabilities/autoderm-ai-dermatology-api-capability-edges.yml
  title: Autoderm – AI Dermatology API Business Capability Map
  type: CapabilityMap
  url: capabilities/autoderm-ai-dermatology-api-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://autoderm.ai/feed/
- group: agent
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/mcp/autoderm-ai-dermatology-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/autoderm-ai-dermatology-api-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://autoderm.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.autoderm.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.autoderm.ai/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.autoderm.ai/en/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.autoderm.ai/en/getting-started/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.autoderm.ai/en/support/support-contact
- group: company
  title: ''
  type: Blog
  url: https://autoderm.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autodermai
- group: commercial
  title: ''
  type: Pricing
  url: https://autoderm.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.autoderm.ai/en/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.autoderm.ai/en/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoderm.ai/terms-of-service-autoderm/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoderm.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://autoderm.ai/regulatory/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.autoderm.ai/en/support/api-versioning
- group: design
  title: ''
  type: Versioning
  url: https://docs.autoderm.ai/en/support/api-versioning
- group: auth
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/authentication/autoderm-ai-dermatology-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoderm-ai-dermatology-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/conventions/autoderm-ai-dermatology-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoderm-ai-dermatology-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/errors/autoderm-ai-dermatology-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoderm-ai-dermatology-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/lifecycle/autoderm-ai-dermatology-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autoderm-ai-dermatology-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/conformance/autoderm-ai-dermatology-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoderm-ai-dermatology-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/data-model/autoderm-ai-dermatology-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoderm-ai-dermatology-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/rate-limits/autoderm-ai-dermatology-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autoderm-ai-dermatology-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/plans/autoderm-ai-dermatology-api-plans.yml
  title: ''
  type: Plans
  url: plans/autoderm-ai-dermatology-api-plans.yml
- group: build
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/packages/autoderm-ai-dermatology-api-packages.yml
  title: ''
  type: Packages
  url: packages/autoderm-ai-dermatology-api-packages.yml
- group: build
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/packages/autoderm-ai-dermatology-api-packages.yml
  title: ''
  type: SDKs
  url: packages/autoderm-ai-dermatology-api-packages.yml
- group: build
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: docs
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: other
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/overlays/autoderm-ai-dermatology-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autoderm-ai-dermatology-api-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/llms/autoderm-ai-dermatology-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoderm-ai-dermatology-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/agentic-access/autoderm-ai-dermatology-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autoderm-ai-dermatology-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/security/autoderm-ai-dermatology-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoderm-ai-dermatology-api-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/terms/autoderm-ai-dermatology-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoderm-ai-dermatology-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/privacy/autoderm-ai-dermatology-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoderm-ai-dermatology-api-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/deprecation/autoderm-ai-dermatology-api-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/autoderm-ai-dermatology-api-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/compliance/autoderm-ai-dermatology-api-compliance.yml
  title: ''
  type: Attestations
  url: compliance/autoderm-ai-dermatology-api-compliance.yml
- group: other
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/eligibility/autoderm-ai-dermatology-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoderm-ai-dermatology-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/ai-preferences/autoderm-ai-dermatology-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autoderm-ai-dermatology-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/autoderm-ai-dermatology-api/data-license/autoderm-ai-dermatology-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autoderm-ai-dermatology-api-data-license.yml
created: '2026-08-07'
description: Autoderm is a white-label REST API for AI-assisted analysis of dermatological images, operated as a regulated medical device. A client POSTs a single skin photograph as multipart/form-data and receives the top five most probable conditions, each with a confidence score between 0 and 1, an ICD-10 code and an English name; a companion static catalog maps every ICD-10 code to localized and layman's names plus read-more links in seven languages. Alongside disease detection the API exposes Fitzpatrick skin-type classification, a blur/image-quality screen, a genitalia content-safety classifier, an age estimator, and — unusually — the regulatory device label itself as a live anonymous endpoint. Autoderm is CE-marked under EU MDD 93/42/EEC as a legacy Class I device, is transitioning to MDR Class IIa under EU MDR 2017/745, and holds FDA Breakthrough Device Designation. It is sold into telemedicine, pharmacy, and digital health platforms as a decision-support and triage tool, and is
  explicitly not intended as a means of diagnosis.
examples:
- key_count: 1
  name: Autoderm – AI Dermatology API Get Disease Catalog 401
  slug: autoderm-ai-dermatology-api-get-disease-catalog-401
- key_count: 1
  name: Autoderm – AI Dermatology API Get Health 200
  slug: autoderm-ai-dermatology-api-get-health-200
- key_count: 11
  name: Autoderm – AI Dermatology API Get Label 200
  slug: autoderm-ai-dermatology-api-get-label-200
- key_count: 2
  name: Autoderm – AI Dermatology API Get Version 200
  slug: autoderm-ai-dermatology-api-get-version-200
finops:
- has_sources: true
  method: derived
  name: Autoderm – AI Dermatology API Finops
  primary_unit: detections
  service_category: ''
  slug: autoderm-ai-dermatology-api-finops
  template: false
image: https://autoderm.ai/wp-content/uploads/2026/05/autoderm-logo.svg
json_schemas:
- name: AgeModelResponse
  property_count: 1
  slug: autoderm-ai-dermatology-api-AgeModelResponse
- name: Body_detect_blur_v1_utils_detect_blur_post
  property_count: 1
  slug: autoderm-ai-dermatology-api-Body_detect_blur_v1_utils_detect_blur_post
- name: Body_infer_age_v1_v1_infer_age_v1_post
  property_count: 1
  slug: autoderm-ai-dermatology-api-Body_infer_age_v1_v1_infer_age_v1_post
- name: Body_infer_diseases_v1_v1_infer_diseases_v1_post
  property_count: 1
  slug: autoderm-ai-dermatology-api-Body_infer_diseases_v1_v1_infer_diseases_v1_post
- name: Body_infer_genitals_v1_v1_infer_genitals_v1_post
  property_count: 1
  slug: autoderm-ai-dermatology-api-Body_infer_genitals_v1_v1_infer_genitals_v1_post
- name: Body_infer_skin_tone_v1_v1_infer_skin_tone_v1_post
  property_count: 1
  slug: autoderm-ai-dermatology-api-Body_infer_skin_tone_v1_v1_infer_skin_tone_v1_post
- name: BooleanAnalysis
  property_count: 2
  slug: autoderm-ai-dermatology-api-BooleanAnalysis
- name: DetectBlurResponse
  property_count: 2
  slug: autoderm-ai-dermatology-api-DetectBlurResponse
- name: DiseaseCatalogEntry
  property_count: 9
  slug: autoderm-ai-dermatology-api-DiseaseCatalogEntry
- name: DiseaseCatalogLocalizedEntry
  property_count: 3
  slug: autoderm-ai-dermatology-api-DiseaseCatalogLocalizedEntry
- name: DiseaseCategory
  property_count: 0
  slug: autoderm-ai-dermatology-api-DiseaseCategory
- name: DiseaseModelResponse
  property_count: 2
  slug: autoderm-ai-dermatology-api-DiseaseModelResponse
- name: DiseasePrediction
  property_count: 4
  slug: autoderm-ai-dermatology-api-DiseasePrediction
- name: HTTPValidationError
  property_count: 1
  slug: autoderm-ai-dermatology-api-HTTPValidationError
- name: MedicalDeviceLabel
  property_count: 11
  slug: autoderm-ai-dermatology-api-MedicalDeviceLabel
- name: SkinToneModelResponse
  property_count: 2
  slug: autoderm-ai-dermatology-api-SkinToneModelResponse
- name: ValidationError
  property_count: 5
  slug: autoderm-ai-dermatology-api-ValidationError
- name: Version
  property_count: 2
  slug: autoderm-ai-dermatology-api-Version
layout: provider
modified: '2026-10-06'
name: Autoderm – AI Dermatology API
nav: Providers
network: true
overview: 'Autoderm – AI Dermatology API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Device API, Inference API, System API, and 1 more. Tagged areas include Dermatology API, AI Dermatology, Medical Imaging, Telehealth, and Skin Analysis.


  The Autoderm – AI Dermatology API catalog on APIs.io includes 1 Spectral governance ruleset.


  Autoderm – AI Dermatology API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Autoderm – AI Dermatology API Plans
  plan_count: 3
  slug: autoderm-ai-dermatology-api-plans
- name: Autoderm – AI Dermatology API Price Estimates
  plan_count: 0
  slug: autoderm-ai-dermatology-api-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: Autoderm – AI Dermatology API Rate Limits
  slug: autoderm-ai-dermatology-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Autoderm – AI Dermatology API API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: autoderm-ai-dermatology-api-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.54
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 63.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autoderm-ai-dermatology-api/autoderm-ai-dermatology-api-2026-08-17T080622.png
security:
- kind: authentication
  name: Autoderm – AI Dermatology API Authentication
  slug: autoderm-ai-dermatology-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Autoderm – AI Dermatology API Domain Security
  slug: autoderm-ai-dermatology-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Detect a skin condition from an image
  slug: autoderm-ai-dermatology-api-detect-skin-condition
  url: https://artifacts.apis.io/autoderm-ai-dermatology-api/skills/autoderm-ai-dermatology-api-detect-skin-condition.md
- name: Screen an image for quality and content safety before inference
  slug: autoderm-ai-dermatology-api-screen-image-quality-and-safety
  url: https://artifacts.apis.io/autoderm-ai-dermatology-api/skills/autoderm-ai-dermatology-api-screen-image-quality-and-safety.md
- name: Verify the Autoderm device identity and API version
  slug: autoderm-ai-dermatology-api-verify-device-and-version
  url: https://artifacts.apis.io/autoderm-ai-dermatology-api/skills/autoderm-ai-dermatology-api-verify-device-and-version.md
slug: autoderm-ai-dermatology-api
tags:
- Dermatology API
- AI Dermatology
- Medical Imaging
- Telehealth
- Skin Analysis
- REST API
- OpenAPI
- llms.txt
- CE Marked
- White Label
- Healthcare
- Medical AI
- Computer Vision
- Medical Devices
- ICD-10
- Image Classification
- Clinical Decision Support
- triage
website: https://autoderm.ai/
---
