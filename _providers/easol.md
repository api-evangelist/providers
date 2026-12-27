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
- group: company
  title: ''
  type: Website
  url: https://www.easol.com
- group: commercial
  title: ''
  type: Pricing
  url: https://easol.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://easol.com/muse
- group: operate
  title: ''
  type: Support
  url: https://support.easol.com/
- group: start
  title: ''
  type: Login
  url: https://myeasol.com/
- group: start
  title: ''
  type: SignUp
  url: https://easol.com/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easol.com/creator-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easol.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.easol.com/
- group: design
  href: https://artifacts.apis.io/easol/lifecycle/easol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easol-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/easol/security/easol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easol-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/easol/terms/easol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easol/privacy/easol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easol/eligibility/easol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easol/ai-preferences/easol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easol/data-license/easol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easol-data-license.yml
created: '2026-07-17'
description: Easol is an experience commerce platform for creators of festivals, adventure and travel operators, entertainment venues, and multi-day events. Its all-in-one system combines a branded website builder, booking and ticketing, packages and upsells, global payments and on-site POS, marketing and CRM, operations analytics, AI support agents, and creator capital/funding, letting experience businesses move beyond rigid legacy ticketing systems and sell and scale on their own platform. Plans range from Easol Stride (from $250/month) to a custom-priced Easol Pro tier. Easol does not currently publish a public developer API, OpenAPI specification, or developer portal; this profile captures its public commercial, support, security, and status surfaces, and is backed by Tiger Global.
image: https://easol.com/wp-content/uploads/2025/06/cropped-favicon-192x192.png
layout: provider
modified: '2026-07-18'
name: Easol
nav: Providers
network: true
overview: 'Easol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Experience Commerce, Ticketing, and Booking.


  Easol''s developer surface includes pricing, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easol/easol-2026-08-07T164642.png
security:
- kind: domain-security
  name: Easol Domain Security
  slug: easol-domain-security
  summary_line: TLSv1.3 · DMARC
slug: easol
tags:
- Company
- Software-as-a-Service
- Experience Commerce
- Ticketing
- Booking
- Payments
- Event
- Travel
- CRM
website: https://www.easol.com
---
