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
    operation_distinctiveness: distinct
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Papago Agentic Access
  operation_count: 3
  slug: papago-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Automatically detects the language of input text, supporting 15 languages including Korean, English, Japanese, Chinese, Vietnamese, Thai, Indonesian, French, Spanish, Russian, German, Italian, Portugu
  name: Papago Language Detection API
  slug: papago-language-detection
- description: 'Translates documents while preserving their original layout, supporting MS Office formats (DOCX, PPTX, XLSX), PDF, and Korean Hangul (HWP v5.0+) files up to 100 MB and 300,000 characters per document '
  name: Papago Document Translation API
  slug: papago-document-translation
- description: Detects and translates HTML documents and web elements using proprietary tag restoration technology for improved translation accuracy across websites and web applications, supporting 15 language pairs
  name: Papago Website Translation API
  slug: papago-website-translation
- description: Manages custom terminology dictionaries for contextually appropriate translations. Allows registration and retrieval of glossaries with up to 20 terms per request, applied across all Papago translatio
  name: Papago Glossary API
  slug: papago-glossary
- baseURL: https://papago.apigw.ntruss.com/nmt/v1
  baseurl_source: declared
  description: Naver Machine Learning Translation APIs
  name: Papago API
  slug: papago-papago-api
artifact_total: 21
collections:
- collection_type: open
  name: Translation Papago API
  slug: open-papago-papago-api
common:
- group: agent
  href: https://artifacts.apis.io/papago/agentic-access/papago-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/papago-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/papago/security/papago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papago-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/papago/authentication/papago-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papago-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncloud.com/v2/product/aiService/papagoTranslation
- group: docs
  title: ''
  type: Documentation
  url: https://guide.ncloud-docs.com/docs/en/papagotranslation-overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/NaverCloudPlatform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navercloud
- group: company
  title: ''
  type: Blog
  url: https://medium.com/naver-cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ncloud.com/charge/calc
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ncloud.com/v2/serviceStatus
- group: other
  title: ''
  type: X
  url: https://x.com/NaverCloudPlatf
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/papago/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/papago/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/papago/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: Naver Papago translation REST API for translating text between Korean, English, Japanese, Chinese, and other Asian and European languages using Neural Machine Translation (NMT) algorithms. The service offers text translation, document translation, website translation, language detection, and glossary management, supporting 29 language pairs with high accuracy and no data retention for user privacy.
examples:
- key_count: 4
  name: Nmt Translation Request
  slug: nmt-translation-request
- key_count: 1
  name: Nmt Translation Response
  slug: nmt-translation-response
- key_count: 1
  name: Romanization Request
  slug: romanization-request
- key_count: 1
  name: Romanization Response
  slug: romanization-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/papago.png
json_schemas:
- name: RomanizationResponse
  property_count: 1
  slug: romanization-response
- name: TranslationRequest
  property_count: 5
  slug: translation-request
- name: TranslationResponse
  property_count: 1
  slug: translation-response
jsonld:
- class_count: 3
  name: context Context
  property_count: 17
  slug: context
layout: provider
modified: '2026-09-16'
name: Papago
nav: Providers
network: true
overview: 'Papago publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs. Tagged areas include Translation, Natural Language Processing, Machine Translation, Neural Machine Translation, and Korean.


  The Papago catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Papago''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 32
rate_limits:
- limit_count: 5
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Papago — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: papago-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/papago/papago-2026-06-20T191349.png
security:
- kind: authentication
  name: Papago Authentication
  slug: papago-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Papago Domain Security
  slug: papago-domain-security
  summary_line: TLSv1.3 · HSTS
slug: papago
tags:
- Translation
- Natural Language Processing
- Machine Translation
- Neural Machine Translation
- Korean
- Asian Languages
- Localization
- Language Detection
website: https://www.ncloud.com/v2/product/aiService/papagoTranslation
---
