---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Clever Agentic Access
  operation_count: 74
  slug: clever-agentic-access
  summary_line: 74 operations · 4 acting
api_count: 2
apis:
- description: OAuth 2.0, OIDC, and SAML-based single sign-on integration that enables application partners to authenticate students, teachers, and staff through the Clever portal. Issues bearer access tokens scoped
  name: Clever Single Sign-On API
  slug: clever-single-sign-on-api
- baseURL: https://api.clever.com/v3.1
  baseurl_source: declared
  description: Delta-sync event stream API that notifies application partners of changes to roster data (creates, updates, deletes) within a district. Must be enabled via the application dashboard and uses a distric
  name: Clever Events API
  phrasing_intents:
  - id: getEvents
    intent: List events
    question: What events have happened in a school?
  - id: getEvent
    intent: Get an event
    question: How do I look up one event by id?
  phrasing_ops: 2
  slug: clever-events-api
- baseURL: https://api.clever.com
  baseurl_source: declared
  description: The Assignments API from Clever — 3 operation(s) for assignments.
  name: Clever Assignments API
  phrasing_intents:
  - id: createAssignmentForSection
    intent: Create an assignment in a section
    question: How do I post a new assignment to a class section?
  - id: deleteAssignmentForSection
    intent: Delete an assignment from a section
    question: How do I remove an assignment from a class section?
  - id: getAssignmentForSection
    intent: Get an assignment in a section
    question: What are the due date and points of a specific assignment in a section?
  - id: updateAssignmentForSection
    intent: Update an assignment in a section
    question: Can I change the due date of an assignment I already posted?
  - id: getSubmissionsForAssignment
    intent: List submissions for an assignment
    question: Which students have submitted an assignment in a section?
  phrasing_ops: 5
  slug: clever-assignments-api
- baseURL: https://api.clever.com
  baseurl_source: declared
  description: The Districts API from Clever — 2 operation(s) for districts.
  name: Clever Districts API
  phrasing_intents:
  - id: getDistricts
    intent: List the district(s) for my bearer token
    question: Which district does my bearer token belong to?
  - id: getDistrict
    intent: Get a district
    question: What are the details of a specific district?
  - id: getAdminsForDistrict
    intent: List admins of a district
    question: Who are the admins of a district?
  - id: getSchoolsForDistrict
    intent: List schools in a district
    question: Which schools belong to a district?
  - id: getSectionsForDistrict
    intent: List sections in a district
    question: Which sections are set up for a district?
  - id: getDistrictStatus
    intent: Get a district's status
    question: Is my district active and ready?
  - id: getStudentsForDistrict
    intent: List students in a district
    question: Who are the students enrolled in a district?
  - id: getTeachersForDistrict
    intent: List teachers in a district
    question: Which teachers work in a district?
  phrasing_ops: 8
  slug: clever-districts-api
- baseURL: https://api.clever.com
  baseurl_source: declared
  description: The Schools API from Clever — 7 operation(s) for schools.
  name: Clever Schools API
  phrasing_intents:
  - id: getSchools
    intent: List schools
    question: Which schools are in the Clever data?
  - id: getSchool
    intent: Get a school
    question: What are the details of one school?
  - id: getDistrictForSchool
    intent: Get a school's district
    question: Which district does a school belong to?
  - id: getSectionsForSchool
    intent: List sections at a school
    question: What sections are taught at a school?
  - id: getStudentsForSchool
    intent: List students at a school
    question: Who are the students enrolled at a school?
  - id: getTeachersForSchool
    intent: List teachers at a school
    question: Who are the teachers at a school?
  phrasing_ops: 6
  slug: clever-schools-api
- baseURL: https://api.clever.com
  baseurl_source: declared
  description: The Sections API from Clever — 8 operation(s) for sections.
  name: Clever Sections API
  phrasing_intents:
  - id: getSections
    intent: List sections
    question: Which sections are set up in a school district?
  - id: getSection
    intent: Get a section
    question: What grade level and subject does a section cover?
  - id: getDistrictForSection
    intent: Get the district a section belongs to
    question: Which district is a section part of?
  - id: getSchoolForSection
    intent: Get the school a section belongs to
    question: Which school is a section taught at?
  - id: getStudentsForSection
    intent: List students in a section
    question: Who are the students enrolled in a section?
  - id: getTeacherForSection
    intent: Get the primary teacher of a section
    question: Who is the main teacher of a section?
  - id: getTeachersForSection
    intent: List all teachers for a section
    question: Which teachers are assigned to a section?
  phrasing_ops: 7
  slug: clever-sections-api
- baseURL: https://api.clever.com
  baseurl_source: declared
  description: The Submissions API from Clever — 1 operation(s) for submissions.
  name: Clever Submissions API
  phrasing_intents:
  - id: getSubmissionForAssignment
    intent: Get one student's submission
    question: How do I see a student's submission on an assignment?
  - id: updateSubmissionForAssignment
    intent: Grade or update a student's submission
    question: How do I grade a student's submission on an assignment?
  phrasing_ops: 2
  slug: clever-submissions-api
