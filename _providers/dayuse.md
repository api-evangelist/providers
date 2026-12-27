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
- group: company
  title: ''
  type: Website
  url: https://www.dayuse.com/
- group: start
  title: ''
  type: Portal
  url: https://partners.dayuse.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.dayuse.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.dayuse.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dayuse.com/how-it-works
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dayuse.com/pages/dayuse/terms-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayuse.com/pages/dayuse/data-privacy
- group: company
  title: ''
  type: Blog
  url: https://www.dayuse.com/pages/newsroom
- group: start
  title: ''
  type: SignUp
  url: https://partners.dayuse.com/login
- group: auth
  href: https://artifacts.apis.io/dayuse/security/dayuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayuse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dayuse/terms/dayuse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dayuse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dayuse/privacy/dayuse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dayuse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dayuse/eligibility/dayuse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dayuse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dayuse/ai-preferences/dayuse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dayuse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dayuse/data-license/dayuse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dayuse-data-license.yml
created: '2026-07-17'
description: Dayuse is a global online marketplace for daytime hotel bookings, letting travelers reserve 3-to-5-star hotel rooms by the hour or for a microstay during the day rather than for an overnight stay, at discounts of up to 75% off the nightly rate. Founded in France in 2010, the platform connects consumers with more than 9,000 partner hotels across roughly 29 countries, with use cases spanning remote work, layovers, wellness and spa access, and privacy. Hoteliers join through the Dayuse partner network and manage daytime inventory via the partner portal. Dayuse is backed by Partech and is tracked in the API Evangelist network as a company profile; no public developer API is currently published, so this profile captures identity, partner surface, and domain-security posture only.
image: https://www.dayuse.com/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: Dayuse
nav: Providers
network: true
overview: 'Dayuse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Travel, Hospitality, and Hotels.


  Dayuse''s developer surface includes developer portal, support, getting-started guide, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.1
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
screenshot: https://apis.io/screenshots/dayuse/dayuse-2026-07-25T211450.png
security:
- kind: domain-security
  name: Dayuse Domain Security
  slug: dayuse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dayuse
tags:
- Company
- Marketplace
- Travel
- Hospitality
- Hotels
- Booking
- Reservations
- Day Use
- Microstay
- Consumer
website: https://www.dayuse.com/
---
