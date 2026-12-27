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
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Yandex Translate API Agentic Access
  operation_count: 3
  slug: yandex-translate-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: REST API for translating text between 100+ languages, detecting the source language of text, and listing supported languages. Built on Yandex neural machine translation technology with support for glo
  name: Yandex Translate API
  slug: yandex-translate-api
- baseURL: https://translate.api.cloud.yandex.net
  baseurl_source: declared
  description: Operations for detecting the language of text
  name: Yandex Translate API Language Detection API
  slug: yandex-translate-language-detection-api
- baseURL: https://translate.api.cloud.yandex.net
  baseurl_source: declared
  description: Operations for listing supported languages
  name: Yandex Translate API Languages API
  slug: yandex-translate-languages-api
- baseURL: https://translate.api.cloud.yandex.net
  baseurl_source: declared
  description: Operations for translating text between languages
  name: Yandex Translate API Translation API
  slug: yandex-translate-translation-api
artifact_total: 28
collections:
- collection_type: open
  name: Yandex Translate Language Detection API
  slug: open-yandex-translate-language-detection-api
- collection_type: open
  name: Yandex Translate Language Detection Languages API
  slug: open-yandex-translate-languages-api
- collection_type: open
  name: Yandex Translate Language Detection Translation API
  slug: open-yandex-translate-translation-api
common:
- group: agent
  href: https://artifacts.apis.io/yandex-translate/agentic-access/yandex-translate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yandex-translate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yandex-translate/security/yandex-translate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yandex-translate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yandex-translate/security/yandex-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yandex-translate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yandex-translate/authentication/yandex-translate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yandex-translate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://yandex.cloud/en/services/translate
- group: docs
  title: ''
  type: Documentation
  url: https://yandex.cloud/en/docs/translate/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/yandex-cloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yandex-cloud
- group: company
  title: ''
  type: Blog
  url: https://yandex.cloud/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://yandex.cloud/en/docs/translate/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yandex.cloud/
- group: other
  title: ''
  type: X
  url: https://twitter.com/yandexcloud
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/yandex-translate/refs/heads/main/plans/yandex-translate-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/yandex-translate/refs/heads/main/rate-limits/yandex-translate-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/yandex-translate/refs/heads/main/finops/yandex-translate-finops.yml
created: '2026-06-13'
description: Yandex Translate is a machine translation REST API from Yandex that supports 100+ languages. It provides text translation between any supported language pair, automatic source language detection, and a translation dictionary with synonyms, translations, and examples. The API is part of the Yandex Cloud platform and uses neural machine translation to deliver high-quality translations for developers integrating multilingual capabilities into applications, websites, and services.
examples:
- key_count: 3
  name: Detect Language Request
  slug: detect-language-request
- key_count: 1
  name: Detect Language Response
  slug: detect-language-response
- key_count: 1
  name: List Languages Request
  slug: list-languages-request
- key_count: 1
  name: List Languages Response
  slug: list-languages-response
- key_count: 3
  name: Translate Text Request
  slug: translate-text-request
- key_count: 1
  name: Translate Text Response
  slug: translate-text-response
- key_count: 5
  name: Translate With Glossary Request
  slug: translate-with-glossary-request
finops:
- has_sources: false
  method: generated
  name: Yandex Translate API Finops
  primary_unit: million characters
  service_category: API
  slug: yandex-translate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yandex-translate.png
json_schemas:
- name: DetectLanguageRequest
  property_count: 3
  slug: detect-language-request
- name: DetectLanguageResponse
  property_count: 1
  slug: detect-language-response
- name: ListLanguagesResponse
  property_count: 1
  slug: list-languages-response
- name: TranslateRequest
  property_count: 8
  slug: translate-request
- name: TranslateResponse
  property_count: 1
  slug: translate-response
jsonld:
- class_count: 0
  name: Yandex Translate Context
  property_count: 0
  slug: yandex-translate
layout: provider
modified: '2026-06-13'
name: Yandex Translate API
nav: Providers
network: true
overview: 'Yandex Translate API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Language Detection API, Languages API, Translation API, and 1 more. Tagged areas include Machine Translation, Natural Language Processing, Language Detection, Translation Dictionary, and Multilingual.


  The Yandex Translate API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yandex Translate API''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Yandex Translate API Plans Pricing
  plan_count: 2
  slug: yandex-translate-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 8
  name: Yandex Translate API Rate Limits
  slug: yandex-translate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Yandex Translate API — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: yandex-translate-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.7
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yandex-translate/yandex-translate-2026-06-20T201724.png
security:
- kind: authentication
  name: Yandex Translate API Authentication
  slug: yandex-translate-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Yandex Translate API Domain Security
  slug: yandex-translate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yandex Translate API Vulnerability Disclosure
  slug: yandex-translate-vulnerability-disclosure
  summary_line: no policy recorded
slug: yandex-translate
tags:
- Machine Translation
- Natural Language Processing
- Language Detection
- Translation Dictionary
- Multilingual
- Yandex Cloud
- Localization
- Internationalization
website: https://yandex.cloud/en/services/translate
---
