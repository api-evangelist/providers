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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/perpetual/hosts/perpetual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perpetual-hosts.yml
- group: other
  href: https://artifacts.apis.io/perpetual/vendors/perpetual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perpetual-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perpetual/security/perpetual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perpetual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perpetual.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.perpetual.com.au/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.perpetual.com.au/about/contact-us/
- group: start
  title: ''
  type: Login
  url: https://www.perpetual.com.au/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perpetual.com.au/privacy-policy/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perpetual.com.au/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.perpetual.com.au/privacy-policy/security/
- group: other
  title: ''
  type: Leadership
  url: https://www.perpetual.com.au/about/team/
- group: company
  title: ''
  type: Careers
  url: https://www.perpetual.com.au/about/careers-at-perpetual/
- group: other
  title: ''
  type: FundPerformance
  url: https://www.perpetual.com.au/pricing-and-performance/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/perpetual-limited
- group: commercial
  href: https://artifacts.apis.io/perpetual/terms/perpetual-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perpetual-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perpetual/privacy/perpetual-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perpetual-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/perpetual/eligibility/perpetual-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/perpetual-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/perpetual/data-license/perpetual-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perpetual-data-license.yml
created: '2026-10-22'
description: Perpetual Limited is an Australian diversified financial services group operating across Wealth Management (private wealth advice, trustee, estate and philanthropy services), Asset Management (Australian and global shares, credit and fixed income, multi-asset, Barrow Hanley Global Investors) and Corporate Trust services. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026).
image: https://www.perpetual.com.au/49186f/globalassets/_au-site-media/02-images/05-logos/asset-management/logos/perpetual_logo_positive_dark_blue_rgb.svg
layout: provider
modified: '2026-10-22'
name: Perpetual
nav: Providers
network: true
overview: 'Perpetual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Asset Management, Wealth Management, and Corporate Trust.


  Perpetual''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Perpetual Plans Pricing
  plan_count: 0
  slug: perpetual-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Perpetual Rate Limits
  slug: perpetual-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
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
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perpetual/perpetual-2026-11-03T141142.png
security:
- kind: domain-security
  name: Perpetual Domain Security
  slug: perpetual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perpetual
tags:
- Company
- Financial Services
- Asset Management
- Wealth Management
- Corporate Trust
- Trustee Services
- Australia
website: https://www.perpetual.com.au/
---
