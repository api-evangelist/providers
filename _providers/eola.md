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
  url: https://eola.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://eola.co/business/pricing
- group: company
  title: ''
  type: Blog
  url: https://eola.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eola.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eola.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://eola.co/business/contact
- group: start
  title: eola Academy
  type: GettingStarted
  url: https://eola.co/academy
- group: start
  title: Request a demo
  type: SignUp
  url: https://business.eola.co/page/request-a-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eola
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eola.co/
- group: design
  href: https://artifacts.apis.io/eola/lifecycle/eola-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eola-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/eola/security/eola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eola-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eola/terms/eola-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eola-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eola/privacy/eola-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eola-privacy-policy.yml
created: '2026-07-17'
description: 'eola is a London-based online booking and business-management platform for the activity and leisure industry. It gives tour operators, surf and watersports schools, outdoor activity centres, adventure and winter-sports providers, course and rental businesses, and multi-site operators a single system to sell experiences and run their operations. The platform covers online and onsite point-of-sale bookings, a product builder for activities, memberships, class passes and rentals, instructor and resource scheduling, online waivers and questionnaires with AI checking, payments and reconciliation, marketing tools (discount codes, credit vouchers, review links, branded multi-language emails), reporting and analytics, an activity marketplace, and eola AI features. eola is backed by Techstars. It operates as a closed SaaS product: bookings are embedded via a first-party booking widget and business dashboard rather than a documented public developer API.'
image: https://cdn.builder.io/api/v1/image/assets%2F96a8cd086730462e8a11cf63b0a56c86%2F809aa982c6f2435e8ed06490b61642df
layout: provider
modified: '2026-07-19'
name: eola
nav: Providers
network: true
overview: 'eola is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Booking, Reservations, Activities, and Leisure.


  eola''s developer surface includes pricing, engineering blog, support, getting-started guide, signup flow, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eola/eola-2026-07-25T213500.png
security:
- kind: domain-security
  name: eola Domain Security
  slug: eola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eola
tags:
- Company
- Booking
- Reservations
- Activities
- Leisure
- Experience
- Tours
- Water Sports
- Payments
- Software-as-a-Service
website: https://eola.co/
---
