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
  url: https://www.silverrailtech.com
- group: operate
  title: ''
  type: Support
  url: https://www.silverrailtech.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.silverrailtech.com/resources/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silverrailtech.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silverrailtech
- group: auth
  href: https://artifacts.apis.io/silverrail/security/silverrail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverrail-domain-security.yml
- group: other
  href: https://artifacts.apis.io/silverrail/eligibility/silverrail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silverrail-eligibility.yml
created: '2026-07-17'
description: SilverRail Technologies is a rail technology company that powers global rail ecommerce and distribution. Its platform spans journey planning, ticketing, and onboard information, aiming to transform the rail experience for travelers while making rail retail easier and more profitable for operators, travel agencies, and distributors. SilverRail connects rail carriers and sellers so rail inventory can be searched, booked, and ticketed across markets. The company was surfaced in the API Evangelist network as a portfolio company of Accel and Canaan Partners. As of this enrichment pass SilverRail runs a corporate marketing site (Next.js) but publishes no public developer portal, API reference, OpenAPI specification, SDKs, or /.well-known discovery documents; its API and distribution capabilities appear to be delivered through partner/enterprise integration rather than a self-serve public API.
image: https://cdn.sanity.io/images/cgzuzjbk/production/4ca055ec9b6a1907697142b32ac142b8dddd71e6-1200x630.png
layout: provider
modified: '2026-07-21'
name: SilverRail
nav: Providers
network: true
overview: 'SilverRail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Rail, Transportation, and Ticketing.


  SilverRail''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silverrail/silverrail-2026-09-02T155515.png
security:
- kind: domain-security
  name: SilverRail Domain Security
  slug: silverrail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silverrail
tags:
- Company
- Travel
- Rail
- Transportation
- Ticketing
- Distribution
- E-Commerce
- Booking
website: https://www.silverrailtech.com
---
