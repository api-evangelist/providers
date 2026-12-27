---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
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
api_count: 2
apis:
- description: REST API for connecting small businesses with lenders. Supports loan application submission, eligibility checking, lender matching, and loan product management. The Embedded Financing API allows servi
  name: Lendio Loan Marketplace API
  slug: lendio-loan-marketplace-api
- description: 'API integration for high-volume lenders that allows bulk submission of loan performance data. Supports up to 10,000 records per submission through custom code requests. Provides transaction analytics '
  name: Lendio Loan Performance Tracking API
  slug: lendio-loan-performance-tracking-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/lendio/security/lendio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lendio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.lendio.com/embedded-financing
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/LendioDevs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lendio
- group: company
  title: ''
  type: Blog
  url: https://www.lendio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lendio.com/embedded-financing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lendio.com/security
- group: other
  title: ''
  type: X
  url: https://x.com/lendio
- group: commercial
  href: https://artifacts.apis.io/lendio/plans/lendio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lendio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lendio/rate-limits/lendio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lendio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lendio/finops/lendio-finops.yml
  title: ''
  type: FinOps
  url: finops/lendio-finops.yml
created: '2026-06-13'
description: Lendio is a small business lending marketplace that connects businesses with funding through a network of 75+ lenders. The platform offers a REST API for submitting loan applications, checking eligibility, connecting businesses with lenders, and managing loan products. Lendio provides Embedded Financing for service providers to integrate loan marketplace functionality, Intelligent Lending software for banks and lenders, and a Loan Performance Tracking API for high-volume lenders submitting bulk data records.
finops:
- has_sources: false
  method: generated
  name: Lendio Finops
  primary_unit: ''
  service_category: ''
  slug: lendio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lendio.png
layout: provider
modified: '2026-06-13'
name: Lendio
nav: Providers
network: true
overview: 'Lendio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Lending, Small Business, Loans, Fintech, and Marketplace.


  Lendio''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Lendio Plans Pricing
  plan_count: 3
  slug: lendio-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Lendio Rate Limits
  slug: lendio-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lendio/lendio-2026-06-20T184449.png
security:
- kind: domain-security
  name: Lendio Domain Security
  slug: lendio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lendio
tags:
- Lending
- Small Business
- Loans
- Fintech
- Marketplace
- Embedded Finance
website: https://www.lendio.com
---
