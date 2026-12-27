---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Pinpoint Agentic Access
  operation_count: 16
  slug: pinpoint-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://{subdomain}.pinpointhq.com/api/v1
  baseurl_source: declared
  description: Candidate (applicant) records.
  name: Pinpoint Applicants API
  slug: pinpoint-applicants-api
- baseURL: https://{subdomain}.pinpointhq.com/api/v1
  baseurl_source: declared
  description: Candidate applications moving through hiring workflows.
  name: Pinpoint Applications API
  slug: pinpoint-applications-api
- baseURL: https://{subdomain}.pinpointhq.com/api/v1
  baseurl_source: declared
  description: Comments on applications.
  name: Pinpoint Comments API
  slug: pinpoint-comments-api
- baseURL: https://{subdomain}.pinpointhq.com/api/v1
  baseurl_source: declared
  description: Job postings and requisitions.
  name: Pinpoint Jobs API
  slug: pinpoint-jobs-api
artifact_total: 16
collections:
- collection_type: open
  name: Pinpoint Applicants API
  slug: open-pinpoint-applicants-api
- collection_type: open
  name: Pinpoint Applicants Applications API
  slug: open-pinpoint-applications-api
- collection_type: open
  name: Pinpoint Applicants Comments API
  slug: open-pinpoint-comments-api
- collection_type: open
  name: Pinpoint Applicants Jobs API
  slug: open-pinpoint-jobs-api
- collection_type: open
  name: Pinpoint API
  slug: open-pinpoint
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pinpointhq.com/insights
- group: other
  href: https://artifacts.apis.io/pinpoint/capabilities/pinpoint-capability-edges.yml
  title: Pinpoint Business Capability Map
  type: CapabilityMap
  url: capabilities/pinpoint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pinpoint/agentic-access/pinpoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinpoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pinpoint/security/pinpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinpoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pinpoint/authentication/pinpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinpoint-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinpoint-hq
- group: company
  title: ''
  type: Website
  url: https://www.pinpointhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pinpointhq.com/docs/introduction
- group: commercial
  href: https://artifacts.apis.io/pinpoint/plans/pinpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pinpoint/rate-limits/pinpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinpoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinpoint/finops/pinpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/pinpoint-finops.yml
created: '2026-06-21'
description: Pinpoint is an applicant tracking system (ATS) and recruitment platform for in-house talent teams. Its REST API follows the JSON:API specification and is served per-tenant at https://{subdomain}.pinpointhq.com/api/v1, exposing jobs, applications, candidates, comments, files, and webhooks for building recruitment integrations. Not to be confused with AWS Pinpoint (customer engagement) or Pinpoint (signal/data intelligence).
finops:
- has_sources: true
  method: generated
  name: Pinpoint Finops
  primary_unit: ''
  service_category: Recruitment and HR Technology
  slug: pinpoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pinpoint.png
layout: provider
modified: '2026-10-06'
name: Pinpoint
nav: Providers
network: true
overview: 'Pinpoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Applicants API, Applications API, Comments API, and 1 more. Tagged areas include Applicant Tracking, Recruiting, Hiring, Human Resources, and JSON:API.


  The Pinpoint catalog on APIs.io includes 1 Spectral governance ruleset.


  Pinpoint''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Pinpoint Plans Pricing
  plan_count: 1
  slug: pinpoint-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Pinpoint Rate Limits
  slug: pinpoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Pinpoint API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: pinpoint-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pinpoint/pinpoint-2026-09-02T151506.png
security:
- kind: authentication
  name: Pinpoint Authentication
  slug: pinpoint-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pinpoint Domain Security
  slug: pinpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinpoint
tags:
- Applicant Tracking
- Recruiting
- Hiring
- Human Resources
- JSON:API
website: https://www.pinpointhq.com
---
