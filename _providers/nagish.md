---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://rylo.com/post/rss.xml
- group: auth
  href: https://artifacts.apis.io/nagish/security/nagish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nagish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rylo.com/
- group: company
  title: ''
  type: Blog
  url: https://rylo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://rylo.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.rylo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rylo.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rylo.com/legal/terms
- group: commercial
  href: https://artifacts.apis.io/nagish/terms/nagish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nagish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nagish/privacy/nagish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nagish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nagish/eligibility/nagish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nagish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nagish/ai-preferences/nagish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nagish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nagish/data-license/nagish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nagish-data-license.yml
created: '2026-07-17'
description: Nagish (now operating as Rylo, following an $85M raise and rebrand) is a free phone-call captioning and live-transcription service for people who are Deaf, hard of hearing, or have a speech disability. Originally launched as the Nagish app (talknagish.com), the FCC-certified service delivers real-time captions on incoming and outgoing calls, in-person Live Transcribe, voicemail captioning, 50+ language support, and AI-powered quick replies, with transcripts kept private on-device. It is a consumer mobile/telecom product and publishes no public API, SDK, or developer portal. Backed by Canaan Partners and Techstars; profiled in the API Evangelist network as a company lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nagish.png
layout: provider
modified: '2026-10-06'
name: Nagish
nav: Providers
network: true
overview: 'Nagish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, Captioning, Transcription, and Telecommunications.


  Nagish''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nagish/nagish-2026-08-07T184607.png
security:
- kind: domain-security
  name: Nagish Domain Security
  slug: nagish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nagish
tags:
- Company
- Accessibility
- Captioning
- Transcription
- Telecommunications
- Deaf and Hard of Hearing
- Consumer App
website: https://rylo.com/
---
