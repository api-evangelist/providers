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
  url: https://sportwey.com
- group: commercial
  title: ''
  type: Pricing
  url: https://sportwey.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sportwey.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportwey.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportwey.com/privacy
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sportwey.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sportwey.com
- group: start
  title: ''
  type: SignUp
  url: https://app.sportwey.com
- group: design
  href: https://artifacts.apis.io/sportwey/lifecycle/sportwey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sportwey-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sportwey/security/sportwey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportwey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sportwey/terms/sportwey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sportwey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sportwey/privacy/sportwey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sportwey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sportwey/eligibility/sportwey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sportwey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sportwey/ai-preferences/sportwey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sportwey-ai-preferences.yml
created: '2026-07-17'
description: Sportwey is a Mexican SaaS platform that digitizes and automates the operations of sports organizations across multiple segments — tournaments and leagues, training academies, and sports facilities. It provides team management, scheduling, results and statistics, attendance and membership tracking, payments, class scheduling, court and field reservations, and referee coordination. The company reports more than 10,000 organizers and 2.3 million players using the platform, delivered through dedicated player and referee apps and a manager back office. Sportwey is a portfolio company of 500 Global. As of this enrichment pass it publishes no public API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportwey.png
layout: provider
modified: '2026-07-21'
name: Sportwey
nav: Providers
network: true
overview: 'Sportwey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Tournaments, League, and Sports Management.


  Sportwey''s developer surface includes pricing, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sportwey/sportwey-2026-09-02T160551.png
security:
- kind: domain-security
  name: Sportwey Domain Security
  slug: sportwey-domain-security
  summary_line: TLSv1.2 · DMARC
slug: sportwey
tags:
- Company
- Sports
- Tournaments
- League
- Sports Management
- Software-as-a-Service
- Facilities
- Academies
- Payments
- Mexico
website: https://sportwey.com
---
