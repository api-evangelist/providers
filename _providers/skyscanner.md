---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.skyscanner.com/blog
- group: auth
  href: https://artifacts.apis.io/skyscanner/security/skyscanner-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skyscanner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skyscanner/security/skyscanner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyscanner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skyscanner.net
- group: company
  title: ''
  type: Partners
  url: https://www.partners.skyscanner.net/
- group: other
  title: ''
  type: TravelAPI
  url: https://www.partners.skyscanner.net/product/travel-api
- group: other
  title: ''
  type: AffiliateProgramme
  url: https://www.partners.skyscanner.net/product/affiliates
- group: other
  title: ''
  type: DistributionNetwork
  url: https://www.partners.skyscanner.net/product/distribution
- group: docs
  title: ''
  type: DeveloperDocs
  url: https://developers.skyscanner.net/docs/intro
- group: other
  title: ''
  type: ApplyForTravelAPI
  url: https://www.partners.skyscanner.net/contact/travel-api
- group: start
  title: ''
  type: SupportPortal
  url: https://skyscannerpartnersupport.zendesk.com/hc/en-us/
- group: operate
  title: ''
  type: SelfServeHelpCentre
  url: https://www.partners.skyscanner.net/self-serve-help-centre
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Skyscanner
- group: other
  title: ''
  type: EngineeringPrinciples
  url: https://github.com/Skyscanner/engineering-principles
- group: other
  title: ''
  type: Backpack
  url: https://backpack.github.io/
- group: other
  title: ''
  type: Company
  url: https://www.skyscanner.net/media
- group: company
  title: ''
  type: Careers
  url: https://www.skyscanner.net/jobs
- group: other
  title: ''
  type: ParentCompany
  url: https://www.trip.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Skyscanner
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skyscanner
created: '2026-05-25'
description: Skyscanner is an Edinburgh, Scotland–headquartered global travel marketplace that helps travellers compare flights, hotels, and car hire across hundreds of airlines, hotel providers, and online travel agents. Founded in 2003 and acquired by Trip.com Group (formerly Ctrip) in 2016, Skyscanner operates the consumer site skyscanner.net and a B2B partner programme that powers travel search experiences for third-party publishers and apps. The Skyscanner Travel APIs — Flights Live Prices, Flights Indicative Prices, Hotels Live Prices, Hotels Indicative Prices, Hotels Content, Hotels Reviews, Car Hire Live Prices, Car Hire Indicative Prices, Car Hire Agents, plus utility services for Culture, Geo, Autosuggest, and Carriers — are gated behind a partner application process and exposed only to approved partners with significant audience scale; full API documentation, base URLs, and OpenAPI specifications are published inside the partner portal rather than on the public developer site.
  Alongside the Travel APIs, Skyscanner runs an Affiliate Programme (commission on referred bookings) and a Distribution Network connecting airlines, hotel providers, car-hire suppliers, and OTAs to its 160M+ monthly users. Its public GitHub organisation is best known for the Backpack design system and for open-source infrastructure tooling such as cfripper and turbolift, rather than for SDKs against the Travel APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skyscanner.png
layout: provider
modified: '2026-10-06'
name: Skyscanner
nav: Providers
network: true
overview: 'Skyscanner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Travel Search, Flights, Hotels, and Car Hire.


  Skyscanner''s developer surface includes engineering blog, GitHub presence, and 18 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skyscanner/skyscanner-2026-06-20T194018.png
security:
- kind: domain-security
  name: Skyscanner Domain Security
  slug: skyscanner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skyscanner Vulnerability Disclosure
  slug: skyscanner-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: skyscanner
tags:
- Travel
- Travel Search
- Flights
- Hotels
- Car Hire
- Metasearch
- Affiliates
- Distribution
- Online Travel Agency
- Trip.com Group
website: https://www.skyscanner.net
---
