---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
- description: A microservice API providing search access to SBA.gov content including lenders, articles, documents, and personnel. The lenders endpoint constructs queries to the AWS CloudSearch domain for lenders.
  name: SBA.gov Content API
  slug: sba-gov-content-api
- description: API for SBA lenders and partners to originate, service, and manage SBA 7(a) loans. Supports loan origination, status checking, compliance validation, servicing, 1502 reporting, and partner information
  name: Capital Access Financial System (CAFS) Loan Origination API
  slug: cafs-loan-origination-api
- description: API enabling SBA-approved lenders to submit, track, and manage PPP (Paycheck Protection Program) loan forgiveness requests. Supports submission, re-submission, status lookup, document upload, loan val
  name: PPP Loan Forgiveness API
  slug: ppp-loan-forgiveness-api
- description: Public API providing access to SBIR (Small Business Innovation Research) and STTR (Small Business Technology Transfer) award and solicitation data. Returns award details including firm name, agency, p
  name: SBIR/STTR Awards and Solicitations API
  slug: sbir-sttr-api
- description: CKAN-based open data API providing access to SBA datasets including small business size standards by NAICS code, 7(a) and 504 loan data reports (FOIA), and other SBA program data available in JSON and
  name: SBA Open Data API
  slug: sba-open-data-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/sba/plans/sba-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sba-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sba.gov/sba-newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sba.gov/feed/
- group: auth
  href: https://artifacts.apis.io/sba/security/sba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sba.gov
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sba.gov/about/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USSBA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-small-business-administration
- group: company
  title: ''
  type: Blog
  url: https://www.sba.gov/blog
- group: commercial
  href: https://artifacts.apis.io/sba/plans/sba-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/sba-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sba/rate-limits/sba-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sba-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sba/finops/sba-finops.yml
  title: ''
  type: FinOps
  url: finops/sba-finops.yml
- group: other
  title: ''
  type: X
  url: https://x.com/SBAgov
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sba.gov/about-sba/open-government/about-sbagov-website
created: '2026-06-13'
description: The U.S. Small Business Administration provides REST APIs for accessing SBA loan data including 7(a) and 504 loan programs, SBIR/STTR award data, business licensing and size standards, disaster loan application processing, government contracting opportunities, and small business certification programs including HUBZone, 8(a), WOSB, and SDVOSB.
finops:
- has_sources: false
  method: generated
  name: Small Business Administration (SBA) Finops
  primary_unit: ''
  service_category: ''
  slug: sba-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sba.png
jsonld:
- class_count: 11
  name: Sba Context
  property_count: 37
  slug: sba-context
layout: provider
modified: '2026-10-06'
name: Small Business Administration (SBA)
nav: Providers
network: true
overview: 'Small Business Administration (SBA) is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Small Business, Loans, Certification, and Contracting.


  The Small Business Administration (SBA) catalog on APIs.io includes 1 JSON-LD context.


  Small Business Administration (SBA)''s developer surface includes engineering blog, documentation, pricing, and 11 more developer resources.'
plans:
- name: Small Business Administration (SBA) Plans Pricing
  plan_count: 3
  slug: sba-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Small Business Administration (SBA) Rate Limits
  slug: sba-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 19.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sba/sba-2026-06-20T193446.png
security:
- kind: domain-security
  name: Small Business Administration (SBA) Domain Security
  slug: sba-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sba
tags:
- Government
- Small Business
- Loans
- Certification
- Contracting
- Disaster Assistance
- SBIR
- STTR
website: https://www.sba.gov
---
