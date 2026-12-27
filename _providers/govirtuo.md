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
  type: Blog
  url: https://www.govirtuo.com/us/press
- group: auth
  href: https://artifacts.apis.io/govirtuo/security/govirtuo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govirtuo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.govirtuo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/govirtuo
- group: company
  title: ''
  type: Blog
  url: https://blog.govirtuo.com/
- group: operate
  title: ''
  type: Support
  url: https://www.govirtuo.com/us/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govirtuo.com/us/legal/general-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govirtuo.com/us/legal/privacy-policy
created: '2026-07-17'
description: 'Virtuo (govirtuo.com) is a Paris-based, next-generation car rental company founded in 2015 and backed by Balderton Capital. It replaces the traditional rental counter with a mobile app: customers book, unlock, and return premium connected vehicles (Mercedes, BMW, Audi, Peugeot, Renault, Toyota, Volkswagen and others) entirely from their phone, with delivery options, free cancellation, and 24/7 support across 100+ locations in Europe. Virtuo also runs a "Virtuo for Business" corporate program and has committed to offsetting 100% of trips and electrifying its fleet by 2030. Virtuo does not publish a public developer API or documentation surface; this profile captures the company''s public web properties and domain-security posture for the API Evangelist network.'
image: https://www.govirtuo.com/icon.png
layout: provider
modified: '2026-10-06'
name: Virtuo
nav: Providers
network: true
overview: 'Virtuo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Rental, Mobility, Travel, and Transportation.


  Virtuo''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/govirtuo/govirtuo-2026-07-25T220137.png
security:
- kind: domain-security
  name: Virtuo Domain Security
  slug: govirtuo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: govirtuo
tags:
- Company
- Car Rental
- Mobility
- Travel
- Transportation
- Automotive
- Fleet Management
- Mobile App
website: https://www.govirtuo.com/
---
