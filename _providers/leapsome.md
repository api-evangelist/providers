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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Leapsome Agentic Access
  operation_count: 36
  slug: leapsome-agentic-access
  summary_line: 36 operations · 12 acting
api_count: 2
apis:
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The absences API from Leapsome — 1 operation(s) for absences.
  name: Leapsome Absences API
  slug: leapsome-absences-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The auth API from Leapsome — 1 operation(s) for auth.
  name: Leapsome Auth API
  slug: leapsome-auth-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The documents API from Leapsome — 2 operation(s) for documents.
  name: Leapsome Documents API
  slug: leapsome-documents-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The feedback API from Leapsome — 4 operation(s) for feedback.
  name: Leapsome Feedback API
  slug: leapsome-feedback-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The goals API from Leapsome — 6 operation(s) for goals.
  name: Leapsome Goals API
  slug: leapsome-goals-api
- baseURL: https://api.leapsome.com/scim/v1
  baseurl_source: contract
  description: Operations on groups belonging to an organization
  name: Leapsome Groups API
  slug: leapsome-groups-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Leapsome API API from Leapsome — 1 operation(s) for leapsome api.
  name: Leapsome API
  slug: leapsome-leapsome-api-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The payroll API from Leapsome — 2 operation(s) for payroll.
  name: Leapsome Payroll API
  slug: leapsome-payroll-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The reviews API from Leapsome — 4 operation(s) for reviews.
  name: Leapsome Reviews API
  slug: leapsome-reviews-api
- baseURL: https://api.leapsome.com/scim/v1
  baseurl_source: contract
  description: Operations on schemas
  name: Leapsome Schemas API
  slug: leapsome-schemas-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The users API from Leapsome — 4 operation(s) for users.
  name: Leapsome Users API
  slug: leapsome-users-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The workLocations API from Leapsome — 1 operation(s) for worklocations.
  name: Leapsome Work Locations API
  slug: leapsome-worklocations-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The Access Roles API from Leapsome — 1 operation(s) for access roles.
  name: Leapsome Access Roles API
  slug: leapsome-access-roles-api
- baseURL: https://api.leapsome.com/v1
  baseurl_source: declared
  description: The Time Tracking API from Leapsome — 1 operation(s) for time tracking.
  name: Leapsome Time Tracking API
  slug: leapsome-time-tracking-api
artifact_total: 49
collections:
- collection_type: open
  name: Leapsome absences API
  slug: open-leapsome-absences-api
- collection_type: open
  name: Leapsome absences accessRoles API
  slug: open-leapsome-accessroles-api
- collection_type: open
  name: Leapsome absences auth API
  slug: open-leapsome-auth-api
- collection_type: open
  name: Leapsome absences documents API
  slug: open-leapsome-documents-api
- collection_type: open
  name: Leapsome absences feedback API
  slug: open-leapsome-feedback-api
- collection_type: open
  name: Leapsome absences goals API
  slug: open-leapsome-goals-api
- collection_type: open
  name: Leapsome absences Groups API
  slug: open-leapsome-groups-api
- collection_type: open
  name: Leapsome absences Leapsome API API
  slug: open-leapsome-leapsome-api-api
- collection_type: open
  name: Leapsome absences payroll API
  slug: open-leapsome-payroll-api
- collection_type: open
  name: Leapsome absences Schemas API
  slug: open-leapsome-schemas-api
- collection_type: open
  name: Leapsome absences timeTracking API
  slug: open-leapsome-timetracking-api
- collection_type: open
  name: Leapsome absences users API
  slug: open-leapsome-users-api
- collection_type: open
  name: Leapsome absences workLocations API
  slug: open-leapsome-worklocations-api
common:
- group: other
  href: https://artifacts.apis.io/leapsome/capabilities/leapsome-capability-edges.yml
  title: Leapsome Business Capability Map
  type: CapabilityMap
  url: capabilities/leapsome-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leapsome/agentic-access/leapsome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leapsome-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leapsome/security/leapsome-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leapsome-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leapsome/security/leapsome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapsome-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/leapsome/authentication/leapsome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leapsome-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.leapsome.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.leapsome.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Leapsome
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leapsome
- group: company
  title: ''
  type: Blog
  url: https://www.leapsome.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leapsome.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leapsome.tech/
