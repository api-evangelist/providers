---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST-based interface for integrating external systems with Absorb LMS. Supports user management, course management, enrollment processing, certificate tracking, department administration, and e-learni
  name: Absorb Integration API
  slug: absorb-integration-api
- description: Implements the SCIM 2.0 standard for seamless user and group provisioning through standardized endpoints, enabling automated identity lifecycle management in Absorb LMS.
  name: Absorb SCIM API
  slug: absorb-scim-api
- description: Enables developers to embed Absorb LMS learning experiences directly within external applications. Requires a paid add-on license for access.
  name: Absorb Infuse API
  slug: absorb-infuse-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/absorb/security/absorb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absorb-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.myabsorb.com/
- group: operate
  title: ''
  type: Support
  url: https://support.absorblms.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.absorblms.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.absorblms.com/hc/en-us/articles/22151754631955-Integration-API-Change-Log
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://support.absorblms.com/hc/en-us/sections/204325708-Absorb-LMS-Release-Notes
- group: design
  title: ''
  type: Webhooks
  url: https://docs.myabsorb.com/integration-api/v2/docs#webhooks
- group: start
  title: ''
  type: GettingStarted
  url: https://support.absorblms.com/hc/en-us/articles/222482188-Getting-Started-with-the-Absorb-Integration-API
- group: other
  title: ''
  type: Glossary
  url: https://support.absorblms.com/hc/en-us/articles/26898046456467-Integration-API-Glossary
- group: commercial
  href: https://artifacts.apis.io/absorb/plans/absorb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/absorb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/absorb/rate-limits/absorb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/absorb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/absorb/finops/absorb-finops.yml
  title: ''
  type: FinOps
  url: finops/absorb-finops.yml
created: '2026-06-13'
description: Absorb LMS is a cloud-based learning management system with a REST API for managing learners, courses, certificates, departments, enrollments, and tracking e-learning completion data. The Integration API provides a REST-based interface for integrating external systems with Absorb LMS, supporting user and enrollment management, course administration, and reporting.
finops:
- has_sources: false
  method: generated
  name: Absorb LMS Finops
  primary_unit: ''
  service_category: ''
  slug: absorb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/absorb.png
layout: provider
modified: '2026-06-13'
name: Absorb LMS
nav: Providers
network: true
overview: 'Absorb LMS is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include LMS, E-Learning, Training, Courses, and Enrollment.


  Absorb LMS''s developer surface includes documentation, support, engineering blog, changelog, release notes, getting-started guide, and 6 more developer resources.'
plans:
- name: Absorb LMS Plans Pricing
  plan_count: 3
  slug: absorb-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Absorb LMS Rate Limits
  slug: absorb-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/absorb/absorb-2026-06-20T163412.png
security:
- kind: domain-security
  name: Absorb LMS Domain Security
  slug: absorb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: absorb
tags:
- LMS
- E-Learning
- Training
- Courses
- Enrollment
- Certificates
---
