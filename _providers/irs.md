---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Allows payers to submit Taxpayer Identification Number (TIN) and name combinations to be matched against IRS records before filing information returns. Supports interactive matching of up to 25 combin
  name: IRS TIN Matching API
  slug: tin-matching
- description: Application-to-Application (A2A) API allowing authorized participants such as lenders, banks, credit unions, and financial institutions to request IRS tax transcripts for income verification purposes.
  name: IRS Income Verification Express Service (IVES) API
  slug: ives
- description: Application-to-Application (A2A) API for electronic filing of 1099 series information returns directly with the IRS. Supports high-volume automated submission by software developers and large-scale fi
  name: IRS Information Return Intake System (IRIS) API
  slug: iris
- description: Application-to-Application (A2A) system enabling authorized software developers and transmitters to electronically submit tax returns directly to the IRS. Supports individual and business tax forms in
  name: IRS Modernized e-File (MeF) API
  slug: mef
- description: e-Services API allowing authorized tax professionals and institutions to retrieve tax transcripts programmatically. Part of the IRS e-Services suite alongside TIN Matching and the Secure Object Reposi
  name: IRS Transcript Delivery System (TDS) API
  slug: tds
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/irs/security/irs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.irs.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.irs.gov/tax-professionals/get-an-api-client-id
- group: start
  title: ''
  type: GettingStarted
  url: https://www.irs.gov/tax-professionals/get-an-api-client-id
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.irs.gov/e-file-providers/information-and-technical-guidance-for-software-developers-and-transmitters
- group: operate
  title: ''
  type: StatusPage
  url: https://www.irs.gov/e-file-providers/modernized-e-file-mef-status
- group: commercial
  href: https://artifacts.apis.io/irs/plans/irs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/irs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/irs/rate-limits/irs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/irs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/irs/finops/irs-finops.yml
  title: ''
  type: FinOps
  url: finops/irs-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/irs
- group: other
  title: ''
  type: X
  url: https://x.com/irsnews
- group: company
  title: ''
  type: Blog
  url: https://www.irs.gov/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.irs.gov/privacy-disclosure/irs-website-privacy-policy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IRS-Public
created: '2026-06-13'
description: The US Internal Revenue Service (IRS) provides REST APIs and Application-to-Application (A2A) interfaces for tax information access, identity verification, income verification, information return filing, and taxpayer account data. Authorized applications can integrate with IRS e-Services for TIN matching, the Transcript Delivery System (TDS), the Income Verification Express Service (IVES), the Information Return Intake System (IRIS) for 1099 series filings, and the Modernized e-File (MeF) system for electronic tax return submission. Access requires enrollment in IRS e-Services and obtaining an API client ID.
finops:
- has_sources: false
  method: generated
  name: IRS Finops
  primary_unit: ''
  service_category: ''
  slug: irs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/irs.png
layout: provider
modified: '2026-06-13'
name: IRS
nav: Providers
network: true
overview: 'IRS is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include IRS, Tax, Federal Government, TIN Matching, and Income Verification.


  IRS''s developer surface includes documentation, getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: IRS Plans Pricing
  plan_count: 2
  slug: irs-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: IRS Rate Limits
  slug: irs-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irs/irs-2026-06-20T183613.png
security:
- kind: domain-security
  name: IRS Domain Security
  slug: irs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: irs
tags:
- IRS
- Tax
- Federal Government
- TIN Matching
- Income Verification
- Information Returns
- E-File
- Identity Verification
- Taxpayer
- Finance
- Tax Filing
website: https://www.irs.gov/
---
