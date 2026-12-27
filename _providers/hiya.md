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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Branded calling API to register outbound originating numbers, manage Connect phone numbers and managed brands, upload and manage brand logos, and read branded-phones cache and billing analytics so bus
  name: Hiya Connect API
  slug: hiya-connect-api
- description: Spam and scam protection API covering the business partner reputation surface (register businesses and phones, query reputation), spammer and profile-phone caches distributed as country-specific gzipp
  name: Hiya Protect API
  slug: hiya-protect-api
- description: Audio-based authenticity, identity, and voiceprint verification API for detecting deepfakes and synthetic voices, managing audios, identities, identity/message/authenticity verifications, API keys, or
  name: Hiya Audio Intelligence API
  slug: hiya-audio-intelligence-api
- description: AI voice assistant and call management API for call logs, contacts, relations, user accounts and preferences, notification tokens, call feedback, assistant voices, number profiles, and a live-calls we
  name: Hiya AI Voice Platform API
  slug: hiya-ai-voice-platform-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://hiya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hiya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hiya.com/docs/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hiya.com/docs/getting-started/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hiya.com/docs/getting-started/introduction
- group: docs
  title: ''
  type: Guides
  url: https://developer.hiya.com/docs/guides/voice-protection/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.hiya.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://hiya.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hiyainc
- group: operate
  title: ''
  type: Support
  url: https://hiya.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiya.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiya.com/terms-of-service
- group: build
  title: ''
  type: MobileSDK
  url: https://developer.hiya.com/docs/mobile-sdk-docs/getting-started
- group: auth
  href: https://artifacts.apis.io/hiya/authentication/hiya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiya-authentication.yml
- group: design
  href: https://artifacts.apis.io/hiya/conventions/hiya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hiya-conventions.yml
- group: design
  href: https://artifacts.apis.io/hiya/lifecycle/hiya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hiya-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hiya/changelog/hiya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hiya-changelog.yml
- group: start
  href: https://artifacts.apis.io/hiya/sandbox/hiya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hiya-sandbox.yml
- group: build
  href: https://artifacts.apis.io/hiya/packages/hiya-packages.yml
  title: ''
  type: Packages
  url: packages/hiya-packages.yml
- group: build
  href: https://artifacts.apis.io/hiya/packages/hiya-packages.yml
  title: ''
  type: SDKs
  url: packages/hiya-packages.yml
- group: auth
  href: https://artifacts.apis.io/hiya/security/hiya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hiya/llms/hiya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiya-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hiya/terms/hiya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hiya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hiya/privacy/hiya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hiya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hiya/eligibility/hiya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hiya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hiya/ai-preferences/hiya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hiya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hiya/data-license/hiya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hiya-data-license.yml
created: '2026-07-17'
description: 'Hiya is an AI-native voice security company that blocks spam, fraud, and deepfake calls at network scale for mobile operators, enterprises, and consumers. Its developer platform exposes several REST APIs: Hiya Connect for branded outbound calling (registering originating numbers, managing branded phone numbers, logos, and managed brands), Hiya Protect for spam and scam reputation (business partner reputation submission, spammer and profile-phone caches, and voice scam protection reporting), Hiya Audio Intelligence for audio-based authenticity, identity, and voiceprint verification (deepfake and synthetic-voice detection), and the Hiya AI Voice Platform for call logs, contacts, relations, notifications, and an AI voice assistant. APIs are served over HTTPS from api.hiya.com with HTTP Basic authentication using an App ID and App Secret (bearer tokens for Audio Intelligence), plus iOS and Android mobile SDKs for embedding caller ID and protection in apps.'
image: https://developer.hiya.com/img/logo.svg
layout: provider
modified: '2026-07-19'
name: Hiya
nav: Providers
network: true
overview: 'Hiya is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice Security, Caller ID, Branded Calling, and Spam Protection.


  Hiya''s developer surface includes documentation, API reference, getting-started guide, changelog, engineering blog, support, authentication, and 20 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.4
      score: 12.6
      weight: 0.15
    base: 30.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 29.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hiya/hiya-2026-07-25T221307.png
security:
- kind: authentication
  name: Hiya Authentication
  slug: hiya-authentication
  summary_line: http-basic/http-bearer · 2 schemes
- kind: domain-security
  name: Hiya Domain Security
  slug: hiya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hiya
tags:
- Company
- Voice Security
- Caller ID
- Branded Calling
- Spam Protection
- Scam Protection
- Deepfake Detection
- Voice Authentication
- Telecommunications
- Call Analytics
website: https://hiya.com/
---
