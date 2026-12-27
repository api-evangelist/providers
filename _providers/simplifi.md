---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Simplifi by Quicken provides a consumer personal finance platform that connects to financial institutions via OAuth APIs and biller networks via purpose-built APIs. Users can aggregate bank accounts, '
  name: Simplifi by Quicken API
  slug: simplifi-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/simplifi/security/simplifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplifi-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/simplifi/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/simplifi/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/simplifi/refs/heads/main/finops/finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://support.simplifi.quicken.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.quicken.com/blog/search/simplifi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quicken.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quicken.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/simplifi-by-quicken-status
- group: operate
  title: ''
  type: Community
  url: https://community.simplifimoney.com/
created: '2026-06-13'
description: Simplifi by Quicken is a personal finance management application that aggregates financial accounts from over 14,000 institutions, enabling users to track spending, manage budgets, monitor investments, set savings goals, and access projected cash flow analytics. The platform uses OAuth-based API connections to banks and purpose-built APIs to billers to pull data into a unified financial dashboard available on web and mobile.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplifi.png
layout: provider
modified: '2026-06-13'
name: Simplifi by Quicken
nav: Providers
network: true
overview: 'Simplifi by Quicken is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Budgeting, Financial Aggregation, Account Management, and Spending Tracking.


  Simplifi by Quicken''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 21
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplifi/simplifi-2026-06-20T193937.png
security:
- kind: domain-security
  name: Simplifi by Quicken Domain Security
  slug: simplifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simplifi
tags:
- Personal Finance
- Budgeting
- Financial Aggregation
- Account Management
- Spending Tracking
- Investment Tracking
- Savings Goals
- Cash Flow
---
