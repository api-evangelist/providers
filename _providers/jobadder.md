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
- description: RESTful API for managing recruitment workflows including jobs, candidates, placements, submissions, interviews, and companies in JobAdder. Authentication uses OAuth 2.0 authorization code flow with be
  name: JobAdder REST API
  slug: rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jobadder/security/jobadder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobadder-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobadder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jobadder-com
- group: company
  title: ''
  type: Website
  url: https://jobadder.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jobadder.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://jobadderapi.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Signup
  url: https://jobadder.com/contact-sales
- group: commercial
  title: ''
  type: Pricing
  url: https://jobadder.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://jobadder.com/blog/feed/
created: '2026-05-11'
description: JobAdder is a cloud-based recruitment and applicant tracking platform used by staffing agencies and in-house talent acquisition teams to manage jobs, candidates, placements, and client relationships. The platform offers a comprehensive REST API that exposes recruitment workflows including job posting, candidate search, application tracking, and analytics. The JobAdder API uses OAuth 2.0 authorization code flow with region-specific base URLs returned in the token response.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobadder.png
layout: provider
modified: '2026-05-11'
name: JobAdder
nav: Providers
network: true
overview: 'JobAdder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Applicant Tracking, Staffing, Human Resources, and Talent Acquisition.


  JobAdder''s developer surface includes documentation, support, signup flow, pricing, engineering blog, and 4 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobadder/jobadder-2026-06-20T183744.png
security:
- kind: domain-security
  name: JobAdder Domain Security
  slug: jobadder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobadder
tags:
- Recruiting
- Applicant Tracking
- Staffing
- Human Resources
- Talent Acquisition
- Hiring
website: https://jobadder.com
---
