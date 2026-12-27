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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://onmygrad.space
- group: company
  title: ''
  type: Blog
  url: https://onmygrad.space/blog
- group: start
  title: ''
  type: Login
  url: https://app.onmygrad.space
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onmygrad.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onmygrad.space/tnc
- group: company
  title: ''
  type: LinkedIn
  url: https://hk.linkedin.com/company/onmygradplatform
- group: other
  href: https://artifacts.apis.io/onmygrad/well-known/onmygrad-content-signal.txt
  title: ''
  type: ContentSignal
  url: well-known/onmygrad-content-signal.txt
- group: auth
  href: https://artifacts.apis.io/onmygrad/security/onmygrad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onmygrad-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onmygrad/terms/onmygrad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onmygrad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onmygrad/eligibility/onmygrad-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onmygrad-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onmygrad/ai-preferences/onmygrad-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onmygrad-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onmygrad/data-license/onmygrad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onmygrad-data-license.yml
created: '2026-07-17'
description: OnMyGrad is a Hong Kong-based campus-recruitment and career-learning SaaS platform that helps employers connect with university talent across Southeast Asia through virtual job-tasting and work-experience programs. Founded in 2021 by Jesse Chow and Chun Hin Anthony So, its B2B2C "OnMyGrad Space" lets employers build branded profiles, run virtual talent pipelines, and evaluate candidates, while students access immersive career and industry learning content from leading employers. The company launched its MVP in February 2021, raised pre-seed funding from 500 Global, and is expanding into Singapore and Taiwan. It operates a public marketing site and a web application but does not currently publish a public developer API, SDKs, or API documentation.
image: https://onmygrad.space/images/og-image.jpg
layout: provider
modified: '2026-07-20'
name: OnMyGrad
nav: Providers
network: true
overview: 'OnMyGrad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Recruiting, Careers, and Human Resources.


  OnMyGrad''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.4
      score: 7.4
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
    - southeast-asia
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onmygrad/onmygrad-2026-08-07T190402.png
security:
- kind: domain-security
  name: OnMyGrad Domain Security
  slug: onmygrad-domain-security
  summary_line: TLSv1.3
slug: onmygrad
tags:
- Company
- EdTech
- Recruiting
- Careers
- Human Resources
- Campus Recruitment
- Talent
- Software-as-a-Service
- Southeast Asia
website: https://onmygrad.space
---
