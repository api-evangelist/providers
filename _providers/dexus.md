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
  href: https://artifacts.apis.io/dexus/hosts/dexus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexus-hosts.yml
- group: other
  href: https://artifacts.apis.io/dexus/vendors/dexus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dexus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dexus/security/dexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dexus.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dexus.com/news-insights.html
- group: operate
  title: ''
  type: Support
  url: https://www.dexus.com/get-in-touch.html
- group: start
  title: ''
  type: Login
  url: https://www.dexus.com/portals-logins/investor-login-portals.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dexus.com/general/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dexus.com/general/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dexus-group/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dexusaustralia
- group: commercial
  href: https://artifacts.apis.io/dexus/terms/dexus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dexus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dexus/privacy/dexus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dexus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dexus/eligibility/dexus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dexus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dexus/data-license/dexus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dexus-data-license.yml
created: '2026-10-21'
description: Dexus is a leading Australasian fully integrated real asset group, actively managing a multi-billion dollar portfolio of office, industrial, retail, healthcare and infrastructure assets. Its platform spans funds management, asset and property management, real asset investment and development, with investor and tenant login portals. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); no public developer API or documentation was found on dexus.com.
image: https://www.dexus.com/content/dam/dexus/images/unclassified/dexus-logo-black.svg
layout: provider
modified: '2026-10-21'
name: Dexus
nav: Providers
network: true
overview: 'Dexus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Real Assets, Funds Management, and Infrastructure.


  Dexus'' developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 15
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
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dexus/dexus-2026-11-03T130633.png
security:
- kind: domain-security
  name: Dexus Domain Security
  slug: dexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dexus
tags:
- Company
- Real Estate
- Real Assets
- Funds Management
- Infrastructure
- Property Management
- Australia
website: https://www.dexus.com/
---
