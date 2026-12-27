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
  url: https://handup.org/press
- group: company
  title: ''
  type: Website
  url: https://handup.org
- group: company
  title: ''
  type: About
  url: https://handup.org/about
- group: start
  title: ''
  type: GettingStarted
  url: https://handup.org/howitworks
- group: operate
  title: ''
  type: Support
  url: https://handup.org/faq
- group: company
  title: ''
  type: Blog
  url: https://blog.handup.org/
- group: start
  title: ''
  type: SignUp
  url: https://handup.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://handup.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handup.org/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/handup
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/handup
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/handup.us
- group: auth
  href: https://artifacts.apis.io/handup/security/handup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/handup/terms/handup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/handup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/handup/privacy/handup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/handup/eligibility/handup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/handup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/handup/ai-preferences/handup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/handup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/handup/data-license/handup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/handup-data-license.yml
created: '2026-07-17'
description: HandUp is a San Francisco-based public-benefit crowdfunding platform that makes giving to nonprofit organizations and the people they serve easy, secure, and transparent. Launched in 2013 and backed by 500 Global and Version One Ventures, HandUp partners with 501(c)(3) nonprofits whose mission is to serve people experiencing poverty and homelessness. Donors give directly to individual campaigns or to pooled funds such as the National Fund and the HandUp Fund; partner nonprofits then distribute the donations to cover basics like food, clothing, and housing, and report progress and metrics back to donors.
image: https://s3.amazonaws.com/handup-static/img/social/social_image.jpg
layout: provider
modified: '2026-10-06'
name: HandUp
nav: Providers
network: true
overview: 'HandUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crowdfunding, Non-Profit, Donations, and Philanthropy.


  HandUp''s developer surface includes engineering blog, getting-started guide, support, signup flow, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handup/handup-2026-07-25T220730.png
security:
- kind: domain-security
  name: HandUp Domain Security
  slug: handup-domain-security
  summary_line: TLSv1.3
slug: handup
tags:
- Company
- Crowdfunding
- Non-Profit
- Donations
- Philanthropy
- Fundraising
- Homelessness
- Poverty
- Social Impact
website: https://handup.org
---
