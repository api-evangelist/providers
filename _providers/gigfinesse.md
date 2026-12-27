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
  href: https://artifacts.apis.io/gigfinesse/security/gigfinesse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigfinesse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gigfinesse.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gigfinesse.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.gigfinesse.com
- group: start
  title: ''
  type: SignUp
  url: https://artist.gigfinesse.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gigfinesse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gigfinesse.com/privacy
- group: commercial
  href: https://artifacts.apis.io/gigfinesse/terms/gigfinesse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gigfinesse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gigfinesse/privacy/gigfinesse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gigfinesse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gigfinesse/eligibility/gigfinesse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gigfinesse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gigfinesse/ai-preferences/gigfinesse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gigfinesse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gigfinesse/data-license/gigfinesse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gigfinesse-data-license.yml
created: '2026-07-17'
description: GigFinesse is a live-entertainment talent booking platform that connects hospitality venues — hotels, restaurants, bars, and clubs — with musicians, DJs, and performing artists. Venues discover and book vetted talent and manage contracts, insurance, scheduling, and payments through a centralized dashboard, while artists gain access to consistent, recurring gig opportunities. Clients include premium hospitality brands such as St. Regis, The Ritz-Carlton, Fairmont Hotels, and Hard Rock Hotel. GigFinesse is backed by Bessemer Venture Partners. No public developer API is published as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gigfinesse.png
layout: provider
modified: '2026-07-19'
name: GigFinesse
nav: Providers
network: true
overview: 'GigFinesse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Live Entertainment, Talent Booking, and Hospitality.


  GigFinesse''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigfinesse/gigfinesse-2026-07-25T215807.png
security:
- kind: domain-security
  name: GigFinesse Domain Security
  slug: gigfinesse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigfinesse
tags:
- Company
- Vertical Software
- Live Entertainment
- Talent Booking
- Hospitality
- Music
- Marketplace
website: https://www.gigfinesse.com/
---
