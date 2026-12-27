---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cleverdeck/security/cleverdeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleverdeck-domain-security.yml
- group: company
  title: CleverDeck Website
  type: Website
  url: https://cleverdeck.com/
- group: docs
  title: CleverDeck Manual
  type: Documentation
  url: https://cleverdeck.com/manual/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://cleverdeck.com/tos/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://cleverdeck.com/privacy/
- group: operate
  title: Support Email
  type: Support
  url: mailto:justin@cleverdeck.com
- group: other
  title: CleverDeck on X
  type: X
  url: https://twitter.com/clever_deck
- group: other
  title: Download on the App Store
  type: Download
  url: https://itunes.apple.com/us/app/cleverdeck-spaced-repetition-flashcards/id881765907
- group: commercial
  href: https://artifacts.apis.io/cleverdeck/terms/cleverdeck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleverdeck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleverdeck/privacy/cleverdeck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleverdeck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleverdeck/eligibility/cleverdeck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleverdeck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleverdeck/ai-preferences/cleverdeck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleverdeck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleverdeck/data-license/cleverdeck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleverdeck-data-license.yml
created: '2026-07-17'
description: CleverDeck is a spaced-repetition flashcard application for iOS, built by an independent developer to help people learn and retain vocabulary and other material more efficiently. It ships hand-made premium decks covering roughly the 3,000 most common words in major foreign languages — Spanish, French, German, Chinese, Japanese, Arabic, Italian, Portuguese, Turkish, Persian, Russian and advanced English — with translations, transliterations, images, native-speaker audio, and example sentences in both English and the target language. The app uses the SM-2 spaced-repetition algorithm (as popularized by SuperMemo and Anki) with a customizable learning schedule, cross-device sync, and full offline support. It is free to create and study your own content, with unlimited access to the premium decks for $3 per month. CleverDeck is a consumer mobile product and publishes no public API, SDK, developer portal, or agent-facing surface.
image: https://s3.amazonaws.com/cleverdecksite/images/favicons/favicon-192.png
layout: provider
modified: '2026-07-18'
name: Cleverdeck
nav: Providers
network: true
overview: 'Cleverdeck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, Flashcards, and Spaced Repetition.


  Cleverdeck''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleverdeck/cleverdeck-2026-07-25T205605.png
security:
- kind: domain-security
  name: Cleverdeck Domain Security
  slug: cleverdeck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cleverdeck
tags:
- Company
- Education
- Language Learning
- Flashcards
- Spaced Repetition
- EdTech
- iOS
- Mobile App
- Vocabulary
website: https://cleverdeck.com/
---
