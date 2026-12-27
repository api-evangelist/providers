---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://otranslator.com/api
  baseurl_source: declared
  description: O.Translator Document Translation API for uploading PDF, DOCX, PPTX and other files as translation tasks, polling task status and cost, downloading or revising translated text, synchronous text transl
  name: O.Translator Document Translation API
  slug: otranslator-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/otranslator/rules/otranslator-rules.yml
  title: ''
  type: Spectral
  url: rules/otranslator-rules.yml
- group: design
  href: https://artifacts.apis.io/otranslator/json-ld/otranslator-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/otranslator-context.jsonld
- group: design
  href: https://artifacts.apis.io/otranslator/vocabulary/otranslator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/otranslator-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/otranslator/data-model/otranslator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/otranslator-data-model.yml
- group: design
  href: https://artifacts.apis.io/otranslator/conventions/otranslator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otranslator-conventions.yml
- group: design
  href: https://artifacts.apis.io/otranslator/errors/otranslator-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/otranslator-error-codes.yml
- group: design
  href: https://artifacts.apis.io/otranslator/conformance/otranslator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otranslator-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/otranslator/plans/otranslator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otranslator-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/otranslator/authentication/otranslator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otranslator-authentication.yml
- group: agent
  href: https://artifacts.apis.io/otranslator/llms/otranslator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otranslator-llms.txt
- group: other
  href: https://artifacts.apis.io/otranslator/hosts/otranslator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otranslator-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otranslator.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otranslator.com/en/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://otranslator.com/en/developer/hub
- group: auth
  href: https://artifacts.apis.io/otranslator/security/otranslator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otranslator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otranslator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://otranslator.com/en/developer/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://otranslator.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://otranslator.com/en/blog
- group: operate
  title: ''
  type: Contact
  url: https://otranslator.com/en/contact-business
created: '2026-12-05'
description: O.Translator provides an online document translation service that preserves the original layout of PDFs, Word documents, PowerPoint presentations, EPUBs, and over 40 other file formats. Users can upload files for translation, define custom terminology, and retrieve translated outputs via its Document Translation API (base https://otranslator.com/api, API key in the Authorization header), which also covers task status polling with optional webhook callbacks, synchronous text translation, glossaries and capability discovery. The platform supports professional scenarios such as academic paper translation, comic book conversion, video subtitle generation, and audio transcription, offering AI‑enhanced quality and flexible rule‑based customization.
image: https://otranslator.com/images/og-o-translator.png
jsonld:
- class_count: 25
  name: Otranslator Context
  property_count: 38
  slug: otranslator-context
layout: provider
modified: '2026-12-16'
name: O.Translator
nav: Providers
network: true
overview: 'O.Translator is listed with 1 API on the [APIs.io](https://apis.io/) network: Document Translation API. Tagged areas include Document Translation, PDF Translation, Academic Translation, Comic Translation, and Subtitle Translation.


  The O.Translator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  O.Translator''s developer surface includes authentication, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: O.Translator Plans Pricing
  plan_count: 3
  slug: otranslator-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: O.Translator Rate Limits
  slug: otranslator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: O.Translator API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: otranslator-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 32.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.7
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: O.Translator Authentication
  slug: otranslator-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: O.Translator Domain Security
  slug: otranslator-domain-security
  summary_line: TLSv1.3
slug: otranslator
tags:
- Document Translation
- PDF Translation
- Academic Translation
- Comic Translation
- Subtitle Translation
- Translation API
website: https://otranslator.com/
---
