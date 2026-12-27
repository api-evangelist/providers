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
  url: https://www.lower.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lower.com/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/lower/security/lower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lower.com/
- group: company
  title: ''
  type: Blog
  url: https://www.lower.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.lower.com/faqs
- group: start
  title: ''
  type: Login
  url: https://home.lower.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lower.com/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lower.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/lower/terms/lower-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lower-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lower/privacy/lower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lower-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lower/eligibility/lower-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lower-eligibility.yml
created: '2026-07-17'
description: 'Lower is a U.S. direct-to-consumer mortgage lender and servicer (Lower, LLC, NMLS #1124061) offering home purchase loans, refinancing, and home equity products including conventional, FHA, VA, jumbo, and adjustable-rate mortgages, HELOCs, and cash-out options. Lower operates a mobile-first application experience with dedicated loan officers and conducts business in 47 states plus the District of Columbia. It was surfaced as a portfolio company of Accel and added to the API Evangelist network. Lower publishes no public developer portal, API documentation, or machine-readable API surface at this time; this profile captures its public web, legal, and domain-security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lower.png
layout: provider
modified: '2026-10-06'
name: Lower
nav: Providers
network: true
overview: 'Lower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Mortgage, Lending, and Home Loans.


  Lower''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lower/lower-2026-07-25T225619.png
security:
- kind: domain-security
  name: Lower Domain Security
  slug: lower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lower
tags:
- Company
- Services
- Mortgage
- Lending
- Home Loans
- Refinance
- Home Equity
- Real Estate
- Fintech
website: https://www.lower.com/
---
