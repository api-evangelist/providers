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
  type: BlogRSS
  url: https://www.carmoola.co.uk/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/carmoola/security/carmoola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carmoola-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carmoola.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.carmoola.co.uk/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.carmoola.co.uk/blog
- group: operate
  title: ''
  type: Support
  url: https://www.carmoola.co.uk/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://customer.carmoola.co.uk/login
- group: start
  title: ''
  type: Login
  url: https://customer.carmoola.co.uk/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carmoola.co.uk/legal/terms-conditions-website
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carmoola.co.uk/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.carmoola.co.uk/careers
- group: commercial
  href: https://artifacts.apis.io/carmoola/terms/carmoola-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carmoola-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carmoola/privacy/carmoola-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carmoola-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carmoola/eligibility/carmoola-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carmoola-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carmoola/data-license/carmoola-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carmoola-data-license.yml
created: '2026-07-17'
description: Carmoola is a UK-based, mobile-first car finance platform that lets consumers get a pre-approved budget in minutes through its app, then pay dealers or private sellers directly with a virtual card. It offers Hire Purchase (HP) and Personal Contract Purchase (PCP) financing, soft credit checks that do not affect the applicant's score, flexible repayment terms, and the ability to refinance an existing car loan. Carmoola is authorised and regulated by the UK Financial Conduct Authority (FCA) and is backed by investors including QED Investors. This profile was surfaced as a QED Investors portfolio company and enriched by the API Evangelist pipeline; Carmoola operates a consumer app rather than a public developer API.
image: https://www.carmoola.co.uk/hubfs/carmoola-logo.svg
layout: provider
modified: '2026-10-06'
name: Carmoola
nav: Providers
network: true
overview: 'Carmoola is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Automotive, Car Finance, and Lending.


  Carmoola''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/carmoola/carmoola-2026-07-25T204623.png
security:
- kind: domain-security
  name: Carmoola Domain Security
  slug: carmoola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carmoola
tags:
- Company
- Fintech
- Automotive
- Car Finance
- Lending
- Consumer Credit
- United Kingdom
- Mobile App
website: https://www.carmoola.co.uk/
---
