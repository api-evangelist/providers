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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LibreTranslate Agentic Access
  operation_count: 7
  slug: libre-translate-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: The misc API from LibreTranslate — 3 operation(s) for misc.
  name: LibreTranslate Misc API
  phrasing_intents:
  - id: getHealth
    intent: Check the translation service health
    question: Is the LibreTranslate service up and responding?
  - id: postSuggest
    intent: Suggest a better translation
    question: How do I suggest a better translation for a phrase?
  - id: getFrontendSettings
    intent: Get the frontend settings
    question: What frontend settings does the translation interface use?
  phrasing_ops: 3
  slug: libre-translate-misc-api
- baseURL: /
  baseurl_source: spec
  description: The translate API from LibreTranslate — 4 operation(s) for translate.
  name: LibreTranslate Translate API
  phrasing_intents:
  - id: getLanguages
    intent: List supported languages
    question: Which languages can I translate between?
  - id: postDetect
    intent: Detect the language of text
    question: How do I find out which language a piece of text is in?
  - id: postTranslate
    intent: Translate text between languages
    question: How do I translate text from English to French?
  - id: postTranslateFile
    intent: Translate an uploaded document file
    question: How do I translate a whole document file into another language with LibreTranslate?
  phrasing_ops: 4
  slug: libre-translate-translate-api
artifact_total: 19
collections:
- collection_type: open
  name: LibreTranslate misc API
  slug: open-libre-translate-misc-api
- collection_type: open
  name: LibreTranslate misc translate API
  slug: open-libre-translate-translate-api
common:
- group: other
  href: https://artifacts.apis.io/libre-translate/capabilities/libre-translate-capability-edges.yml
  title: LibreTranslate Business Capability Map
  type: CapabilityMap
  url: capabilities/libre-translate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/libre-translate/agentic-access/libre-translate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/libre-translate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/libre-translate/security/libre-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/libre-translate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://libretranslate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.libretranslate.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/LibreTranslate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/libretranslate
- group: company
  title: ''
  type: Blog
  url: https://community.libretranslate.com
- group: commercial
  title: ''
  type: Pricing
  url: https://portal.libretranslate.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.libretranslate.com
- group: other
  title: ''
  type: X
  url: https://x.com/libretranslate
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/libre-translate/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/libre-translate/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/libre-translate/refs/heads/main/finops/finops.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-06-13'
description: Free and open-source machine translation REST API supporting 30+ languages with self-hostable deployment and no third-party service dependency. Powered by the open-source Argos Translate library, LibreTranslate provides endpoints for text translation, language detection, file translation, and translation suggestions. Deployable on-premise for full offline capability or accessible via the managed hosted service.
examples:
- key_count: 4
  name: Detect Language
  slug: detect-language
- key_count: 4
  name: List Languages
  slug: list-languages
- key_count: 4
  name: Translate Auto Detect
  slug: translate-auto-detect
- key_count: 4
  name: Translate Batch
  slug: translate-batch
- key_count: 4
  name: Translate Text
  slug: translate-text
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/libre-translate.png
json_schemas:
- name: DetectRequest
  property_count: 2
  slug: detect-request
- name: Language
  property_count: 3
  slug: language
- name: TranslateRequest
  property_count: 6
  slug: translate-request
- name: TranslateResponse
  property_count: 3
  slug: translate-response
layout: provider
modified: '2026-08-08'
name: LibreTranslate
nav: Providers
network: true
overview: 'LibreTranslate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Misc API and Translate API. Tagged areas include Translation, Machine Translation, Natural Language Processing, Open Source, and Self-Hosted.


  The LibreTranslate catalog on APIs.io includes 1 Spectral governance ruleset.


  LibreTranslate''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 25
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LibreTranslate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: libre-translate-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 45.4
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/libre-translate/libre-translate-2026-06-20T184504.png
security:
- kind: domain-security
  name: LibreTranslate Domain Security
  slug: libre-translate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: libre-translate
tags:
- Translation
- Machine Translation
- Natural Language Processing
- Open Source
- Self-Hosted
website: https://libretranslate.com
---
