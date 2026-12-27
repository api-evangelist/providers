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
  href: https://artifacts.apis.io/crownit/security/crownit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crownit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crownit.in/
- group: company
  title: ''
  type: Blog
  url: https://blog.crownit.in/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crownit.in/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crownit.in/en/term
- group: operate
  title: ''
  type: Support
  url: https://crownit.in/en/contact-us
- group: commercial
  href: https://artifacts.apis.io/crownit/terms/crownit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crownit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crownit/privacy/crownit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crownit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crownit/eligibility/crownit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crownit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crownit/ai-preferences/crownit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crownit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crownit/data-license/crownit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crownit-data-license.yml
created: '2026-07-17'
description: CrownIT (Crownit.in) is India's online market-research and consumer-insights platform, now acquired by Ipsos, the world's leading market research company. Operating as a full-stack agency, Crownit conducts online surveys and tracks purchase and consumption behavior via shopping bills and product photos submitted through its mobile app, applying machine learning and big-data analytics to deliver fast, accurate and comprehensive consumer insights to over 200 brands and enterprises across 40+ Indian cities. Backed by Accel and surfaced in the API Evangelist network as a VC-portfolio company profile; Crownit runs a consumer rewards and survey application rather than a public developer API, so this profile carries company identity only and has no OpenAPI, developer portal, or API artifacts.
image: https://crownit.in/assets/image/favicon.ico
layout: provider
modified: '2026-07-18'
name: CrownIT
nav: Providers
network: true
overview: 'CrownIT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Market Research, Consumer Insights, and Surveys.


  CrownIT''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/crownit/crownit-2026-07-25T210814.png
security:
- kind: domain-security
  name: CrownIT Domain Security
  slug: crownit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crownit
tags:
- Company
- Consumer
- Market Research
- Consumer Insights
- Surveys
- Data Analytics
- India
website: https://crownit.in/
---
