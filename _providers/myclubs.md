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
  url: https://www.myclubs.com/at/de/blog/
- group: auth
  href: https://artifacts.apis.io/myclubs/security/myclubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myclubs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myclubs.com/at/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myclubs.com/at/en/prices/
- group: operate
  title: ''
  type: Support
  url: https://www.myclubs.com/at/en/customer-service/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.myclubs.com/at/en/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myclubs.com/at/en/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myclubs.com/at/en/data-protection/
- group: commercial
  href: https://artifacts.apis.io/myclubs/terms/myclubs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myclubs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myclubs/privacy/myclubs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myclubs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/myclubs/eligibility/myclubs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myclubs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/myclubs/data-license/myclubs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/myclubs-data-license.yml
created: '2026-07-17'
description: Myclubs is a Vienna- and Zurich-based digital sports membership company, founded in 2014 by Tobias Homberger, that gives members flexible access to a network of more than 1,200 sports and fitness providers across Austria and Switzerland through a single subscription. One membership covers over 35 sport and activity types and more than 10,000 bookable workouts per week, from gyms and yoga studios to tennis, boxing and cross training. Myclubs also runs a corporate fitness program used by over 300 employers as an employee benefit. The company was acquired by Urban Sports Club in August 2024 and is a portfolio company of Speedinvest. Myclubs is a consumer-facing membership brand and does not publish a public developer portal, API documentation, or machine-readable API specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myclubs.png
layout: provider
modified: '2026-10-06'
name: Myclubs
nav: Providers
network: true
overview: 'Myclubs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Sports, Membership, and Wellness.


  Myclubs'' developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myclubs/myclubs-2026-10-11T111344.png
security:
- kind: domain-security
  name: Myclubs Domain Security
  slug: myclubs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myclubs
tags:
- Company
- Fitness
- Sports
- Membership
- Wellness
- Corporate Fitness
- Health
- Subscription
website: https://www.myclubs.com/at/en/
---
