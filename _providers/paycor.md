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
    rate_limit_signal: false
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
- description: REST API for accessing Paycor employees, payroll, benefits, time, and organizational data. Uses OAuth 2.0 authorization code flow with authorization at secure.paycor.com/connect/authorize and tokens i
  name: Paycor Public API v1
  slug: public-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paycor.com/feed/
- group: auth
  href: https://artifacts.apis.io/paycor/security/paycor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paycor-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paycor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paycor
- group: company
  title: ''
  type: Website
  url: https://www.paycor.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.paycor.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paycor.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://developers.paycor.com/register
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.paycor.com/llms.txt
created: '2026-05-11'
description: Paycor is a cloud-based human capital management (HCM) platform that provides payroll, HR, benefits administration, talent management, time and attendance, and workforce analytics for small and mid-sized businesses. The platform serves HR and finance teams with a unified system of record for employees, pay, time, and benefits data. Paycor exposes a Public REST API authenticated via OAuth 2.0 with authorization at secure.paycor.com and resource endpoints at apis.paycor.com (production) and apis-sandbox.paycor.com (sandbox).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paycor.png
layout: provider
modified: '2026-10-06'
name: Paycor
nav: Providers
network: true
overview: 'Paycor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include HCM, Payroll, Human Resources, Benefits Administration, and Time and Attendance.


  Paycor''s developer surface includes documentation, pricing, signup flow, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance: null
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
screenshot: https://apis.io/screenshots/paycor/paycor-2026-06-20T191452.png
security:
- kind: domain-security
  name: Paycor Domain Security
  slug: paycor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paycor
tags:
- HCM
- Payroll
- Human Resources
- Benefits Administration
- Time and Attendance
website: https://www.paycor.com
---
