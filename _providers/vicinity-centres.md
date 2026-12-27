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
  href: https://artifacts.apis.io/vicinity-centres/hosts/vicinity-centres-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vicinity-centres-hosts.yml
- group: other
  href: https://artifacts.apis.io/vicinity-centres/vendors/vicinity-centres-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vicinity-centres-vendors.yml
- group: build
  href: https://artifacts.apis.io/vicinity-centres/packages/vicinity-centres-packages.yml
  title: ''
  type: SDKs
  url: packages/vicinity-centres-packages.yml
- group: build
  href: https://artifacts.apis.io/vicinity-centres/packages/vicinity-centres-packages.yml
  title: ''
  type: Packages
  url: packages/vicinity-centres-packages.yml
- group: auth
  href: https://artifacts.apis.io/vicinity-centres/security/vicinity-centres-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vicinity-centres-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vicinity.com.au/
- group: start
  title: ''
  type: Login
  url: https://portal.vicinity.com.au/login
- group: operate
  title: ''
  type: Support
  url: https://www.vicinity.com.au/contact-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.vicinity.com.au/about-us/newsroom
- group: company
  title: ''
  type: Investors
  url: https://www.vicinity.com.au/investors
- group: company
  title: ''
  type: Careers
  url: https://www.vicinity.com.au/about-us/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vicinity.com.au/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vicinity.com.au/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vicinity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vicinity_centres/
- group: commercial
  href: https://artifacts.apis.io/vicinity-centres/terms/vicinity-centres-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vicinity-centres-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vicinity-centres/privacy/vicinity-centres-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vicinity-centres-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vicinity-centres/eligibility/vicinity-centres-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vicinity-centres-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vicinity-centres/data-license/vicinity-centres-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vicinity-centres-data-license.yml
created: '2026-10-22'
description: 'Vicinity Centres (ASX: VCX; legal entity Vicinity Centres Pty. Ltd.) is an Australian retail property owner and manager whose portfolio of retail-led destinations ranges from premium centres such as Chadstone and Queen Victoria Building to DFO outlets and local neighbourhood centres. Its site describes in-house data science and strategic insights teams that support data-led leasing, plus retail solutions covering advertising, brand activations and pop-up retail. Retail partners use the Vicinity Connect retailer portal (portal.vicinity.com.au), which requires an invite and login; no public developer documentation or API reference was found on its sites.'
image: https://avatars.githubusercontent.com/u/36715356?v=4
layout: provider
modified: '2026-10-22'
name: Vicinity Centres
nav: Providers
network: true
overview: 'Vicinity Centres is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Real Estate, Shopping Centres, and Property Management.


  Vicinity Centres'' developer surface includes support and 18 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 11.6
    discoverability: 50.0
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
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/vicinity-centres/vicinity-centres-2026-11-03T145817.png
security:
- kind: domain-security
  name: Vicinity Centres Domain Security
  slug: vicinity-centres-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vicinity-centres
tags:
- Company
- Retail
- Real Estate
- Shopping Centres
- Property Management
- Australia
- Leasing
website: https://www.vicinity.com.au/
---
