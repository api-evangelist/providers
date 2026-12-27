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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/good-eggs/security/good-eggs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-eggs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodeggs.com
- group: operate
  title: ''
  type: Support
  url: https://help.goodeggs.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodeggs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodeggs.com/terms/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goodeggs
- group: commercial
  href: https://artifacts.apis.io/good-eggs/terms/good-eggs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/good-eggs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/good-eggs/privacy/good-eggs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/good-eggs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/good-eggs/eligibility/good-eggs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/good-eggs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/good-eggs/data-license/good-eggs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/good-eggs-data-license.yml
created: '2026-07-17'
description: Good Eggs is an online grocery marketplace founded in 2011 that delivers "absurdly fresh" groceries, meal kits, and locally sourced food to homes across the West Coast of the United States, primarily the San Francisco Bay Area and Southern California. The company curates a marketplace of over 6,000 items from local farms, ranches, fisheries, and independent food makers, and operates its own fulfillment and same-day/next-day delivery logistics. Good Eggs is a consumer-facing e-commerce and delivery business; it maintains a verified public GitHub organization for its engineering open-source and internal tooling but does not publish a public developer API, SDK, or partner integration program. This profile was added to the API Evangelist network as a portfolio-company lead (GV, Index Ventures, Obvious Ventures) and enriched with the company's real public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/good-eggs.png
layout: provider
modified: '2026-07-19'
name: Good Eggs
nav: Providers
network: true
overview: 'Good Eggs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Grocery, Food Delivery, and E-Commerce.


  Good Eggs'' developer surface includes support and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/good-eggs/good-eggs-2026-07-25T220036.png
security:
- kind: domain-security
  name: Good Eggs Domain Security
  slug: good-eggs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: good-eggs
tags:
- Company
- Consumer
- Grocery
- Food Delivery
- E-Commerce
- Marketplace
- Logistics
- Local Food
website: https://www.goodeggs.com
---
