---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/astrologytamil-com/hosts/astrologytamil-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astrologytamil-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/astrologytamil-com/security/astrologytamil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrologytamil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astrologytamil.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrologytamil.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrologytamil.com/terms
- group: operate
  title: ''
  type: Support
  url: https://astrologytamil.com/contact
- group: commercial
  href: https://artifacts.apis.io/astrologytamil-com/terms/astrologytamil-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrologytamil-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrologytamil-com/privacy/astrologytamil-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrologytamil-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrologytamil-com/eligibility/astrologytamil-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrologytamil-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astrologytamil-com/ai-preferences/astrologytamil-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astrologytamil-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/astrologytamil-com/data-license/astrologytamil-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astrologytamil-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: The site provides astrology tools but does not expose any public API documentation or machine‑readable contract.
  evidence:
  - status: 200
    url: https://astrologytamil.com/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: AstrologyTamil.com offers free Tamil astrology services in English, providing Jathagam (birth chart), daily Rasi Palan (horoscope), and marriage Porutham compatibility checks. Powered by the Swiss Ephemeris, the platform serves the global Tamil community with detailed explanations, multilingual support, and optional consultations with professional astrologers.
image: https://astrologytamil.com/static/favicon.ico
layout: provider
modified: '2026-11-01'
name: AstrologyTamil.com
nav: Providers
network: true
overview: 'AstrologyTamil.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Tamil, Horoscope, Birth Chart, and Compatibility.


  AstrologyTamil.com''s developer surface includes support and 10 more developer resources.'
plans:
- name: AstrologyTamil.com Plans Pricing
  plan_count: 0
  slug: astrologytamil-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: AstrologyTamil.com Rate Limits
  slug: astrologytamil-com-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.99
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrologytamil-com/astrologytamil-com-2026-12-08T193115.png
security:
- kind: authentication
  name: AstrologyTamil.com Authentication
  slug: astrologytamil-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AstrologyTamil.com Domain Security
  slug: astrologytamil-com-domain-security
  summary_line: TLSv1.3
slug: astrologytamil-com
tags:
- Astrology
- Tamil
- Horoscope
- Birth Chart
- Compatibility
website: https://astrologytamil.com/
---
