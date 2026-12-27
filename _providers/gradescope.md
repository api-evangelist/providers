---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- baseURL: https://www.gradescope.com
  baseurl_source: spec
  description: Gradescope's primary supported integration surface. Implements the 1EdTech LTI 1.3 / LTI Advantage standard, including Names and Role Provisioning Services (NRPS) for roster sync, Assignment and Grade
  name: Gradescope LTI Integration
  slug: gradescope-lti-api
- baseURL: https://www.gradescope.com
  baseurl_source: spec
  description: 'Course and roster data. Gradescope does not expose a generally available public REST endpoint for listing or managing courses; course roster provisioning happens through LTI 1.3 NRPS during LMS sync. '
  name: Gradescope Courses API
  slug: gradescope-courses-api
- baseURL: https://www.gradescope.com
  baseurl_source: spec
  description: Assignment configuration and the autograder framework for code assignments. The documented programmatic contract is a Docker-based autograder that reads student submissions and emits a results.json fi
  name: Gradescope Assignments API
  slug: gradescope-assignments-api
- baseURL: https://www.gradescope.com
  baseurl_source: spec
  description: Submission handling. Code submissions are processed inside the autograder container, where the submission is mounted and graded according to the autograder specification. Gradescope does not publish a
  name: Gradescope Submissions API
  slug: gradescope-submissions-api
- baseURL: https://www.gradescope.com
  baseurl_source: spec
  description: Grade data and gradebook sync. Grades are pushed to an LMS gradebook through LTI 1.3 Assignment and Grade Services (AGS) rather than a first-party public REST API. Programmatic export/import of grades
  name: Gradescope Grades API
  slug: gradescope-grades-api
artifact_total: 10
collections:
- collection_type: open
  name: Gradescope API
  slug: open-gradescope
common:
- group: auth
  href: https://artifacts.apis.io/gradescope/security/gradescope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradescope-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gradescope
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/products/turnitin-gradescope/
- group: company
  title: ''
  type: Website
  url: https://www.gradescope.com
- group: docs
  title: ''
  type: Documentation
  url: https://guides.gradescope.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/gradescope/plans/gradescope-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gradescope-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gradescope/rate-limits/gradescope-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gradescope-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gradescope/finops/gradescope-finops.yml
  title: ''
  type: FinOps
  url: finops/gradescope-finops.yml
created: '2026-06-21'
description: Gradescope, a Turnitin company, is an assessment and grading platform for paper-based, digital, and code assignments used across higher education and K-12. It does not publish a generally available public REST API; programmatic integration is delivered through LTI 1.3 / LTI Advantage (roster and grade sync with Canvas, Blackboard, Brightspace/D2L, Moodle, and Sakai) and a documented autograder framework for code assignments. A first-party public API for courses, assignments, submissions, and grades is a published feature request but is not yet generally available.
finops:
- has_sources: true
  method: generated
  name: Gradescope Finops
  primary_unit: ''
  service_category: Education and Assessment
  slug: gradescope-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gradescope.png
layout: provider
modified: '2026-06-21'
name: Gradescope
nav: Providers
network: true
overview: 'Gradescope publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including LTI Integration, Courses API, Assignments API, and 2 more. Tagged areas include Education, EdTech, Grading, Assessment, and LTI.


  Gradescope''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Gradescope Plans Pricing
  plan_count: 2
  slug: gradescope-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Gradescope Rate Limits
  slug: gradescope-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gradescope/gradescope-2026-07-25T220156.png
security:
- kind: domain-security
  name: Gradescope Domain Security
  slug: gradescope-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: gradescope
tags:
- Education
- EdTech
- Grading
- Assessment
- LTI
website: https://www.gradescope.com
---
