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
  href: https://artifacts.apis.io/carchex/hosts/carchex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carchex-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carchex.com/about-us/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carchex.com/about-us/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.carchex.com/price-back-guarantee/
- group: company
  title: ''
  type: Newsroom
  url: https://www.carchex.com/about-us/news/
- group: company
  title: ''
  type: Blog
  url: https://www.carchex.com/blog/toyota/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CARCHEX
- group: auth
  href: https://artifacts.apis.io/carchex/security/carchex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carchex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carchex.com
- group: commercial
  href: https://artifacts.apis.io/carchex/terms/carchex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carchex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carchex/privacy/carchex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carchex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carchex/eligibility/carchex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carchex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carchex/data-license/carchex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carchex-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Carchex provides vehicle protection services but offers no public developer program or API.
  evidence:
  - status: 404
    url: https://api.carchex.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Carchex provides vehicle protection plans and extended warranties for car owners in the United States. Founded in 2009, the company offers a range of coverage options including mechanical breakdown, roadside assistance, and rental reimbursement. Customers can obtain quotes online, manage policies through a portal, and file claims via phone or web. Carchex emphasizes transparent pricing, 24/7 support, and partnerships with major insurers to deliver reliable protection for new and used vehicles.
image: https://www.carchex.com/wp-content/uploads/Carchex-transparent-logo-web-300x85.png
layout: provider
modified: '2026-10-07'
name: Carchex
nav: Providers
network: true
overview: 'Carchex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vehicle Protection, Warranty, Automotive, US, and Insurance.


  Carchex''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carchex/carchex-2026-11-03T123308.png
security:
- kind: domain-security
  name: Carchex Domain Security
  slug: carchex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carchex
tags:
- Vehicle Protection
- Warranty
- Automotive
- US
- Insurance
website: https://www.carchex.com
---
