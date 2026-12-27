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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Credit Union Administration (NCUA) Agentic Access
  operation_count: 2
  slug: ncua-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Quarterly publicly available financial performance data for all federally insured credit unions based on their quarterly Call Report (Form 5300) filings. Data is available as bulk ZIP downloads in com
  name: NCUA 5300 Call Report Data
  slug: call-report-data-api
- description: An interactive web application allowing users to query and filter financial information collected during the 5300 Call Report cycle. Supports filtering by charter number, region, credit union type, ci
  name: NCUA Custom Data Query Tool
  slug: custom-query-api
- description: A bulk data web service providing the same financial data as the quarterly Call Report ZIP files but in a dynamic, real-time fashion as submissions are validated. Designed for large industry data aggr
  name: NCUA CUOnline Data Web Service
  slug: cuonline-data-web-service
- description: A web-based system and searchable registry of Credit Union Service Organizations (CUSOs) that provide information about their services, financials, and relationships with credit unions. Accessible thr
  name: NCUA CUSO Registry
  slug: cuso-registry-api
- baseURL: https://mapping.ncua.gov/
  baseurl_source: declared
  description: The FindCUByRadius.aspx API from National Credit Union Administration (NCUA) — 1 operation(s) for findcubyradius.aspx.
  name: National Credit Union Administration (NCUA) FindCUByRadius.aspx API
  slug: ncua-findcubyradius-aspx-api
- baseURL: https://mapping.ncua.gov/
  baseurl_source: declared
  description: The SingleResult.aspx API from National Credit Union Administration (NCUA) — 1 operation(s) for singleresult.aspx.
  name: National Credit Union Administration (NCUA) SingleResult.aspx API
  slug: ncua-singleresult-aspx-api
artifact_total: 17
collections:
- collection_type: open
  name: NCUA Credit Union Locator FindCUByRadius.aspx API
  slug: open-ncua-findcubyradius-aspx-api
- collection_type: open
  name: NCUA Credit Union Locator FindCUByRadius.aspx SingleResult.aspx API
  slug: open-ncua-singleresult-aspx-api
common:
- group: agent
  href: https://artifacts.apis.io/ncua/agentic-access/ncua-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncua-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ncua/security/ncua-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ncua-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ncua/security/ncua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncua-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ncua.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://ncua.gov/data
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ContinuityControl/ncua
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-credit-union-administration
- group: company
  title: ''
  type: Blog
  url: https://ncua.gov/news/latest-news
- group: commercial
  href: https://artifacts.apis.io/ncua/plans/ncua-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/ncua-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ncua/rate-limits/ncua-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ncua-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ncua/finops/ncua-finops.yml
  title: ''
  type: FinOps
  url: finops/ncua-finops.yml
- group: other
  title: ''
  type: X
  url: https://x.com/TheNCUA
- group: commercial
  href: https://artifacts.apis.io/ncua/plans/ncua-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ncua-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncua.gov/
created: '2026-06-13'
description: The National Credit Union Administration (NCUA) is the independent federal agency that regulates, charters, and supervises federal credit unions. NCUA provides public REST APIs and data services for accessing credit union call report data, financial performance metrics, membership statistics, credit union locator information, and NCUA examination and enforcement findings.
finops:
- has_sources: false
  method: generated
  name: National Credit Union Administration (NCUA) Finops
  primary_unit: ''
  service_category: ''
  slug: ncua-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ncua.png
json_schemas:
- name: NCUA Credit Union Office
  property_count: 16
  slug: ncua-credit-union-office
jsonld:
- class_count: 4
  name: Ncua Context
  property_count: 30
  slug: ncua-context
layout: provider
modified: '2026-06-13'
name: National Credit Union Administration (NCUA)
nav: Providers
network: true
overview: 'National Credit Union Administration (NCUA) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including FindCUByRadius.aspx API, SingleResult.aspx API, and 4 more. Tagged areas include Federal Government, Credit Union, Financial Data, Call Reports, and Banking.


  The National Credit Union Administration (NCUA) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National Credit Union Administration (NCUA)''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: National Credit Union Administration (NCUA) Plans Pricing
  plan_count: 2
  slug: ncua-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: National Credit Union Administration (NCUA) Rate Limits
  slug: ncua-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: National Credit Union Administration (NCUA) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ncua-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 20.4
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 55.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ncua/ncua-2026-06-20T190114.png
security:
- kind: domain-security
  name: National Credit Union Administration (NCUA) Domain Security
  slug: ncua-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: National Credit Union Administration (NCUA) Vulnerability Disclosure
  slug: ncua-vulnerability-disclosure
  summary_line: Bugcrowd
slug: ncua
tags:
- Federal Government
- Credit Union
- Financial Data
- Call Reports
- Banking
- Regulatory Data
website: https://ncua.gov/
---
