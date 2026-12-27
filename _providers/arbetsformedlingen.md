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
api_count: 1
apis:
- description: Public employment service API (no machine-readable spec found)
  name: Arbetsförmedlingen API
  slug: arbetsf-rmedlingen-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/arbetsformedlingen/security/arbetsformedlingen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arbetsformedlingen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arbetsformedlingen/well-known/arbetsformedlingen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arbetsformedlingen-security.txt
- group: agent
  href: https://artifacts.apis.io/arbetsformedlingen/well-known/arbetsformedlingen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arbetsformedlingen-well-known.yml
- group: other
  href: https://artifacts.apis.io/arbetsformedlingen/hosts/arbetsformedlingen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arbetsformedlingen-hosts.yml
- group: other
  href: https://artifacts.apis.io/arbetsformedlingen/vendors/arbetsformedlingen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arbetsformedlingen-vendors.yml
- group: build
  href: https://artifacts.apis.io/arbetsformedlingen/packages/arbetsformedlingen-packages.yml
  title: ''
  type: SDKs
  url: packages/arbetsformedlingen-packages.yml
- group: build
  href: https://artifacts.apis.io/arbetsformedlingen/packages/arbetsformedlingen-packages.yml
  title: ''
  type: Packages
  url: packages/arbetsformedlingen-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://arbetsformedlingen.se/om-oss/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbetsformedlingen
- group: auth
  href: https://artifacts.apis.io/arbetsformedlingen/security/arbetsformedlingen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arbetsformedlingen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arbetsformedlingen/security/arbetsformedlingen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbetsformedlingen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arbetsformedlingen.se/
- group: docs
  title: ''
  type: Documentation
  url: https://data.arbetsformedlingen.se/
- group: docs
  title: ''
  type: APIReference
  url: https://arbetsformedlingen.se/other-languages/english-engelska/about-the-website/apis-and-open-data
- group: start
  title: ''
  type: GettingStarted
  url: https://arbetsformedlingen.se/for-arbetssokande/mina-sidor
- group: operate
  title: ''
  type: Support
  url: https://arbetsformedlingen.se/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arbetsformedlingen.se/om-webbplatsen/juridisk-information/sa-hanterar-vi-dina-personuppgifter
- group: other
  href: https://artifacts.apis.io/arbetsformedlingen/privacy/arbetsformedlingen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arbetsformedlingen-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://data.arbetsformedlingen.se/mcp
  - status: 200
    url: https://arbetsformedlingen.se/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: Arbetsförmedlingen is Sweden’s public employment service, offering job seekers access to job listings, career guidance, and support programs, while providing employers tools for recruitment and labor market analytics. The agency operates a comprehensive digital platform (arbetsformedlingen.se) with multilingual support, extensive statistics, and services for municipalities and partners, aiming to improve employment outcomes across the country.
layout: provider
modified: '2026-10-15'
name: Arbetsförmedlingen
nav: Providers
network: true
overview: 'Arbetsförmedlingen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employment, Government, Sweden, and Job Search.


  Arbetsförmedlingen''s developer surface includes documentation, API reference, getting-started guide, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 13.3
      score: 19.3
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 19.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arbetsformedlingen/arbetsformedlingen-2026-11-03T121058.png
security:
- kind: domain-security
  name: Arbetsförmedlingen Domain Security
  slug: arbetsformedlingen-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Arbetsförmedlingen Vulnerability Disclosure
  slug: arbetsformedlingen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arbetsformedlingen
tags:
- Company
- Employment
- Government
- Sweden
- Job Search
website: https://arbetsformedlingen.se/
---
