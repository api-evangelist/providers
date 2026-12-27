---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Google Cloud Translation API Agentic Access
  operation_count: 51
  slug: google-translate-agentic-access
  summary_line: 51 operations · 30 acting
api_count: 1
apis:
- baseURL: https://translation.googleapis.com
  baseurl_source: declared
  description: The Translate Projects API from Google Cloud Translation API — 37 operation(s) for translate projects.
  name: Google Cloud Translation API Translate Projects API
  phrasing_intents:
  - id: translate.projects.romanizeText
    intent: Romanize text written in non-Latin scripts
    question: How do I convert Hindi or Chinese text into Latin script?
  - id: translate.projects.detectLanguage
    intent: Detect the language of text
    question: How do I figure out which language a piece of text is in?
  - id: translate.projects.getSupportedLanguages
    intent: List languages supported by the project
    question: Which languages can I translate between in my project?
  - id: translate.projects.translateText
    intent: Translate text into another language
    question: How do I translate a sentence from English into French?
  - id: translate.projects.locations.get
    intent: Get a location's details
    question: What details are available for a specific Cloud Translation location?
  - id: translate.projects.locations.translateText
    intent: Translate text in a region
    question: How do I translate text using a regional endpoint?
  - id: translate.projects.locations.batchTranslateText
    intent: Translate text in bulk
    question: How do I translate a large volume of text files at once?
  - id: translate.projects.locations.refineText
    intent: Refine translated text
    question: How do I improve the quality of a machine-translated text?
  phrasing_ops: 51
  slug: google-translate-projects-api
artifact_total: 22
collections:
- collection_type: postman
  name: Google Cloud Translation Detections API
  slug: postman-google-translate-detections-api
- collection_type: postman
  name: Google Cloud Translation Detections Languages API
  slug: postman-google-translate-languages-api
- collection_type: postman
  name: Google Cloud Translation Detections Translations API
  slug: postman-google-translate-translations-api
- collection_type: open
  name: Google Cloud Translation Detections API
  slug: open-google-translate-detections-api
- collection_type: open
  name: Google Cloud Translation Detections Languages API
  slug: open-google-translate-languages-api
- collection_type: open
  name: Google Cloud Translation Detections Translations API
  slug: open-google-translate-translations-api
- collection_type: open
  name: Google Cloud Translation API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-translate/conventions/google-translate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-translate-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-translate/lifecycle/google-translate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-translate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-translate/rules/google-translate-rules.yml
  title: ''
  type: Spectral
  url: rules/google-translate-rules.yml
- group: design
  href: https://artifacts.apis.io/google-translate/rules/google-translate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-translate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-translate/json-ld/google-translate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-translate-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-translate/vocabulary/google-translate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-translate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-translate/data-model/google-translate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-translate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-translate/changelog/google-translate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-translate-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-translate/errors/google-translate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-translate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-translate/conformance/google-translate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-translate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-translate/llms/google-translate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-translate-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-translate/well-known/google-translate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-translate-security.txt
- group: agent
  href: https://artifacts.apis.io/google-translate/well-known/google-translate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-translate-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-translate/hosts/google-translate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-translate-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-translate/integrations/google-translate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-translate-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-translate/packages/google-translate-packages.yml
  title: ''
  type: SDKs
  url: packages/google-translate-packages.yml
- group: build
  href: https://artifacts.apis.io/google-translate/packages/google-translate-packages.yml
  title: ''
  type: Packages
  url: packages/google-translate-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1105075889:1794453676970871
- group: auth
  href: https://artifacts.apis.io/google-translate/scopes/google-translate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-translate-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-translate/authentication/google-translate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-translate-authentication.yml
- group: other
  href: https://artifacts.apis.io/google-translate/capabilities/google-translate-capability-edges.yml
  title: Google Cloud Translation API Business Capability Map
  type: CapabilityMap
  url: capabilities/google-translate-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-translate/plans/google-translate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-translate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-translate/rate-limits/google-translate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-translate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-translate/finops/google-translate-finops.yml
  title: ''
  type: FinOps
  url: finops/google-translate-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-translation-api/overview
- group: agent
  href: https://artifacts.apis.io/google-translate/agentic-access/google-translate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-translate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-translate/security/google-translate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-translate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-translate/security/google-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-translate-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/translate
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/translate/docs/setup
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/translate/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/translate/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/translate/docs/support
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/translate-release-notes.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: commercial
  href: https://artifacts.apis.io/google-translate/terms/google-translate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-translate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-translate/privacy/google-translate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-translate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-translate/eligibility/google-translate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-translate-eligibility.yml
created: '2026-03-13'
description: The Google Cloud Translation API provides programmatic access to Google's neural machine translation technology. It enables developers to dynamically translate text between thousands of language pairs, detect the source language of text, and retrieve lists of supported languages. The API supports both basic (v2) and advanced (v3) translation capabilities including batch translation, custom models, glossaries, and adaptive translation.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Translation API Finops
  primary_unit: million characters
  service_category: ''
  slug: google-translate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-translate.png
json_schemas:
- name: Google Cloud Translation API Schema
  property_count: 0
  slug: google-translate
jsonld:
- class_count: 75
  name: Google Translate Context
  property_count: 101
  slug: google-translate-context
- class_count: 2
  name: Google Translate Context
  property_count: 8
  slug: google-translate
layout: provider
modified: '2026-05-19'
name: Google Cloud Translation API
nav: Providers
network: true
overview: 'Google Cloud Translation API is listed with 1 API on the [APIs.io](https://apis.io/) network: Translate Projects API. Tagged areas include Google Cloud, Internationalization, Language Detection, Localization, and Machine Translation.


  The Google Cloud Translation API catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Translation API''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 39 more developer resources.'
plans:
- name: Google Cloud Translation API Plans Pricing
  plan_count: 10
  slug: google-translate-plans-pricing
- name: Google Cloud Translation API Price Estimates
  plan_count: 0
  slug: google-translate-price-estimates
random_paper: 16
rate_limits:
- limit_count: 9
  name: Google Cloud Translation API Rate Limits
  slug: google-translate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Translation API — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-translate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Translation API API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: google-translate-rules
scopes:
- name: Google Cloud Translation API Scopes
  scope_count: 2
  slug: google-translate-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 67.0
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-translate/google-translate-2026-06-20T182243.png
security:
- kind: authentication
  name: Google Cloud Translation API Authentication
  slug: google-translate-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Translation API Domain Security
  slug: google-translate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Translation API Vulnerability Disclosure
  slug: google-translate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-translate
tags:
- Google Cloud
- Internationalization
- Language Detection
- Localization
- Machine Translation
- Natural Language Processing
- Translation
website: https://www.google.com/
---
