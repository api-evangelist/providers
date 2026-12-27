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
api_count: 1
apis:
- description: 'REST APIs for exchanging candidate, requisition, and application data between Jobvite and external systems in JSON format. Includes the Onboard New Hire API for pushing employee data into the Jobvite '
  name: Jobvite REST API
  slug: rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jobvite/security/jobvite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobvite-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jobvite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jobvite
- group: company
  title: ''
  type: Website
  url: https://www.jobvite.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.jobvite.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.employinc.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jobvite.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.jobvite.com/request-a-demo
- group: operate
  title: ''
  type: Support
  url: https://help.jobvite.com
- group: company
  title: ''
  type: Blog
  url: https://www.jobvite.com/feed/
created: '2026-05-11'
description: Jobvite, part of Employ Inc., is an applicant tracking system (ATS) and recruiting platform that helps enterprises source, hire, and onboard talent. The platform combines candidate relationship management, recruitment marketing, branded career sites, and onboarding workflows. Jobvite provides REST APIs that facilitate real-time data exchange in JSON for candidate records, requisitions, applications, and the Onboard New Hire endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jobvite.png
layout: provider
modified: '2026-05-11'
name: Jobvite
nav: Providers
network: true
overview: 'Jobvite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Applicant Tracking, Recruiting, Human Resources, Talent Acquisition, and Onboarding.


  Jobvite''s developer surface includes documentation, pricing, signup flow, support, engineering blog, and 5 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 18.8
      score: 4.4
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobvite/jobvite-2026-06-20T183746.png
security:
- kind: domain-security
  name: Jobvite Domain Security
  slug: jobvite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobvite
tags:
- Applicant Tracking
- Recruiting
- Human Resources
- Talent Acquisition
- Onboarding
website: https://www.jobvite.com
---
