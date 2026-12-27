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
  href: https://artifacts.apis.io/sajilni/security/sajilni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sajilni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sajilni.com
- group: start
  title: ''
  type: Portal
  url: https://business.sajilni.com
- group: commercial
  title: ''
  type: Pricing
  url: https://business.sajilni.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://business.sajilni.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.sajilni.com/user/login.html
- group: operate
  title: ''
  type: Support
  url: https://business.sajilni.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.sajilni.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://business.sajilni.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/sajilni/terms/sajilni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sajilni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sajilni/privacy/sajilni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sajilni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sajilni/eligibility/sajilni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sajilni-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sajilni/data-license/sajilni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sajilni-data-license.yml
created: '2026-07-17'
description: Sajilni is a Middle East / MENA event ticketing and event-management platform built for organizers who care about data and branding. Organizers use it to create events, design branded registration pages, sell and scan tickets, manage seating and booths, run promo/discount codes, collect payments, and analyze attendee data. The consumer-facing site is sajilni.com with an organizer/business portal at business.sajilni.com; the platform is a Java/Spring web application with an internal authentication service at auth.sajilni.com. As of this enrichment pass Sajilni publishes no public API, developer portal, OpenAPI, or webhook surface, so this profile captures the company identity, commercial pages, and a live domain-security probe rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sajilni.png
layout: provider
modified: '2026-07-21'
name: Sajilni
nav: Providers
network: true
overview: 'Sajilni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Event Management, Ticketing, and Event Registration.


  Sajilni''s developer surface includes developer portal, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sajilni/sajilni-2026-09-02T154318.png
security:
- kind: domain-security
  name: Sajilni Domain Security
  slug: sajilni-domain-security
  summary_line: TLSv1.2 · DMARC
slug: sajilni
tags:
- Company
- Event
- Event Management
- Ticketing
- Event Registration
- Payments
- MENA
- Middle East
website: https://sajilni.com
---
