---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: false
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: TalentLMS Agentic Access
  operation_count: 63
  slug: talentlms-agentic-access
  summary_line: 63 operations · 31 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'REST API for TalentLMS providing programmatic access to users, courses, categories, branches, groups, enrollments, and reporting data including test and survey results. Over 50 endpoints support full '
  name: TalentLMS API
  slug: talentlms-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: This section introduces endpoints that perform bulk actions. After invoking any of the below endpoints, their response includes a background task ID.. You can use the `GET api/v2/tasks/:id` endpoint t
  name: TalentLMS Batch Actions API
  slug: talentlms-batch-actions-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Branch API from TalentLMS — 5 operation(s) for branch.
  name: TalentLMS Branch API
  slug: talentlms-branch-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Category API from TalentLMS — 3 operation(s) for category.
  name: TalentLMS Category API
  slug: talentlms-category-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Course API from TalentLMS — 6 operation(s) for course.
  name: TalentLMS Course API
  slug: talentlms-course-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Group API from TalentLMS — 5 operation(s) for group.
  name: TalentLMS Group API
  slug: talentlms-group-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Learning Paths API from TalentLMS — 3 operation(s) for learning paths.
  name: TalentLMS Learning Paths API
  slug: talentlms-learning-paths-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Portal API from TalentLMS — 2 operation(s) for portal.
  name: TalentLMS Portal API
  slug: talentlms-portal-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Task API from TalentLMS — 1 operation(s) for task.
  name: TalentLMS Task API
  slug: talentlms-task-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Timeline API from TalentLMS — 1 operation(s) for timeline.
  name: TalentLMS Timeline API
  slug: talentlms-timeline-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The Unit API from TalentLMS — 2 operation(s) for unit.
  name: TalentLMS Unit API
  slug: talentlms-unit-api
- baseURL: https://{domain}.talentlms.com/api/v2
  baseurl_source: declared
  description: The User API from TalentLMS — 16 operation(s) for user.
  name: TalentLMS User API
  slug: talentlms-user-api
artifact_total: 43
collections:
- collection_type: open
  name: TalentLMS Public Batch Actions API
  slug: open-talentlms-batch-actions-api
- collection_type: open
  name: TalentLMS Public Batch Actions Branch API
  slug: open-talentlms-branch-api
- collection_type: open
  name: TalentLMS Public Batch Actions Category API
  slug: open-talentlms-category-api
- collection_type: open
  name: TalentLMS Public Batch Actions Course API
  slug: open-talentlms-course-api
- collection_type: open
  name: TalentLMS Public Batch Actions Group API
  slug: open-talentlms-group-api
- collection_type: open
  name: TalentLMS Public Batch Actions Learning Paths API
  slug: open-talentlms-learning-paths-api
- collection_type: open
  name: TalentLMS Public Batch Actions Portal API
  slug: open-talentlms-portal-api
- collection_type: open
  name: TalentLMS Public Batch Actions Task API
  slug: open-talentlms-task-api
- collection_type: open
  name: TalentLMS Public Batch Actions Timeline API
  slug: open-talentlms-timeline-api
- collection_type: open
  name: TalentLMS Public Batch Actions Unit API
  slug: open-talentlms-unit-api
- collection_type: open
  name: TalentLMS Public Batch Actions User API
  slug: open-talentlms-user-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.talentlms.com/
- group: other
  href: https://artifacts.apis.io/talentlms/capabilities/talentlms-capability-edges.yml
  title: TalentLMS Business Capability Map
  type: CapabilityMap
  url: capabilities/talentlms-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Trifoia/talentlms-sdk/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Trifoia/talentlms-sdk/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/talentlms/agentic-access/talentlms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talentlms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/talentlms/security/talentlms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talentlms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/talentlms/authentication/talentlms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talentlms-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.talentlms.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.talentlms.com/hc/en-us/articles/24874457011356-TalentLMS-API-V2
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/31867199/2sAY548Kou
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talentlms.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.talentlms.com/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://help.talentlms.com/hc/en-us/sections/9593869767452-Product-News
- group: operate
  title: ''
  type: Support
  url: https://help.talentlms.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://www.talentlms.com/login
- group: start
  title: ''
  type: Signup
  url: https://www.talentlms.com/signup
- group: commercial
  href: https://artifacts.apis.io/talentlms/plans/talentlms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talentlms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/talentlms/rate-limits/talentlms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talentlms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talentlms/finops/talentlms-finops.yml
  title: ''
  type: FinOps
  url: finops/talentlms-finops.yml
created: '2026-06-13'
description: TalentLMS is a cloud-based learning management system (LMS) with a REST API for managing users, courses, categories, branches, groups, and enrollments, as well as accessing completion and assessment report data. The API supports over 50 endpoints covering user and course lifecycle management, group and branch administration, and retrieval of test and survey results. Authentication uses API key-based HTTP Basic Auth on V1 and header-based API keys on V2. TalentLMS V2 introduces versioned requests, clear rate-limit response headers, and a dedicated developer hub.
finops:
- has_sources: false
  method: generated
  name: TalentLMS Finops
  primary_unit: ''
  service_category: ''
  slug: talentlms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talentlms.png
json_schemas:
- name: getuserbranches-response-200
  property_count: 1
  slug: getuserbranches-response-200
- name: getuserbyid-response-200
  property_count: 1
  slug: getuserbyid-response-200
- name: getusercertificates-response-200
  property_count: 1
  slug: getusercertificates-response-200
- name: getusercourses-response-200
  property_count: 1
  slug: getusercourses-response-200
- name: getusergroups-response-200
  property_count: 1
  slug: getusergroups-response-200
- name: getuserresources-response-200
  property_count: 1
  slug: getuserresources-response-200
- name: GroupCourseItem
  property_count: 3
  slug: groupcourseitem
- name: PaginationLinks
  property_count: 5
  slug: paginationlinks
- name: PaginationMeta
  property_count: 1
  slug: paginationmeta
- name: UserGamification
  property_count: 3
  slug: usergamification
- name: UserGamificationBadge
  property_count: 6
  slug: usergamificationbadge
- name: UserListItem
  property_count: 14
  slug: userlistitem
jsonld:
- class_count: 0
  name: Talentlms Context
  property_count: 0
  slug: talentlms
layout: provider
modified: '2026-06-13'
name: TalentLMS
nav: Providers
network: true
overview: 'TalentLMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Batch Actions API, Branch API, and 10 more. Tagged areas include LMS, E-Learning, Training, Courses, and User.


  The TalentLMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TalentLMS''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, release notes, support, and 12 more developer resources.'
plans:
- name: TalentLMS Plans Pricing
  plan_count: 5
  slug: talentlms-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: TalentLMS Rate Limits
  slug: talentlms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TalentLMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: talentlms-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 18.4
      score: 13.5
      weight: 0.15
    - against: base
      contribution: -3.82
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 38.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.31
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 52.7
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/talentlms/talentlms-2026-06-20T194902.png
security:
- kind: authentication
  name: TalentLMS Authentication
  slug: talentlms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TalentLMS Domain Security
  slug: talentlms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talentlms
tags:
- LMS
- E-Learning
- Training
- Courses
- User
- Enrollment
- Education
- Human Resources
- Cloud
website: https://www.talentlms.com/
---
