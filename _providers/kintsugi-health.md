---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Provides endpoints to initiate a session, submit audio, retrieve results, and submit feedback for voice biomarker analysis.
  name: Kintsugi Voice API
  slug: kintsugi-voice-api
- baseURL: https://api.kintsugihealth.com
  baseurl_source: declared
  description: The Feedback API from Kintsugi Health — 6 operation(s) for feedback.
  name: Kintsugi Health Feedback API
  slug: kintsugi-health-feedback-api
- baseURL: https://api.kintsugihealth.com
  baseurl_source: declared
  description: The Initiate API from Kintsugi Health — 2 operation(s) for initiate.
  name: Kintsugi Health Initiate API
  slug: kintsugi-health-initiate-api
- baseURL: https://api.kintsugihealth.com
  baseurl_source: declared
  description: The Kintsugi Health API API from Kintsugi Health — 1 operation(s) for kintsugi health api.
  name: Kintsugi Health Kintsugi Health API
  slug: kintsugi-health-kintsugi-health-api-api
- baseURL: https://api.kintsugihealth.com
  baseurl_source: declared
  description: The Predict API from Kintsugi Health — 5 operation(s) for predict.
  name: Kintsugi Health Predict API
  slug: kintsugi-health-predict-api
- baseURL: https://api.kintsugihealth.com
  baseurl_source: declared
  description: The Prediction API from Kintsugi Health — 1 operation(s) for prediction.
  name: Kintsugi Health Prediction API
  slug: kintsugi-health-prediction-api
artifact_total: 18
common:
- group: design
  href: https://artifacts.apis.io/kintsugi-health/rules/kintsugi-health-rules.yml
  title: ''
  type: Spectral
  url: rules/kintsugi-health-rules.yml
- group: design
  href: https://artifacts.apis.io/kintsugi-health/json-ld/kintsugi-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kintsugi-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/kintsugi-health/vocabulary/kintsugi-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kintsugi-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kintsugi-health/data-model/kintsugi-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kintsugi-health-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kintsugi-health/authentication/kintsugi-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kintsugi-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/kintsugi-health/conformance/kintsugi-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kintsugi-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/kintsugi-health/hosts/kintsugi-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kintsugi-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/kintsugi-health/vendors/kintsugi-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kintsugi-health-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kintsugihealth.com/
- group: auth
  title: ''
  type: Security
  url: https://www.kintsugihealth.com/blog-categories/security
- group: build
  title: ''
  type: SDKs
  url: https://www.kintsugihealth.com/api/sdks
- group: company
  title: ''
  type: Newsroom
  url: https://www.kintsugihealth.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.kintsugihealth.com/blog-categories/team
- group: auth
  href: https://artifacts.apis.io/kintsugi-health/security/kintsugi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kintsugi-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kintsugihealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.kintsugihealth.com/api/intro-to-kintsugi-voice-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kintsugihealth.com/api/intro-to-kintsugi-voice-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kintsugihealth.com/request-demo
- group: operate
  title: ''
  type: Support
  url: https://www.kintsugihealth.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.kintsugihealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kintsugihealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kintsugihealth.com/privacy
- group: commercial
  href: https://artifacts.apis.io/kintsugi-health/terms/kintsugi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kintsugi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kintsugi-health/privacy/kintsugi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kintsugi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kintsugi-health/eligibility/kintsugi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kintsugi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kintsugi-health/ai-preferences/kintsugi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kintsugi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kintsugi-health/data-license/kintsugi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kintsugi-health-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: API documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 307
    url: https://api.kintsugihealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Kintsugi Health provides AI-driven voice analysis solutions to detect mental health challenges and other clinical indicators from speech. Their Kintsugi Voice API enables developers to integrate real-time voice biomarker detection into healthcare applications, supporting use cases from depression screening to deep‑fake detection. The company emphasizes privacy, regulatory compliance, and evidence‑based technology, aiming to improve patient outcomes through innovative digital health tools.
image: https://cdn.prod.website-files.com/62bdd1459016066e353bd6b0/62ff59f1af0efcfec060df13_open-graph-image.jpeg
json_schemas:
- name: GetV2PredictSessionsSessionidResponse
  property_count: 7
  slug: kintsugi-health-get-v2-predict-sessions-sessionid-response
- name: PatchV2FeedbackDepressionBinaryResponse
  property_count: 7
  slug: kintsugi-health-patch-v2-feedback-depression-binary-response
- name: PatchV2FeedbackGad7Response
  property_count: 7
  slug: kintsugi-health-patch-v2-feedback-gad7-response
- name: PatchV2FeedbackPhqPhqidResponse
  property_count: 7
  slug: kintsugi-health-patch-v2-feedback-phq-phqid-response
- name: PostInitiateRequest
  property_count: 2
  slug: kintsugi-health-post-initiate-request
- name: PostInitiateResponse
  property_count: 1
  slug: kintsugi-health-post-initiate-response
- name: PostV2PredictionResponse
  property_count: 8
  slug: kintsugi-health-post-v2-prediction-response
- name: PostV2V2IdRequest
  property_count: 9
  slug: kintsugi-health-post-v2-v2-id-request
jsonld:
- class_count: 19
  name: Kintsugi Health Context
  property_count: 24
  slug: kintsugi-health-context
layout: provider
modified: '2026-10-14'
name: Kintsugi Health
nav: Providers
network: true
overview: 'Kintsugi Health is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Feedback API, Initiate API, Kintsugi Health API, and 3 more. Tagged areas include Health Tech, Artificial Intelligence, Voice Analytics, Mental Health, and Digital Health.


  The Kintsugi Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kintsugi Health''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, and 22 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Kintsugi Health API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: kintsugi-health-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 29.5
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 37.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kintsugi-health/kintsugi-health-2026-11-03T134426.png
security:
- kind: authentication
  name: Kintsugi Health Authentication
  slug: kintsugi-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kintsugi Health Domain Security
  slug: kintsugi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kintsugi-health
tags:
- Health Tech
- Artificial Intelligence
- Voice Analytics
- Mental Health
- Digital Health
website: https://www.kintsugihealth.com
---
