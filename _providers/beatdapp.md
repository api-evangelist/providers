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
  href: https://artifacts.apis.io/beatdapp/security/beatdapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beatdapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beatdapp.com
- group: company
  title: ''
  type: Blog
  url: https://beatdapp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beatdapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beatdapp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/beatdapp/terms/beatdapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beatdapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beatdapp/privacy/beatdapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beatdapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beatdapp/eligibility/beatdapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beatdapp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beatdapp/ai-preferences/beatdapp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beatdapp-ai-preferences.yml
created: '2026-07-17'
description: Beatdapp is a trust and safety operating system for digital platforms, providing AI-driven fraud detection and content integrity. Originally built to detect streaming fraud in the music industry, its platform now spans anomaly detection, customer due diligence, AI-generated music detection, account takeover detection, and recommendation systems across streaming, gaming, media, and marketplaces. The company reports analyzing 6T+ streams and 65T+ data points, with clients including Universal Music Group, iHeartRadio, Beatport, and SoundExchange. No public API, developer portal, or SDKs are published at this time.
image: https://beatdapp.com/icon.png
layout: provider
modified: '2026-07-18'
name: Beatdapp
nav: Providers
network: true
overview: 'Beatdapp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust and Safety, Fraud Prevention, Music Streaming, and Anomaly Detection.


  Beatdapp''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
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
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beatdapp/beatdapp-2026-07-25T202553.png
security:
- kind: domain-security
  name: Beatdapp Domain Security
  slug: beatdapp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beatdapp
tags:
- Company
- Trust and Safety
- Fraud Prevention
- Music Streaming
- Anomaly Detection
- Content Integrity
- AI Detection
- Account Security
website: https://beatdapp.com
---
