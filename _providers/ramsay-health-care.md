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
- group: other
  href: https://artifacts.apis.io/ramsay-health-care/hosts/ramsay-health-care-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ramsay-health-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/ramsay-health-care/vendors/ramsay-health-care-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ramsay-health-care-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ramsay-health-care/security/ramsay-health-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramsay-health-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ramsayhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.ramsayhealth.com/en/about/
- group: operate
  title: ''
  type: Support
  url: https://www.ramsayhealth.com/en/contact/
- group: company
  title: ''
  type: Investors
  url: https://www.ramsayhealth.com/en/investors/
- group: company
  title: ''
  type: Careers
  url: https://www.ramsayhealth.com/en/people-and-careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ramsayhealth.com/en/site-tcs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ramsayhealth.com/en/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/ramsay-health-care/terms/ramsay-health-care-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ramsay-health-care-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ramsay-health-care/privacy/ramsay-health-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ramsay-health-care-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ramsay-health-care/eligibility/ramsay-health-care-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ramsay-health-care-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ramsay-health-care/ai-preferences/ramsay-health-care-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ramsay-health-care-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ramsay-health-care/data-license/ramsay-health-care-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ramsay-health-care-data-license.yml
created: '2026-10-22'
description: Ramsay Health Care (ASX:RHC) is a private healthcare company that provides healthcare to millions of people each year through a network of hospitals, clinics and services in Australia, Europe and the United Kingdom, operating through businesses including Ramsay Australia, Ramsay UK, Elysium Healthcare and Ramsay Santé. Listed on the Australian Stock Exchange since 1997, its corporate site publishes investor, sustainability and careers information; no public developer portal or API documentation was found.
image: https://www.ramsayhealth.com/globalassets/global/page-banners/rhc-pms289-logo-stacked-0518.jpg
layout: provider
modified: '2026-10-22'
name: Ramsay Health Care
nav: Providers
network: true
overview: 'Ramsay Health Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Hospitals, Private Healthcare, and Australia.


  Ramsay Health Care''s developer surface includes support and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/ramsay-health-care/ramsay-health-care-2026-11-03T141920.png
security:
- kind: domain-security
  name: Ramsay Health Care Domain Security
  slug: ramsay-health-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ramsay-health-care
tags:
- Company
- Healthcare
- Hospitals
- Private Healthcare
- Australia
- ASX Listed
website: https://www.ramsayhealth.com/
---
