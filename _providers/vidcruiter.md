---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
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
- description: The real, documented programmatic surface. VidCruiter provisions each institution a unique web-services API endpoint (obtained from a VidCruiter account representative) used for bidirectional integrat
  name: VidCruiter Partner Integration API
  provenance: modeled
  slug: vidcruiter-partner-integration-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://vidcruiter.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://vidcruiter.com/feed.xml
- group: auth
  href: https://artifacts.apis.io/vidcruiter/security/vidcruiter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidcruiter-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vidcruiter
- group: company
  title: ''
  type: Website
  url: https://vidcruiter.com
- group: docs
  title: ''
  type: Documentation
  url: https://vidcruiter.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/vidcruiter/plans/vidcruiter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidcruiter-plans-pricing.yml
created: '2026-07-10'
description: 'VidCruiter is a Moncton, Canada based recruitment technology company that provides a modular hiring platform - pre-recorded and live video interviewing, automated interview scheduling, skills and pre-employment testing, automated reference checking, audio interviews, and video proctoring. VidCruiter does not publish a public, self-service developer API. Its programmatic surface is a partner and enterprise integration capability: pre-built connectors to major ATS/HCM, background-check, calendar, job-board, SSO, and video-conferencing providers, plus a bidirectional web-services integration in which an institution''s unique, account-provisioned API endpoint is exchanged with a system of record (for example Slate) to push application records into VidCruiter and pull completed interview results back out. API access is gated behind a VidCruiter account representative; there is no public API reference, OpenAPI document, base URL, or self-serve key issuance.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vidcruiter.png
layout: provider
modified: '2026-10-06'
name: VidCruiter
nav: Providers
network: true
overview: 'VidCruiter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Video Interviewing, Hiring, Human Resources, and Applicant Tracking.


  VidCruiter''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
plans:
- name: VidCruiter Plans Pricing
  plan_count: 1
  slug: vidcruiter-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 18.8
      score: 4.4
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/vidcruiter/vidcruiter-2026-09-02T165848.png
security:
- kind: domain-security
  name: VidCruiter Domain Security
  slug: vidcruiter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidcruiter
tags:
- Recruiting
- Video Interviewing
- Hiring
- Human Resources
- Applicant Tracking
- ATS Integration
- Candidate Screening
- Reference Checking
website: https://vidcruiter.com
---
