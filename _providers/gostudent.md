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
  url: https://www.gostudent.org/de-de/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gostudent.org/de-de/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/gostudent/security/gostudent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gostudent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gostudent.org/
- group: company
  title: ''
  type: Blog
  url: https://www.gostudent.org/en-gb/blog
- group: operate
  title: ''
  type: Support
  url: https://www.gostudent.org/en-gb/faq/
- group: company
  title: ''
  type: About
  url: https://www.gostudent.org/en-gb/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gostudent.org/en-gb/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gostudent.org/en-gb/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/gostudent/terms/gostudent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gostudent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gostudent/privacy/gostudent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gostudent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gostudent/eligibility/gostudent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gostudent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gostudent/data-license/gostudent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gostudent-data-license.yml
created: '2026-07-17'
description: GoStudent is an online tutoring platform headquartered in Vienna, Austria, offering personalized one-on-one lessons across 30+ subjects for K-12 and university students. Founded in 2016, it matches learners with vetted tutors and delivers lessons through its own video-classroom apps for iOS, Android, and web, sold as a monthly subscription. Backed by SoftBank Vision Fund and Speedinvest, GoStudent grew into one of Europe's largest edtech companies and has acquired peers including Tus Media, Seneca Learning, and Studienkreis. GoStudent does not currently publish a public developer API, OpenAPI specification, or developer portal; this profile captures its public web properties and domain-security posture as a network lead.
image: https://assets.gostudent.org/f/192322/1200x630/b636f3244c/og.png
layout: provider
modified: '2026-10-06'
name: GoStudent
nav: Providers
network: true
overview: 'GoStudent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Tutoring, Education, and E-Learning.


  GoStudent''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gostudent/gostudent-2026-07-25T220119.png
security:
- kind: domain-security
  name: GoStudent Domain Security
  slug: gostudent-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gostudent
tags:
- Company
- EdTech
- Tutoring
- Education
- E-Learning
- Subscription
- Europe
website: https://www.gostudent.org/
---
