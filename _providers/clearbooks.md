---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for integrating with Clear Books accounting software to manage invoices, payments, contacts, bank transactions, and expenses.
  name: Clear Books REST API
  slug: clear-books-rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/clearbooks/security/clearbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearbooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearbooks.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.clearbooks.co.uk/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/clearbooks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clear-books
- group: company
  title: ''
  type: Blog
  url: https://www.clearbooks.co.uk/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clearbooks.co.uk/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearbooks.co.uk/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ClearBooks
- group: commercial
  href: https://artifacts.apis.io/clearbooks/plans/clearbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearbooks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clearbooks/rate-limits/clearbooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearbooks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearbooks/finops/clearbooks-finops.yml
  title: ''
  type: FinOps
  url: finops/clearbooks-finops.yml
created: '2026-06-13'
description: Clear Books is UK cloud accounting software with a REST API for managing invoices, expenses, bank transactions, contacts, reports, and tax submissions for small businesses.
finops:
- has_sources: false
  method: generated
  name: Clear Books Finops
  primary_unit: ''
  service_category: ''
  slug: clearbooks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearbooks.png
jsonld:
- class_count: 28
  name: Clearbooks Context
  property_count: 27
  slug: clearbooks-context
layout: provider
modified: '2026-06-13'
name: Clear Books
nav: Providers
network: true
overview: 'Clear Books is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Invoicing, Finance, United Kingdom, and Small Business.


  The Clear Books catalog on APIs.io includes 1 JSON-LD context.


  Clear Books'' developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Clear Books Plans Pricing
  plan_count: 8
  slug: clearbooks-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Clear Books Rate Limits
  slug: clearbooks-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 21.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 21.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearbooks/clearbooks-2026-06-20T174457.png
security:
- kind: domain-security
  name: Clear Books Domain Security
  slug: clearbooks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clearbooks
tags:
- Accounting
- Invoicing
- Finance
- United Kingdom
- Small Business
- MTD
- Tax
website: https://www.clearbooks.co.uk/
---