- baseURL: https://api.clever.com/v1.2
  baseurl_source: declared
  description: The Contacts API from Clever — 4 operation(s) for contacts.
  name: Clever Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List student contacts
    question: Which student contacts are in my district?
  - id: getContact
    intent: Get a student contact
    question: What are the details of one student contact?
  - id: getDistrictForStudentContact
    intent: Get the district a student contact belongs to
    question: Which district does a student contact belong to?
  - id: getStudentForContact
    intent: Get the student behind a contact
    question: Which student is behind a student contact?
  phrasing_ops: 4
  slug: clever-contacts-api
- baseURL: https://api.clever.com/v1.2
  baseurl_source: declared
  description: The District Admins API from Clever — 2 operation(s) for district admins.
  name: Clever District Admins API
  phrasing_intents:
  - id: getDistrictAdmins
    intent: List district admins
    question: Who are the district admins in my district?
  - id: getDistrictAdmin
    intent: Get a district admin
    question: How do I look up a district admin by ID?
  phrasing_ops: 2
  slug: clever-district-admins-api
- baseURL: https://api.clever.com/v1.2
  baseurl_source: declared
  description: The School Admins API from Clever — 3 operation(s) for school admins.
  name: Clever School Admins API
  phrasing_intents:
  - id: getSchoolAdmins
    intent: List school admins
    question: Who are the school admins in my district?
  - id: getSchoolAdmin
    intent: Get a school admin
    question: What schools does a particular school admin have access to?
  - id: getSchoolsForSchoolAdmin
    intent: List schools a school admin can access
    question: Which schools can a given school admin access?
  phrasing_ops: 3
  slug: clever-school-admins-api
- baseURL: https://api.clever.com/v1.2
  baseurl_source: declared
  description: The Students API from Clever — 7 operation(s) for students.
  name: Clever Students API
  phrasing_intents:
  - id: getStudents
    intent: List students
    question: How do I get all students in a district?
  - id: getStudent
    intent: Get a student
    question: How do I look up one student by ID?
  - id: getContactsForStudent
    intent: Get a student's contacts
    question: Who are the emergency contacts for a student?
  - id: getDistrictForStudent
    intent: Get a student's district
    question: Which district is a student enrolled in?
  - id: getSchoolForStudent
    intent: Get a student's primary school
    question: What school is a student's primary school?
  - id: getSectionsForStudent
    intent: Get a student's sections
    question: Which classes is a student enrolled in?
  - id: getTeachersForStudent
    intent: Get a student's teachers
    question: Who are the teachers of a student?
  phrasing_ops: 7
  slug: clever-students-api
- baseURL: https://api.clever.com/v1.2
  baseurl_source: declared
  description: The Teachers API from Clever — 7 operation(s) for teachers.
  name: Clever Teachers API
  phrasing_intents:
  - id: getTeachers
    intent: List teachers
    question: How do I get a list of teachers in a district?
  - id: getTeacher
    intent: Get a teacher
    question: What does a single teacher record contain?
  - id: getDistrictForTeacher
    intent: Get a teacher's district
    question: Which district does a given teacher belong to?
  - id: getGradeLevelsForTeacher
    intent: Get grade levels a teacher teaches
    question: What grade levels does a teacher cover across their sections?
  - id: getSchoolForTeacher
    intent: Get a teacher's school
    question: Which school is a teacher assigned to?
  - id: getSectionsForTeacher
    intent: List sections a teacher teaches
    question: Which sections is a particular teacher assigned to?
  - id: getStudentsForTeacher
    intent: List students a teacher teaches
    question: Who are the students in a teacher's sections?
  phrasing_ops: 7
  slug: clever-teachers-api
artifact_total: 42
collections:
- collection_type: open
  name: Data Assignments API
  slug: open-clever-assignments-api
- collection_type: open
  name: Data Assignments Courses API
  slug: open-clever-courses-api
- collection_type: open
  name: Data Assignments Districts API
  slug: open-clever-districts-api
- collection_type: open
  name: Data Assignments Events API
  slug: open-clever-events-api
- collection_type: open
  name: Data Assignments Resources API
  slug: open-clever-resources-api
- collection_type: open
  name: Data Assignments Schools API
  slug: open-clever-schools-api
- collection_type: open
  name: Data Assignments Sections API
  slug: open-clever-sections-api
- collection_type: open
  name: Data Assignments Submissions API
  slug: open-clever-submissions-api
- collection_type: open
  name: Data Assignments Terms API
  slug: open-clever-terms-api
- collection_type: open
  name: Data Assignments Users API
  slug: open-clever-users-api
