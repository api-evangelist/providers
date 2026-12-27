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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jobcorps.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/job-corps/security/job-corps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/job-corps-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Job-Corps-Data-Center
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/doljobcorps
- group: company
  title: ''
  type: Website
  url: https://www.jobcorps.gov/
- group: other
  title: ''
  type: Apply
  url: https://enroll.jobcorps.gov
- group: other
  title: ''
  type: Eligibility Quiz
  url: https://info.joinjobcorps.com/quiz
- group: other
  title: ''
  type: Find a Campus
  url: https://www.jobcorps.gov/explore
- group: other
  title: ''
  type: Reports
  url: https://www.jobcorps.gov/reports
- group: operate
  title: ''
  type: Contact
  url: https://www.jobcorps.gov/contact/student
- group: other
  title: ''
  type: Department of Labor
  url: https://www.dol.gov/agencies/eta/jobcorps
created: '2024-12-25'
description: Job Corps is the nation's largest free residential education and job training program for young adults, operated by the U.S. Department of Labor. It helps eligible young people ages 16 through 24 improve the quality of their lives through vocational and academic training across 100+ training areas, 10 in-demand industries, and 120+ campuses nationwide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/job-corps.png
layout: provider
modified: '2026-10-06'
name: Job Corps
nav: Providers
network: true
overview: Job Corps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Department of Labor, Education, Employment, Government, and Training.
random_paper: 31
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 18.4
      score: 4.4
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/job-corps/job-corps-2026-06-20T183741.png
security:
- kind: domain-security
  name: Job Corps Domain Security
  slug: job-corps-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: job-corps
tags:
- Department of Labor
- Education
- Employment
- Government
- Training
- Workforce Development
website: https://www.jobcorps.gov/
---