- group: other
  title: ''
  type: X
  url: https://x.com/leapsome
- group: commercial
  href: https://artifacts.apis.io/leapsome/plans/leapsome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leapsome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leapsome/rate-limits/leapsome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leapsome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leapsome/finops/leapsome-finops.yml
  title: ''
  type: FinOps
  url: finops/leapsome-finops.yml
- group: docs
  href: https://artifacts.apis.io/leapsome/json-schema/
  title: ''
  type: JSONSchema
  url: json-schema/
- group: design
  href: https://artifacts.apis.io/leapsome/json-ld/leapsome-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/leapsome-context.jsonld
- group: design
  href: https://artifacts.apis.io/leapsome/vocabulary/leapsome-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leapsome-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/leapsome/examples/leapsome-api-examples.json
  title: ''
  type: Examples
  url: examples/leapsome-api-examples.json
- group: other
  href: https://artifacts.apis.io/leapsome/compliance/leapsome-compliance.yml
  title: ''
  type: Attestations
  url: compliance/leapsome-compliance.yml
created: '2026-06-13'
description: Leapsome is an AI-powered people enablement platform that combines HRIS, talent management, and HR automation into a single modular solution used by more than 2,000 organizations worldwide. The platform covers the full employee lifecycle including performance reviews, OKRs and goal management, engagement surveys, 1:1 meetings, instant feedback, learning pathways, and compensation management. Leapsome exposes a REST Content API for extracting reviews, goals, employee attributes, payroll, and time-tracking data, plus a SCIM 2.0 API for automated user provisioning and lifecycle management with enterprise identity providers. Both APIs authenticate via bearer tokens generated inside the platform settings and are documented through Swagger UI at api.leapsome.com.
examples:
- key_count: 2
  name: Leapsome Api Examples
  slug: leapsome-api-examples
finops:
- has_sources: true
  method: derived
  name: Leapsome Finops
  primary_unit: employee
  service_category: ''
  slug: leapsome-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leapsome.png
json_schemas:
- name: Absence
  property_count: 16
  slug: leapsome-absence
- name: Employee
  property_count: 27
  slug: leapsome-employee
- name: FeedbackItem
  property_count: 10
  slug: leapsome-feedbackitem
- name: Goal
  property_count: 17
  slug: leapsome-goal
- name: PayrollCycle
  property_count: 15
  slug: leapsome-payrollcycle
- name: SCIM Group
  property_count: 6
  slug: leapsome-scim-group
- name: SCIM GroupDefinition
  property_count: 2
  slug: leapsome-scim-groupdefinition
- name: SCIM User
  property_count: 14
  slug: leapsome-scim-user
- name: SCIM UserDefinition
  property_count: 10
  slug: leapsome-scim-userdefinition
- name: Timesheet
  property_count: 10
  slug: leapsome-timesheet
- name: WorkLocation
  property_count: 14
  slug: leapsome-worklocation
jsonld:
- class_count: 5
  name: Leapsome Context
  property_count: 10
  slug: leapsome-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.leapsome.com over HTTP.
  name: Leapsome MCP Server
  slug: leapsome
modified: '2026-09-16'
name: Leapsome
nav: Providers
network: true
overview: 'Leapsome publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Absences API, Auth API, Documents API, and 11 more. Tagged areas include People Enablement, Performance Management, OKRs, Goals, and Engagement Surveys.


  The Leapsome catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leapsome''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, and 16 more developer resources.'
plans:
- name: Leapsome Plans Pricing
  plan_count: 12
  slug: leapsome-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Leapsome Rate Limits
  slug: leapsome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Leapsome — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: leapsome-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 18.8
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 69.7
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leapsome/leapsome-2026-06-20T184400.png
security:
- kind: authentication
  name: Leapsome Authentication
  slug: leapsome-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Leapsome Domain Security
  slug: leapsome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Leapsome Trust Center
  slug: leapsome-trust-center
  summary_line: trust center published
slug: leapsome
tags:
- People Enablement
- Performance Management
- OKRs
- Goals
- Engagement Surveys
- HRIS
- SCIM
- Employee Development
- 1:1 Meetings
- Learning
website: https://www.leapsome.com/
---
