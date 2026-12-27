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
  href: https://artifacts.apis.io/sydney-water/hosts/sydney-water-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sydney-water-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sydney-water/security/sydney-water-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sydney-water-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sydneywater.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.sydneywater.com.au/contact-us.html
- group: company
  title: News
  type: Blog
  url: https://www.sydneywater.com.au/about-us/our-publications/news.html
- group: start
  title: ''
  type: SignUp
  url: https://www.sydneywater.com.au/accounts-billing/my-account/register-for-my-account.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sydneywater.com.au/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sydneywater.com.au/privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sydney-water
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/SydneyWaterTV
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/SydneyWater/
- group: commercial
  href: https://artifacts.apis.io/sydney-water/terms/sydney-water-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sydney-water-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sydney-water/privacy/sydney-water-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sydney-water-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sydney-water/eligibility/sydney-water-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sydney-water-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sydney-water/data-license/sydney-water-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sydney-water-data-license.yml
created: '2026-10-22'
description: Sydney Water is the statutory state-owned water utility serving Greater Sydney, New South Wales, Australia. Its own site describes its role as supplying water, wastewater, recycled water and stormwater services, protecting public health, managing the environment and the health of Greater Sydney's waterways. The site offers a My Account customer portal for billing and meter reading, plumbing, building and developing services, and supplier and tender information. No public developer API portal was found on its site.
image: https://www.sydneywater.com.au/content/experience-fragments/sydneywater/us/en/site/header/master/_jcr_content/root/globalheader.coreimg.gif/1680128673516/sw-logo.gif
layout: provider
modified: '2026-10-22'
name: Sydney Water
nav: Providers
network: true
overview: 'Sydney Water is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Utility, Utilities, Government, and Australia.


  Sydney Water''s developer surface includes support, engineering blog, signup flow, YouTube channel, and 11 more developer resources.'
plans:
- name: Sydney Water Plans Pricing
  plan_count: 0
  slug: sydney-water-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Sydney Water Rate Limits
  slug: sydney-water-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 16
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
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sydney-water/sydney-water-2026-11-03T144224.png
security:
- kind: domain-security
  name: Sydney Water Domain Security
  slug: sydney-water-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sydney-water
tags:
- Company
- Water Utility
- Utilities
- Government
- Australia
- Infrastructure
- Environment
website: https://www.sydneywater.com.au/
---
