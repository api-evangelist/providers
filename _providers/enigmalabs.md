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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/enigmalabs/security/enigmalabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enigmalabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enigmalabs.io/
- group: company
  title: ''
  type: Blog
  url: https://enigmalabs.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enigmalabs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enigmalabs.io/privacy
- group: company
  title: ''
  type: About
  url: https://enigmalabs.io/about
- group: company
  title: ''
  type: Careers
  url: https://enigmalabs.io/careers
- group: commercial
  href: https://artifacts.apis.io/enigmalabs/terms/enigmalabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enigmalabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enigmalabs/privacy/enigmalabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enigmalabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enigmalabs/eligibility/enigmalabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enigmalabs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enigmalabs/ai-preferences/enigmalabs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enigmalabs-ai-preferences.yml
created: '2026-07-17'
description: Enigma Labs operates a crowdsourced platform for reporting, tracking, and analyzing unidentified aerial phenomena (UAP) and UFO sightings, positioning itself as a destination for UFO sighting alerts and aerial intelligence. Through a mobile app (iOS and Google Play) and a web platform with a map interface and sighting-submission flow, a global community of sky watchers contributes reports that the company enriches with data science, machine-learning analysis, real-time alerts, and historical context. Enigma Labs reports over 57,000 sightings, more than 570,000 sky watchers, and around 2,000 high-signal UAP events, and has been featured by NBC News, PBS Nova, Scientific American, The Guardian, and The New Yorker. It is a portfolio company of Kindred Ventures. No public API, developer portal, or developer documentation was found during enrichment; this profile captures the company's public web presence as a consumer-facing product rather than an API provider.
image: https://enigmalabs.io/wordmark.svg
layout: provider
modified: '2026-07-19'
name: Enigmalabs
nav: Providers
network: true
overview: 'Enigmalabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UAP, UFO, Aerial Intelligence, and Crowdsourcing.


  Enigmalabs'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enigmalabs/enigmalabs-2026-07-25T213403.png
security:
- kind: domain-security
  name: Enigmalabs Domain Security
  slug: enigmalabs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: enigmalabs
tags:
- Company
- UAP
- UFO
- Aerial Intelligence
- Crowdsourcing
- Mobile App
- Consumer
- Data Science
website: https://enigmalabs.io/
---
