---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dollar-tree/plans/dollar-tree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dollar-tree-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dollar-tree/rate-limits/dollar-tree-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dollar-tree-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dollar-tree/finops/dollar-tree-finops.yml
  title: ''
  type: FinOps
  url: finops/dollar-tree-finops.yml
- group: auth
  href: https://artifacts.apis.io/dollar-tree/security/dollar-tree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dollar-tree-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dollar-tree-stores
- group: company
  title: ''
  type: Website
  url: https://www.dollartree.com
- group: other
  title: ''
  type: Family Dollar
  url: https://www.familydollar.com
- group: start
  title: ''
  type: Vendor Portal
  url: https://cvp.dollartree.com
- group: company
  title: ''
  type: Careers
  url: https://careers.dollartree.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.dollartreeinfo.com
- group: company
  title: ''
  type: Blog
  url: https://corporate.dollartree.com/news-media/press-releases/rss
- group: other
  title: ''
  type: Suppliers
  url: https://www.dollartree.com/company-faq-vendor-partners
created: '2026-03-21'
description: Dollar Tree is a leading operator of discount variety stores in North America, operating more than 16,000 stores under the Dollar Tree and Family Dollar banners. Vendor and supplier integration is primarily handled through EDI, SAP, and ERP systems via the Dollar Tree Vendor Portal. No public REST API is currently available.
finops:
- has_sources: true
  method: generated
  name: Dollar Tree Finops
  primary_unit: ''
  service_category: Retail / Vendor Integration
  slug: dollar-tree-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dollar-tree.png
layout: provider
modified: '2026-07-25'
name: Dollar Tree
nav: Providers
network: true
overview: 'Dollar Tree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Discount Retail, EDI, Vendor Management, and Fortune 500.


  Dollar Tree''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Dollar Tree Plans Pricing
  plan_count: 1
  slug: dollar-tree-plans-pricing
press:
- date: ''
  title: Dollar Tree (DLTR) Earnings Beat Drives Margin ...
  url: https://finance.yahoo.com/news/dollar-tree-dltr-earnings-beat-161120768.html
- date: ''
  title: Dollar Tree unlocks major energy and emissions savings ...
  url: https://brainboxai.com/en/case-studies/dollar-tree-unlocks-major-energy-and-emissions-savings-with-brainbox-ai
- date: ''
  title: 'AI Bytes: Dollar Tree - Pete Weishaupt - Medium'
  url: https://peteweishaupt.medium.com/ai-bytes-dollar-tree-9aefa9c2c7
- date: ''
  title: dltr-20260131
  url: https://corporate.dollartree.com/investors/sec-filings/content/0000935703-26-000025/dltr-20260131.htm
- date: ''
  title: Dollar General eyes AI optimization with new role
  url: https://www.grocerydive.com/news/dollar-general-ai-optimization-executive-role/804881/
random_paper: 35
rate_limits:
- limit_count: 1
  name: Dollar Tree Rate Limits
  slug: dollar-tree-rate-limits
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dollar-tree/dollar-tree-2026-06-20T180143.png
security:
- kind: domain-security
  name: Dollar Tree Domain Security
  slug: dollar-tree-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dollar-tree
tags:
- Retail
- Discount Retail
- EDI
- Vendor Management
- Fortune 500
website: https://www.dollartree.com
---