common:
- group: other
  href: https://artifacts.apis.io/clever/capabilities/clever-capability-edges.yml
  title: Clever Business Capability Map
  type: CapabilityMap
  url: capabilities/clever-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clever/agentic-access/clever-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clever-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clever/security/clever-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clever-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clever/security/clever-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clever-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clever/security/clever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clever-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clever/authentication/clever-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clever-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clever/scopes/clever-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clever-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://clever.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.clever.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/clever-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clever-inc-/
- group: company
  title: ''
  type: Blog
  url: https://www.clever.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clever.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clever.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/clever
- group: commercial
  href: https://artifacts.apis.io/clever/plans/clever-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clever-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clever/rate-limits/clever-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clever-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clever/finops/clever-finops.yml
  title: ''
  type: FinOps
  url: finops/clever-finops.yml
- group: design
  href: https://artifacts.apis.io/clever/vocabulary/clever-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clever-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clever/json-ld/clever-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/clever-context.jsonld
- group: docs
  href: https://artifacts.apis.io/clever/json-schema/clever-user.json
  title: ''
  type: JSONSchema
  url: json-schema/clever-user.json
- group: docs
  href: https://artifacts.apis.io/clever/json-schema/clever-student.json
  title: ''
  type: JSONSchema
  url: json-schema/clever-student.json
- group: docs
  href: https://artifacts.apis.io/clever/json-schema/clever-school.json
  title: ''
  type: JSONSchema
  url: json-schema/clever-school.json
- group: docs
  href: https://artifacts.apis.io/clever/json-schema/clever-section.json
  title: ''
  type: JSONSchema
  url: json-schema/clever-section.json
- group: build
  href: https://artifacts.apis.io/clever/examples/clever-user-example.json
  title: ''
  type: Examples
  url: examples/clever-user-example.json
- group: build
  href: https://artifacts.apis.io/clever/examples/clever-student-example.json
  title: ''
  type: Examples
  url: examples/clever-student-example.json
- group: build
  href: https://artifacts.apis.io/clever/examples/clever-district-example.json
  title: ''
  type: Examples
  url: examples/clever-district-example.json
- group: build
  href: https://artifacts.apis.io/clever/examples/clever-section-example.json
  title: ''
  type: Examples
  url: examples/clever-section-example.json
created: 2026-06-13
description: Clever is a K-12 EdTech identity platform that provides a unified single sign-on portal and roster synchronization service used by over 111,000 US schools, including 95 of the largest 100 districts. The Clever REST API enables application partners to securely access real-time student roster data, school and district information, class and section data, and user identity records through a single integration. Clever Complete offers Secure Sync for district-managed rostering, LMS Connect for gradebook syncing, and Single Sign-On via OAuth 2.0, OIDC, and SAML, eliminating the need for per-SIS integrations. Approximately 60 percent of US students log in monthly through Clever, making it the de facto identity layer for K-12 EdTech applications across the United States.
examples:
- key_count: 2
  name: Clever District Example
  slug: clever-district-example
- key_count: 2
  name: Clever Section Example
  slug: clever-section-example
- key_count: 2
  name: Clever Student Example
  slug: clever-student-example
- key_count: 2
  name: Clever User Example
  slug: clever-user-example
finops:
- has_sources: false
  method: generated
  name: Clever Finops
  primary_unit: ''
  service_category: ''
  slug: clever-finops
  template: true
graphqls:
- description: Clever provides a native GraphQL API endpoint alongside its REST API, offering a flexible query interface for K-12 education roster data. The GraphQL API allows application partners to request precise
  name: Clever GraphQL API
  slug: clever-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clever.png
json_schemas:
- name: School
  property_count: 16
  slug: clever-school
- name: Section
  property_count: 18
  slug: clever-section
- name: Student
  property_count: 28
  slug: clever-student
- name: User
  property_count: 8
  slug: clever-user
jsonld:
- class_count: 68
  name: Clever Context
  property_count: 17
  slug: clever-context
layout: provider
modified: '2026-09-16'
name: Clever
nav: Providers
network: true
overview: 'Clever publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Events API, Assignments API, Districts API, and 9 more. Tagged areas include Education, K-12, EdTech, SSO, and Rostering.


  The Clever catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clever''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, and 23 more developer resources.'
plans:
- name: Clever Plans Pricing
  plan_count: 3
  slug: clever-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Clever Rate Limits
  slug: clever-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Clever — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: clever-jsonschema-spectral-rules
scopes:
- name: Clever Scopes
  scope_count: 5
  slug: clever-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 18.4
      score: 36.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 71.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 72.7
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clever/clever-2026-06-20T174509.png
security:
- kind: authentication
  name: Clever Authentication
  slug: clever-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Clever Domain Security
  slug: clever-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clever Vulnerability Disclosure
  slug: clever-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clever Trust Center
  slug: clever-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: clever
tags:
- Education
- K-12
- EdTech
- SSO
- Rostering
- Identity
- Student Data
- LMS
- SIS
- Identity Federation
website: https://clever.com
---
