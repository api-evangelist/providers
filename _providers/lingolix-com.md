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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lingolix Agentic Access
  operation_count: 2
  slug: lingolix-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.lingolix.com
  baseurl_source: declared
  description: The Pronunciation API from Lingolix, for pronunciation.
  name: Lingolix Pronunciation API
  slug: lingolix-com-pronunciation-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/lingolix-com/agentic-access/lingolix-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lingolix-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lingolix-com/rules/lingolix-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lingolix-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lingolix-com/json-ld/lingolix-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lingolix-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lingolix-com/vocabulary/lingolix-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lingolix-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lingolix-com/data-model/lingolix-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lingolix-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lingolix-com/errors/lingolix-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lingolix-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lingolix-com/conformance/lingolix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lingolix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lingolix-com/llms/lingolix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lingolix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lingolix-com/hosts/lingolix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lingolix-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/lingolix-com/packages/lingolix-com-packages.yml
  title: ''
  type: Packages
  url: packages/lingolix-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lingolix.com/en/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@lingolix/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lingolix.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lingolix.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://lingolix.com/en/login
- group: company
  title: ''
  type: Blog
  url: https://lingolix.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://lingolix.com/en/blog/getting-started-with-the-sdks
- group: auth
  href: https://artifacts.apis.io/lingolix-com/authentication/lingolix-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lingolix-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lingolix-com/security/lingolix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingolix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lingolix.com
- group: docs
  title: ''
  type: Documentation
  url: https://lingolix.com/en/api-portal/docs
created: '2026-12-02'
description: Lingolix provides a pronunciation scoring API that evaluates spoken language across 22 languages. It returns detailed scores for sentences, words, and syllables, indicating accuracy from 0 to 1. The service flags silence, noise, or unrelated speech, and highlights errors at the word and syllable level. Recordings are processed in Germany and are never stored, ensuring privacy. Free tier offers limited minutes, with paid plans for higher usage.
image: https://lingolix.com/img/lingolix-og.jpg
json_schemas:
- name: Body_check_pronunciation_v3
  property_count: 3
  slug: lingolix-com-body-check-pronunciation-v3
- name: Body_check_pronunciation_v4
  property_count: 3
  slug: lingolix-com-body-check-pronunciation-v4
- name: PronunciationAnalysisResponse
  property_count: 11
  slug: lingolix-com-pronunciation-analysis-response
- name: PronunciationAnalysisResponseV4
  property_count: 11
  slug: lingolix-com-pronunciation-analysis-response-v4
jsonld:
- class_count: 13
  name: Lingolix Com Context
  property_count: 45
  slug: lingolix-com-context
layout: provider
modified: '2026-12-02'
name: Lingolix
nav: Providers
network: true
overview: 'Lingolix publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Pronunciation API. Tagged areas include Company, Pronunciation, Language, Speech, and Artificial Intelligence.


  The Lingolix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lingolix''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 16 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Lingolix API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: lingolix-com-rules
score:
  band: developing
  composite: 44.2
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
    base: 44.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.24
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/lingolix-com/lingolix-com-2026-12-08T224804.png
security:
- kind: authentication
  name: Lingolix Authentication
  slug: lingolix-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lingolix Domain Security
  slug: lingolix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lingolix-com
tags:
- Company
- Pronunciation
- Language
- Speech
- Artificial Intelligence
website: https://lingolix.com
---
