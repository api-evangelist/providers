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
  href: https://artifacts.apis.io/helloworld-travel/security/helloworld-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloworld-travel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloworldlimited.com.au/
- group: company
  title: ''
  type: ConsumerWebsite
  url: https://www.helloworld.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helloworld-com-au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloworldlimited.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.helloworldlimited.com.au/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://policies.helloworldlimited.com.au/cookies-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.helloworldlimited.com.au/investors/
- group: other
  title: ''
  type: AnnualReports
  url: https://www.helloworldlimited.com.au/annual-reports/
- group: operate
  title: ''
  type: Contact
  url: https://www.helloworldlimited.com.au/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.helloworldlimited.com.au/feed/
- group: company
  title: ''
  type: About
  url: https://www.helloworldlimited.com.au/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.helloworldlimited.com.au/careers/
- group: company
  title: ''
  type: Partners
  url: https://www.helloworldlimited.com.au/franchisees/
- group: other
  title: ''
  type: Announcements
  url: https://www.helloworldlimited.com.au/asx-announcements/
- group: agent
  href: https://artifacts.apis.io/helloworld-travel/well-known/helloworld-travel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helloworld-travel-well-known.yml
- group: design
  href: https://artifacts.apis.io/helloworld-travel/conformance/helloworld-travel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helloworld-travel-conformance.yml
- group: design
  href: https://artifacts.apis.io/helloworld-travel/lifecycle/helloworld-travel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/helloworld-travel-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/helloworld-travel/llms/helloworld-travel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helloworld-travel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/helloworld-travel/terms/helloworld-travel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helloworld-travel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helloworld-travel/privacy/helloworld-travel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helloworld-travel-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/helloworld-travel/data-license/helloworld-travel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helloworld-travel-data-license.yml
created: '2026-07-28'
description: 'Helloworld Travel Limited (ASX: HLO) is an Australian travel distribution group headquartered in Sydney, operating retail agency networks, corporate travel, wholesale packaging, air ticket consolidation and inbound tour operations across Australia, New Zealand, Fiji and Europe with more than 700 staff and over 2,700 retail members. It sits on the demand side of the travel distribution chain — an aggregator and reseller of third-party air, hotel and land content rather than an inventory owner — reaching travellers through its member agencies and reaching air supply through GDS-based consolidation and ticketing (Air Tickets, Express Tickets, SmartTickets). Its API posture is closed. There is no public developer portal, no OpenAPI, Swagger, AsyncAPI or Postman artifact, and no machine-readable contract of any kind. Every trade system is behind an agent login — ReadyRooms (B2B hotel and activity booking), AOTonline.net (inbound trade booking engine), Air Tickets and Express Tickets.
  A developer host is provisioned at developer.readyrooms.com.au but returns HTTP 401 with a Basic auth challenge on every path probed, so access is partner-only. There is no published exit path — the only documented way to get data back is a Privacy Act access request to the Helloworld Privacy Officer.'
image: https://www.helloworldlimited.com.au/wp-content/uploads/2018/10/helloworld_limited_favicon.png
layout: provider
modified: '2026-07-28'
name: Helloworld Travel
nav: Providers
network: true
overview: 'Helloworld Travel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Australia, New Zealand, Travel Agency, and Distribution.


  Helloworld Travel''s developer surface includes engineering blog and 21 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 12.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helloworld-travel/helloworld-travel-2026-08-07T170103.png
security:
- kind: domain-security
  name: Helloworld Travel Domain Security
  slug: helloworld-travel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: helloworld-travel
tags:
- Travel
- Australia
- New Zealand
- Travel Agency
- Distribution
- Corporate Travel
- Wholesale
- Hotels
- Booking
- Air Consolidation
- Inbound Tourism
- Tour Operator
website: https://www.helloworldlimited.com.au/
---
