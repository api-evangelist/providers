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
  url: https://www.eleanorhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.eleanorhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.eleanorhealth.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eleanorhealth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eleanorhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eleanorhealth.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.eleanorhealth.com/careers
- group: company
  title: ''
  type: News
  url: https://www.eleanorhealth.com/news
- group: auth
  href: https://artifacts.apis.io/eleanor-health/security/eleanor-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eleanor-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eleanor-health/terms/eleanor-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eleanor-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eleanor-health/privacy/eleanor-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eleanor-health-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/eleanor-health/data-license/eleanor-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eleanor-health-data-license.yml
created: '2026-07-17'
description: Eleanor Health is a value-based, whole-person addiction and mental health care provider delivering virtual and in-person treatment for substance use disorders — including opioid, alcohol, stimulant, and prescription drug use — through medication for addiction treatment (MAT), therapy, peer recovery support, and health coaching. Founded in 2019 and headquartered in Waltham, Massachusetts, the company partners with health plans and Medicaid programs across multiple U.S. states to deliver measurement-based, outcomes-driven behavioral healthcare. Eleanor Health is backed by General Catalyst. It does not publish a public developer API program; member scheduling and clinical records run on athenahealth, and its public GitHub organization holds internal engineering tooling rather than a first-party API.
image: https://www.eleanorhealth.com/wp-content/uploads/2023/09/cropped-EHfavicon-192x192.png
layout: provider
modified: '2026-07-19'
name: Eleanor Health
nav: Providers
network: true
overview: 'Eleanor Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Mental Health, and Addiction Treatment.


  Eleanor Health''s developer surface includes engineering blog, support, product news, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eleanor-health/eleanor-health-2026-07-25T213059.png
security:
- kind: domain-security
  name: Eleanor Health Domain Security
  slug: eleanor-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eleanor-health
tags:
- Company
- Healthcare
- Behavioral Health
- Mental Health
- Addiction Treatment
- Substance Use Disorder
- Telehealth
- Value-Based Care
- Medication-Assisted Treatment
website: https://www.eleanorhealth.com/
---
