---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.systran.net'', ''status'': 301, ''note'': ''declared website redirects to https://www.systransoft.com/ — a different registrable domain (systran.net -> systransoft.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: SYSTRAN Agentic Access
  operation_count: 55
  slug: systran-agentic-access
  summary_line: 55 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Corpus API from SYSTRAN — 11 operation(s) for corpus.
  name: SYSTRAN Corpus API
  slug: systran-corpus-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Dictionary API from SYSTRAN — 14 operation(s) for dictionary.
  name: SYSTRAN Dictionary API
  slug: systran-dictionary-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The File Translation API from SYSTRAN — 8 operation(s) for file translation.
  name: SYSTRAN File Translation API
  slug: systran-file-translation-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Language Detection API from SYSTRAN — 2 operation(s) for language detection.
  name: SYSTRAN Language Detection API
  slug: systran-language-detection-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The NLP API from SYSTRAN — 4 operation(s) for nlp.
  name: SYSTRAN NLP API
  slug: systran-nlp-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Profiles API from SYSTRAN — 7 operation(s) for profiles.
  name: SYSTRAN Profiles API
  slug: systran-profiles-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Supported Languages API from SYSTRAN — 4 operation(s) for supported languages.
  name: SYSTRAN Supported Languages API
  slug: systran-supported-languages-api
- baseURL: https://api-translate.systran.net
  baseurl_source: declared
  description: The Translation API from SYSTRAN — 4 operation(s) for translation.
  name: SYSTRAN Translation API
  slug: systran-translation-api
artifact_total: 24
collections:
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus API
  slug: open-systran-corpus-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus Dictionary API
  slug: open-systran-dictionary-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus File Translation API
  slug: open-systran-file-translation-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus Language Detection API
  slug: open-systran-language-detection-api
- collection_type: open
  name: SYSTRAN Translate & Corpus NLP API
  slug: open-systran-nlp-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus Profiles API
  slug: open-systran-profiles-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus Supported Languages API
  slug: open-systran-supported-languages-api
- collection_type: open
  name: SYSTRAN Translate & NLP Corpus Translation API
  slug: open-systran-translation-api
- collection_type: open
  name: SYSTRAN Translate & NLP API
  slug: open-systran
common:
- group: agent
  href: https://artifacts.apis.io/systran/agentic-access/systran-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/systran-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/systran/security/systran-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/systran-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/systran/authentication/systran-authentication.yml
  title: ''
  type: Authentication
  url: authentication/systran-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SYSTRAN
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/systran
- group: company
  title: ''
  type: Website
  url: https://www.systran.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.systran.net/translateAPI/en/
- group: commercial
  href: https://artifacts.apis.io/systran/plans/systran-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/systran-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/systran/rate-limits/systran-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/systran-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/systran/finops/systran-finops.yml
  title: ''
  type: FinOps
  url: finops/systran-finops.yml
created: '2026-07-03'
description: SYSTRAN is a machine translation and natural language processing company offering neural (Pure Neural Machine Translation / PNMT) translation across 50+ languages. The SYSTRAN Translate API is a RESTful service (base https://api-translate.systran.net) that translates text, files, and HTML, detects and lists supported languages, and manages translation profiles, user dictionaries, and corpora. The broader SYSTRAN Platform / SYSTRAN.io surface adds NLP operations - morphology, tokenization, segmentation, named entity recognition, and language identification. Requests authenticate with an API key (key query parameter or Authorization header). SYSTRAN sells access as a Developer cloud subscription (14-day / 500,000-character free trial) plus Professional SaaS and Enterprise cloud/on-premise plans, billed per character.
finops:
- has_sources: true
  method: generated
  name: SYSTRAN Finops
  primary_unit: ''
  service_category: Machine Learning and AI
  slug: systran-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/systran.png
layout: provider
modified: '2026-07-03'
name: SYSTRAN
nav: Providers
network: true
overview: 'SYSTRAN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Corpus API, Dictionary API, File Translation API, and 5 more. Tagged areas include Machine Translation, Translation, Natural Language Processing, Neural Machine Translation, and Localization.


  The SYSTRAN catalog on APIs.io includes 1 Spectral governance ruleset.


  SYSTRAN''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: SYSTRAN Plans Pricing
  plan_count: 4
  slug: systran-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: SYSTRAN Rate Limits
  slug: systran-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SYSTRAN API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: systran-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/systran/systran-2026-09-02T161649.png
security:
- kind: authentication
  name: SYSTRAN Authentication
  slug: systran-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SYSTRAN Domain Security
  slug: systran-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: systran
tags:
- Machine Translation
- Translation
- Natural Language Processing
- Neural Machine Translation
- Localization
- Language Detection
website: https://www.systran.net
---
