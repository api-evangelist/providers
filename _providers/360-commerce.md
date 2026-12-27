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
- group: auth
  href: https://artifacts.apis.io/360-commerce/security/360-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/360-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.360commerce.co.nz/
- group: company
  title: ''
  type: Blog
  url: https://www.360commerce.co.nz/blog
- group: operate
  title: ''
  type: Support
  url: https://www.360commerce.co.nz/customer-support-page
created: '2026-07-17'
description: 360 Commerce is a New Zealand and Australia B2B ecommerce platform that helps wholesalers, distributors and manufacturers bring customer ordering, account self-service and ERP-connected workflows online. More than a standard ecommerce website, it gives customers a secure ordering portal for contract and customer-specific pricing, ERP stock visibility, repeat ordering, quotes, approvals, invoices, credit notes and aged balances. The platform (built on its EcomCore product) integrates with leading ERP, accounting, inventory and CRM systems including Odoo, MYOB Advanced and NetSuite so online ordering reflects the way a business actually trades.
image: https://www.360commerce.co.nz/media/1039/360commerce-logo.jpg
layout: provider
modified: '2026-07-17'
name: 360 Commerce
nav: Providers
network: true
overview: '360 Commerce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Tech, E-Commerce, B2B, and ERP Integration.


  360 Commerce''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/360-commerce/360-commerce-2026-07-25T181141.png
security:
- kind: domain-security
  name: 360 Commerce Domain Security
  slug: 360-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 360-commerce
tags:
- Company
- Retail Tech
- E-Commerce
- B2B
- ERP Integration
- Ordering Portal
- Wholesale
- New Zealand
website: https://www.360commerce.co.nz/
---
