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
  href: https://artifacts.apis.io/car-group/hosts/car-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/car-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/car-group/vendors/car-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/car-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/car-group/security/car-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/car-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cargroup.com/
- group: operate
  title: ''
  type: Contact
  url: https://cargroup.com/contact-us/
- group: other
  title: ''
  type: Leadership
  url: https://cargroup.com/management/
- group: company
  title: ''
  type: News
  url: https://cargroup.com/asx-announcements/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cargroup.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cargroup.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/car-group
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carsales
- group: commercial
  href: https://artifacts.apis.io/car-group/terms/car-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/car-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/car-group/privacy/car-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/car-group-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/car-group/ai-preferences/car-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/car-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/car-group/data-license/car-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/car-group-data-license.yml
created: '2026-10-21'
description: CAR Group Limited (formerly carsales.com Limited, renamed 2023) is an ASX 50 company operating online vehicle marketplaces across Oceania, Asia and the Americas. It wholly owns carsales (Australia), Encar (South Korea), Trader Interactive (United States) and chileautos (Chile), and is majority shareholder of webmotors (Brazil), delivering technology and advertising solutions for buying and selling vehicles. Its corporate/investor site is cargroup.com.
image: https://cargroup.com/wp-content/uploads/2025/08/Car-Group-logo-update.png
layout: provider
modified: '2026-10-21'
name: CAR Group
nav: Providers
network: true
overview: 'CAR Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, Classifieds, and Advertising.


  CAR Group''s developer surface includes product news and 14 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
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
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/car-group/car-group-2026-11-03T123229.png
security:
- kind: domain-security
  name: CAR Group Domain Security
  slug: car-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: car-group
tags:
- Company
- Automotive
- Marketplace
- Classifieds
- Advertising
- Australia
- ASX
website: https://cargroup.com/
---
