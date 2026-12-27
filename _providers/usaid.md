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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The ForeignAssistance.gov Data API (OAS 3.0) is the U.S. government's flagship source for foreign assistance budgetary and financial data. It exposes spending, obligations, and disbursements across al
  name: ForeignAssistance.gov Data API
  slug: foreignassistancegov-data-api
- description: The USAID Development Data Library (DDL) provides programmatic access to USAID's open datasets via the Socrata Open Data API (SODA). Developers can filter, query, and aggregate datasets covering devel
  name: USAID Development Data Library API
  slug: usaid-development-data-library-api
- description: The USAID Development Experience Clearinghouse (DEC) API provides programmatic access to the largest online repository of USAID-funded international development documentation, including technical repo
  name: USAID Development Experience Clearinghouse API
  slug: usaid-development-experience-clearinghouse-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/usaid/security/usaid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usaid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usaid.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.usaid.gov/developer
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USAID
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usaid
- group: company
  title: ''
  type: Blog
  url: https://www.usaid.gov/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usaid.gov/data
- group: operate
  title: ''
  type: StatusPage
  url: https://www.usaid.gov
- group: other
  title: ''
  type: X
  url: https://x.com/USAID
- group: commercial
  href: https://artifacts.apis.io/usaid/plans/usaid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usaid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/usaid/rate-limits/usaid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usaid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usaid/finops/usaid-finops.yml
  title: ''
  type: FinOps
  url: finops/usaid-finops.yml
created: '2026-06-13'
description: The U.S. Agency for International Development (USAID) provides programmatic access to foreign assistance data, development finance records, project tracking, aid flow analysis, and global development datasets through a suite of REST APIs. Key offerings include the ForeignAssistance.gov Data API (OAS 3.0) for budgetary and financial foreign aid data across U.S. government agencies, the Development Data Library (DDL) powered by the Socrata Open Data API (SODA) for querying and filtering open datasets, and the Development Experience Clearinghouse (DEC) API for programmatic access to USAID-funded international development documentation. These APIs support researchers, policymakers, journalists, and developers building tools around international aid transparency and global development outcomes.
finops:
- has_sources: false
  method: generated
  name: USAID Finops
  primary_unit: ''
  service_category: ''
  slug: usaid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usaid.png
layout: provider
modified: '2026-06-13'
name: USAID
nav: Providers
network: true
overview: 'USAID is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including ForeignAssistance.gov Data API, and 2 more. Tagged areas include Foreign Assistance, International Development, Aid Data, Development Finance, and Global Datasets.


  USAID''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: USAID Plans Pricing
  plan_count: 2
  slug: usaid-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: USAID Rate Limits
  slug: usaid-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 18.9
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
screenshot: https://apis.io/screenshots/usaid/usaid-2026-06-20T200640.png
security:
- kind: domain-security
  name: USAID Domain Security
  slug: usaid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: usaid
tags:
- Foreign Assistance
- International Development
- Aid Data
- Development Finance
- Global Datasets
- Government
website: https://www.usaid.gov
---
