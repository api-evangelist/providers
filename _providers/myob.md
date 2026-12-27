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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST-based cloud API for MYOB AccountRight, MYOB Essentials, and MYOB Business. Provides endpoints for managing invoices, bills, contacts (customers, suppliers, employees), general ledger accounts, ba
  name: MYOB Business API
  slug: myob-business-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/myob/security/myob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.myob.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/MYOB-Technology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/myob/
- group: company
  title: ''
  type: Blog
  url: https://apisupport.myob.com/hc/en-us/categories/360000056875-Announcements
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.myob.com/developer-program-details/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.myob.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/myob
- group: commercial
  href: https://artifacts.apis.io/myob/plans/myob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/myob/rate-limits/myob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/myob-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/myob/finops/myob-finops.yml
  title: ''
  type: FinOps
  url: finops/myob-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://apisupport.myob.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://community.myob.com/category/partnersgroup/discussions/accountrightapiquestions
- group: other
  title: ''
  type: DeveloperProgram
  url: https://developer.myob.com/what-is-the-developer-program/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://apisupport.myob.com/hc/en-us/sections/360000101876-Release-notes
created: '2026-06-13'
description: MYOB is an Australian business management platform providing REST APIs for accounting and business operations. The MYOB Business API enables integrations with invoices, bills, contacts, accounts, payroll, tax codes, banking, and financial reporting for small and medium-sized businesses across Australia and New Zealand. The platform supports AccountRight, MYOB Essentials, and MYOB Business product lines through a unified OAuth-authenticated REST API.
finops:
- has_sources: false
  method: generated
  name: MYOB Finops
  primary_unit: ''
  service_category: ''
  slug: myob-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myob.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.myob.com over HTTP.
  name: MYOB MCP Server
  slug: myob
modified: '2026-06-13'
name: MYOB
nav: Providers
network: true
overview: 'MYOB is listed with 1 API on the [APIs.io](https://apis.io/) network: Business API. Tagged areas include Accounting, Business Management, Invoices, Bills, and Contacts.


  MYOB''s developer surface includes documentation, engineering blog, pricing, support, release notes, and 11 more developer resources.'
plans:
- name: MYOB Plans Pricing
  plan_count: 3
  slug: myob-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: MYOB Rate Limits
  slug: myob-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    base: 24.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 22.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myob/myob-2026-06-20T185917.png
security:
- kind: domain-security
  name: MYOB Domain Security
  slug: myob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myob
tags:
- Accounting
- Business Management
- Invoices
- Bills
- Contacts
- Payroll
- Tax
- Financial Reporting
- Small Business
- Australia
- New Zealand
website: https://www.myob.com/
---
