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
  href: https://artifacts.apis.io/flightfox/security/flightfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightfox-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flightfox/llms/flightfox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightfox-llms.txt
- group: company
  title: ''
  type: Website
  url: https://flightfox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://flightfox.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flightfox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://flightfox.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.flightfox.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightfox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightfox.com/terms
- group: commercial
  href: https://artifacts.apis.io/flightfox/terms/flightfox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flightfox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flightfox/privacy/flightfox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flightfox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flightfox/eligibility/flightfox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flightfox-eligibility.yml
created: '2026-07-17'
description: Flightfox is a managed travel platform for complex group travel, headquartered in Boulder, Colorado. It helps educational institutions, humanitarian and faith-based organizations, and corporate teams book and manage flights, hotels, and ground travel through a combination of self-serve booking software and 24/7 human travel-agent support. Flightfox emphasizes lowest-fare guarantees, bulk and group booking discounts, real-time flight tracking and travel alerts, branded booking pages, and custom reporting including CO2 emissions and flight manifests. The company was originally a Y Combinator and a16z-backed crowdsourced flight-search marketplace and has since pivoted to full-service managed group travel. It does not currently publish a public developer API, SDKs, or developer documentation.
image: https://cdn.prod.website-files.com/6593c83ac996e820951427d6/65df9f40b5b47228def5b846_webclip.png
layout: provider
modified: '2026-07-19'
name: Flightfox
nav: Providers
network: true
overview: 'Flightfox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Booking, and Group Travel.


  Flightfox''s developer surface includes pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.5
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
screenshot: https://apis.io/screenshots/flightfox/flightfox-2026-07-25T214756.png
security:
- kind: domain-security
  name: Flightfox Domain Security
  slug: flightfox-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flightfox
tags:
- Company
- Travel
- Flights
- Booking
- Group Travel
- Corporate Travel
- Travel Management
website: https://flightfox.com
---
