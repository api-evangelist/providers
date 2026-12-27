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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/getabound/conformance/getabound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getabound-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getabound/well-known/getabound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getabound-well-known.yml
- group: other
  href: https://artifacts.apis.io/getabound/hosts/getabound-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getabound-hosts.yml
- group: other
  href: https://artifacts.apis.io/getabound/vendors/getabound-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getabound-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getabound/security/getabound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getabound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getabound.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.getabound.com/company/blog
- group: company
  title: ''
  type: Blog
  url: https://www.getabound.com/company/blog
- group: company
  title: ''
  type: Investors
  url: https://www.getabound.com/company/investors
- group: company
  title: ''
  type: Careers
  url: https://www.getabound.com/company/careers
- group: operate
  title: ''
  type: Support
  url: https://support.getabound.com/hc/en-gb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getabound.com/legals/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getabound.com/legals/terms-of-use
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://support.getabound.com/mcp
  - status: 200
    url: https://www.getabound.com
  - status: 403
    url: https://equityzen.com/company/getabound
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Getabound is a UK‑based fintech company offering personal loans that consider a full picture of borrowers’ creditworthiness. The platform uses open‑banking data and alternative scoring to provide fair rates and transparent terms. It aims to make borrowing simpler by offering an online application, quick quotes, and a range of loan terms from 1 to 5 years. Getabound also provides resources for borrowers, partners, and investors, and maintains a blog and help centre for financial education.
image: https://cdn.prod.website-files.com/693fdd7d31634b26ec544201/697752d42198f198aca0a238_Social%20share%202.jpg
layout: provider
modified: '2026-12-02'
name: Getabound
nav: Providers
network: true
overview: 'Getabound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Personal Loans, Open Banking, United Kingdom, and Lending.


  Getabound''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getabound/getabound-2026-12-08T211933.png
security:
- kind: domain-security
  name: Getabound Domain Security
  slug: getabound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getabound
tags:
- Fintech
- Personal Loans
- Open Banking
- United Kingdom
- Lending
website: https://www.getabound.com
---
