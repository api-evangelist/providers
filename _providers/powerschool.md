---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PowerSchool Agentic Access
  operation_count: 15
  slug: powerschool-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 1
apis:
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: OAuth 2.0 token operations
  name: PowerSchool Authentication API
  slug: powerschool-authentication-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: Course catalog information
  name: PowerSchool Courses API
  slug: powerschool-courses-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: District-level resources
  name: PowerSchool District API
  slug: powerschool-district-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: System metadata and configuration
  name: PowerSchool Metadata API
  slug: powerschool-metadata-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: Named PowerQuery endpoints for complex data retrieval
  name: PowerSchool PowerQuery API
  slug: powerschool-powerquery-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: School information and management
  name: PowerSchool Schools API
  slug: powerschool-schools-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: Course sections and scheduling
  name: PowerSchool Sections API
  slug: powerschool-sections-api
- baseURL: https://{district}.powerschool.com
  baseurl_source: declared
  description: Student demographics, enrollment, and records
  name: PowerSchool Students API
  slug: powerschool-students-api
artifact_total: 32
collections:
- collection_type: open
  name: PowerSchool SIS REST Authentication API
  slug: open-powerschool-authentication-api
- collection_type: open
  name: PowerSchool SIS REST Authentication Courses API
  slug: open-powerschool-courses-api
- collection_type: open
  name: PowerSchool SIS REST Authentication District API
  slug: open-powerschool-district-api
- collection_type: open
  name: PowerSchool SIS REST Authentication Metadata API
  slug: open-powerschool-metadata-api
- collection_type: open
  name: PowerSchool SIS REST Authentication PowerQuery API
  slug: open-powerschool-powerquery-api
- collection_type: open
  name: PowerSchool SIS REST Authentication Schools API
  slug: open-powerschool-schools-api
- collection_type: open
  name: PowerSchool SIS REST Authentication Sections API
  slug: open-powerschool-sections-api
- collection_type: open
  name: PowerSchool SIS REST Authentication Students API
  slug: open-powerschool-students-api
common:
- group: other
  href: https://artifacts.apis.io/powerschool/capabilities/powerschool-capability-edges.yml
  title: PowerSchool Business Capability Map
  type: CapabilityMap
  url: capabilities/powerschool-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/powerschool/agentic-access/powerschool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powerschool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/powerschool/security/powerschool-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/powerschool-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/powerschool/security/powerschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerschool-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/powerschool/authentication/powerschool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powerschool-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerschool.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.powerschool.com/developer/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/powerschool
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powerschool-group-llc/
- group: company
  title: ''
  type: Blog
  url: https://www.powerschool.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.powerschool.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.powerschool.com/
- group: other
  title: ''
  type: X
  url: https://x.com/mypowerschool
- group: commercial
  href: https://artifacts.apis.io/powerschool/plans/powerschool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powerschool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/powerschool/rate-limits/powerschool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powerschool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/powerschool/finops/powerschool-finops.yml
  title: ''
  type: FinOps
  url: finops/powerschool-finops.yml
- group: design
  href: https://artifacts.apis.io/powerschool/vocabulary/powerschool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/powerschool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/powerschool/json-ld/powerschool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/powerschool-context.jsonld
- group: docs
  href: https://artifacts.apis.io/powerschool/json-schema/powerschool-student.json
  title: ''
  type: JSONSchema
  url: json-schema/powerschool-student.json
- group: docs
  href: https://artifacts.apis.io/powerschool/json-schema/powerschool-school.json
  title: ''
  type: JSONSchema
  url: json-schema/powerschool-school.json
- group: docs
  href: https://artifacts.apis.io/powerschool/json-schema/powerschool-section.json
  title: ''
  type: JSONSchema
  url: json-schema/powerschool-section.json
- group: other
  href: https://artifacts.apis.io/powerschool/compliance/powerschool-compliance.yml
  title: ''
  type: Attestations
  url: compliance/powerschool-compliance.yml
created: 2026-06-13
description: PowerSchool is the leading provider of cloud-based K-12 student information system (SIS) software in North America, serving over 5,300 districts and 17 million students across 56 states and provinces. The PowerSchool REST API enables third-party developers and district integrators to access and manipulate student records, grades, attendance, enrollment, scheduling, and district-level reporting data programmatically. Authentication is handled via OAuth 2.0 client credentials, with client IDs and secrets provisioned through the PowerSchool Plugin Management Dashboard. PowerSchool supports 75+ certified third-party integrations and custom API partnerships aligned with Ed-Fi Alliance and 1EdTech interoperability standards.
examples:
- key_count: 1
  name: PowerSchool Get Schools Response
  slug: powerschool-get-schools-response
- key_count: 1
  name: PowerSchool Get Students Response
  slug: powerschool-get-students-response
- key_count: 5
  name: PowerSchool Oauth Token Request
  slug: powerschool-oauth-token-request
- key_count: 5
  name: PowerSchool Powerquery Section Enrollments Request
  slug: powerschool-powerquery-section-enrollments-request
finops:
- has_sources: false
  method: generated
  name: PowerSchool Finops
  primary_unit: ''
  service_category: ''
  slug: powerschool-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powerschool.png
json_schemas:
- name: PowerSchool School
  property_count: 11
  slug: powerschool-school
- name: PowerSchool Section
  property_count: 9
  slug: powerschool-section
- name: PowerSchool Student
  property_count: 7
  slug: powerschool-student
jsonld:
- class_count: 0
  name: Powerschool Context
  property_count: 13
  slug: powerschool-context
layout: provider
modified: '2026-06-13'
name: PowerSchool
nav: Providers
network: true
overview: 'PowerSchool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Courses API, District API, and 5 more. Tagged areas include K-12, Education, Student Information System, SIS, and Students.


  The PowerSchool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PowerSchool''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: PowerSchool Plans Pricing
  plan_count: 3
  slug: powerschool-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: PowerSchool Rate Limits
  slug: powerschool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PowerSchool — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: powerschool-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 18.4
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 62.8
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.4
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
    regime: Education & Research
    regime_id: education
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/powerschool/powerschool-2026-06-20T192035.png
security:
- kind: authentication
  name: PowerSchool Authentication
  slug: powerschool-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: PowerSchool Domain Security
  slug: powerschool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PowerSchool Trust Center
  slug: powerschool-trust-center
  summary_line: SOC 2, ISO 27001
slug: powerschool
tags:
- K-12
- Education
- Student Information System
- SIS
- Students
- Grades
- Attendance
- Enrollment
- Scheduling
- EdTech
website: https://www.powerschool.com/
---
