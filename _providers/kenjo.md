---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Kenjo Agentic Access
  operation_count: 80
  slug: kenjo-agentic-access
  summary_line: 80 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Attendance and time-tracking entries.
  name: Kenjo Attendance API
  slug: kenjo-attendance-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Exchange an API key for a bearer token and invalidate tokens.
  name: Kenjo Authentication API
  slug: kenjo-authentication-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Contracts, salaries, and additional payments.
  name: Kenjo Compensation API
  slug: kenjo-compensation-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Company documents.
  name: Kenjo Documents API
  slug: kenjo-documents-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Employee records and their profile sections.
  name: Kenjo Employees API
  slug: kenjo-employees-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Companies, offices, departments, teams, areas, and calendars.
  name: Kenjo Organization API
  slug: kenjo-organization-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Positions, candidates, and applications.
  name: Kenjo Recruiting API
  slug: kenjo-recruiting-api
- baseURL: https://api.kenjo.io/api/v1
  baseurl_source: declared
  description: Absences, time-off requests, types, statuses, and balances.
  name: Kenjo Time Off API
  slug: kenjo-time-off-api
artifact_total: 23
collections:
- collection_type: open
  name: Kenjo Attendance API
  slug: open-kenjo-attendance-api
- collection_type: open
  name: Kenjo Attendance Authentication API
  slug: open-kenjo-authentication-api
- collection_type: open
  name: Kenjo Attendance Compensation API
  slug: open-kenjo-compensation-api
- collection_type: open
  name: Kenjo Attendance Documents API
  slug: open-kenjo-documents-api
- collection_type: open
  name: Kenjo Attendance Employees API
  slug: open-kenjo-employees-api
- collection_type: open
  name: Kenjo Attendance Organization API
  slug: open-kenjo-organization-api
- collection_type: open
  name: Kenjo Attendance Recruiting API
  slug: open-kenjo-recruiting-api
- collection_type: open
  name: Kenjo Attendance Time Off API
  slug: open-kenjo-time-off-api
- collection_type: open
  name: Kenjo API
  slug: open-kenjo
common:
- group: auth
  href: https://artifacts.apis.io/kenjo/security/kenjo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenjo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kenjo/capabilities/kenjo-capability-edges.yml
  title: Kenjo Business Capability Map
  type: CapabilityMap
  url: capabilities/kenjo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kenjo/agentic-access/kenjo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kenjo-agentic-access.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kenjohr
- group: company
  title: ''
  type: Website
  url: https://www.kenjo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kenjo.readme.io/reference
- group: operate
  title: ''
  type: SupportEmail
  url: mailto:support@kenjo.io
- group: commercial
  href: https://artifacts.apis.io/kenjo/plans/kenjo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kenjo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kenjo/rate-limits/kenjo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kenjo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kenjo/finops/kenjo-finops.yml
  title: ''
  type: FinOps
  url: finops/kenjo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kenjo.io/blog
created: '2026-07-11'
description: Kenjo is an all-in-one human resources (HRIS) software platform for small and mid-sized companies, with a strong focus on deskless and shift-based teams. It covers the full employee lifecycle - employee database, attendance and time tracking, absence and time-off management, document management, payroll and compensation, shift planning, performance reviews, and recruiting. Kenjo exposes a documented REST API (base https://api.kenjo.io/api/v1, sandbox https://sandbox-api.kenjo.io/api/v1) that lets customers read and write employees, attendances, time-off requests, company documents, compensation, org structure, and recruiting data. API access is gated - it is available on Kenjo's top-tier Connect plan and must be activated by the Kenjo Customer Success team, then keys are generated in Settings > Integrations > API and exchanged for a bearer token.
finops:
- has_sources: true
  method: generated
  name: Kenjo Finops
  primary_unit: ''
  service_category: Human Resources Software
  slug: kenjo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kenjo.png
layout: provider
modified: '2026-07-11'
name: Kenjo
nav: Providers
network: true
overview: 'Kenjo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attendance API, Authentication API, Compensation API, and 5 more. Tagged areas include Human Resources, HRIS, Employee Management, HR Software, and Time Tracking.


  The Kenjo catalog on APIs.io includes 1 Spectral governance ruleset.


  Kenjo''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Kenjo Plans Pricing
  plan_count: 3
  slug: kenjo-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Kenjo Rate Limits
  slug: kenjo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Kenjo API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: kenjo-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 18.8
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.1
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kenjo/kenjo-2026-07-25T223611.png
security:
- kind: domain-security
  name: Kenjo Domain Security
  slug: kenjo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kenjo
tags:
- Human Resources
- HRIS
- Employee Management
- HR Software
- Time Tracking
- Absence Management
- Payroll
- Recruiting
website: https://www.kenjo.io/
---
