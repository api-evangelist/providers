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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/prime-meridian/security/prime-meridian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-meridian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getprimemeridian.com
- group: start
  title: ''
  type: SignUp
  url: https://app.getprimemeridian.com/login
- group: start
  title: ''
  type: Login
  url: https://app.getprimemeridian.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:help@getprimemeridian.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getprimemeridian.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getprimemeridian.com/terms
- group: commercial
  href: https://artifacts.apis.io/prime-meridian/terms/prime-meridian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prime-meridian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prime-meridian/privacy/prime-meridian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prime-meridian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prime-meridian/eligibility/prime-meridian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prime-meridian-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/prime-meridian/data-license/prime-meridian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prime-meridian-data-license.yml
created: '2026-07-17'
description: Prime Meridian (Prime Meridian Labs) is an AI-powered consumer tax preparation and e-filing service that files federal and state income tax returns for free. Users upload their tax documents, answer a few clarifying questions, and the platform's AI generates a plain-language return covering W-2 employment, self-employment (Schedule C), K-1 partnership income, and multi-state situations, then e-files it with the IRS and state authorities in roughly fifteen minutes. The company is backed by General Catalyst and counts former IRS Commissioner Daniel Werfel among its strategic advisors. It is a consumer web application with no public developer API surface at this time.
image: https://getprimemeridian.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Prime Meridian
nav: Providers
network: true
overview: 'Prime Meridian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Tax Filing, Fintech, and Consumer Finance.


  Prime Meridian''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prime-meridian/prime-meridian-2026-09-02T152014.png
security:
- kind: domain-security
  name: Prime Meridian Domain Security
  slug: prime-meridian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prime-meridian
tags:
- Company
- Tax
- Tax Filing
- Fintech
- Consumer Finance
- Artificial Intelligence
- Accounting
website: https://getprimemeridian.com
---
