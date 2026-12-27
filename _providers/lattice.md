---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    pagination_ratio: paginated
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Lattice Agentic Access
  operation_count: 29
  slug: lattice-agentic-access
  summary_line: 29 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Retrieve competencies
  name: Lattice Competencies API
  phrasing_intents:
  - id: getCompetency
    intent: Get a competency
    question: How do I look up one competency by its ID?
  phrasing_ops: 1
  slug: lattice-competencies-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Manage and retrieve department records
  name: Lattice Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List departments
    question: What departments exist in our company?
  - id: getDepartment
    intent: Get a department
    question: How do I look up one department by ID?
  phrasing_ops: 2
  slug: lattice-departments-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Retrieve continuous feedback
  name: Lattice Feedbacks API
  phrasing_intents:
  - id: listFeedbacks
    intent: List continuous feedback
    question: What continuous feedback have people left on me?
  - id: getFeedback
    intent: Get a continuous feedback item
    question: Can I read one feedback item by its ID?
  phrasing_ops: 2
  slug: lattice-feedbacks-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Create and retrieve goal progress updates
  name: Lattice Goal Updates API
  phrasing_intents:
  - id: getGoalUpdates
    intent: List progress updates on a goal
    question: How do I see the progress updates a team member has posted on a goal?
  - id: createGoalUpdate
    intent: Post a progress update on a goal
    question: How do I record progress on a goal?
  - id: getAllGoalUpdates
    intent: List progress updates across all goals
    question: Can I see every progress update across all goals in one list?
  phrasing_ops: 3
  slug: lattice-goal-updates-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Create, read, and update goals and OKRs
  name: Lattice Goals API
  phrasing_intents:
  - id: listGoals
    intent: List goals
    question: Which goals exist in Lattice?
  - id: createGoal
    intent: Create a goal
    question: How do I create a new goal for a team?
  - id: getGoal
    intent: Get a goal
    question: What are the details of a specific goal?
  - id: updateGoal
    intent: Update a goal
    question: How do I change a goal's due date or owners?
  - id: listUserGoals
    intent: List a user's goals
    question: What goals does a particular employee have?
  phrasing_ops: 5
  slug: lattice-goals-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Retrieve information about the authenticated user
  name: Lattice Me API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind my API token
    question: Which user does my current API token belong to?
  phrasing_ops: 1
  slug: lattice-me-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Manage performance review cycles
  name: Lattice Review Cycles API
  phrasing_intents:
  - id: listReviewCycles
    intent: List performance review cycles
    question: Which performance review cycles exist in Lattice?
  - id: getReviewCycle
    intent: Get a performance review cycle
    question: How do I look up one review cycle by ID?
  phrasing_ops: 2
  slug: lattice-review-cycles-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Manage reviewees within a review cycle
  name: Lattice Reviewees API
  phrasing_intents:
  - id: listReviewCycleReviewees
    intent: List reviewees in a review cycle
    question: Who is on a given review cycle?
  phrasing_ops: 1
  slug: lattice-reviewees-api
- baseURL: https://api.latticehq.com/v2
  baseurl_source: contract
  description: Create, update, and submit performance reviews (v2)
  name: Lattice Reviews API
  phrasing_intents:
  - id: createDraftReview
    intent: Save draft responses for a review
    question: How do I save answers for a review before submitting it?
  - id: submitReview
    intent: Submit a drafted review
    question: How do I submit a review that's still in draft?
  - id: updateDraftReview
    intent: Update a draft review
    question: Can I change answers on a review that's still a draft?
  - id: listReviewCycleReviews
    intent: List reviews in a review cycle
    question: Which reviews are part of a given review cycle?
  - id: listRevieweeReviews
    intent: List reviews for a reviewee
    question: What reviews has a particular employee received?
  phrasing_ops: 5
  slug: lattice-reviews-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Retrieve tags used across goals and feedback
  name: Lattice Tags API
  phrasing_intents:
  - id: listTags
    intent: List all tags
    question: What tags are defined in my Lattice instance?
  - id: getTag
    intent: Get a tag by ID
    question: How do I look up one tag by its ID?
  phrasing_ops: 2
  slug: lattice-tags-api
- baseURL: https://api.latticehq.com/v1
  baseurl_source: declared
  description: Manage and retrieve user records
  name: Lattice Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the talent system
    question: Who are the active users in our talent system?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user's profile by ID?
  - id: listUserDirectReports
    intent: List a user's direct reports
    question: Who reports directly to a given user?
  - id: listUserTasks
    intent: List tasks assigned to a user
    question: What tasks are assigned to a specific user?
  - id: listUserCustomAttributes
    intent: List custom attributes for a user
    question: What custom attribute values are set on a user?
  phrasing_ops: 5
  slug: lattice-users-api
artifact_total: 34
collections:
- collection_type: open
  name: Lattice HRIS Competencies API
  slug: open-lattice-competencies-api
- collection_type: open
  name: Lattice HRIS Competencies Departments API
  slug: open-lattice-departments-api
- collection_type: open
  name: Lattice HRIS Competencies Feedbacks API
  slug: open-lattice-feedbacks-api
- collection_type: open
  name: Lattice HRIS Competencies Goal Updates API
  slug: open-lattice-goal-updates-api
- collection_type: open
  name: Lattice HRIS Competencies Goals API
  slug: open-lattice-goals-api
- collection_type: open
  name: Lattice HRIS Competencies Me API
  slug: open-lattice-me-api
- collection_type: open
  name: Lattice HRIS Competencies Tags API
  slug: open-lattice-tags-api
- collection_type: open
  name: Lattice HRIS Competencies Users API
  slug: open-lattice-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lattice/overview
- group: other
  href: https://artifacts.apis.io/lattice/capabilities/lattice-capability-edges.yml
  title: Lattice Business Capability Map
  type: CapabilityMap
  url: capabilities/lattice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lattice/agentic-access/lattice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lattice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lattice/security/lattice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lattice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lattice/security/lattice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lattice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lattice/authentication/lattice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lattice-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lattice.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lattice.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lattice-hq
- group: other
  title: ''
  type: X
  url: https://x.com/latticehq
- group: company
  title: ''
  type: Blog
  url: https://lattice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lattice.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.latticehq.com
- group: commercial
  href: https://artifacts.apis.io/lattice/plans/lattice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lattice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lattice/rate-limits/lattice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lattice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lattice/finops/lattice-finops.yml
  title: ''
  type: FinOps
  url: finops/lattice-finops.yml
- group: docs
  href: https://artifacts.apis.io/lattice/json-schema/lattice-goal.json
  title: ''
  type: JSONSchema
  url: json-schema/lattice-goal.json
- group: docs
  href: https://artifacts.apis.io/lattice/json-schema/lattice-user.json
  title: ''
  type: JSONSchema
  url: json-schema/lattice-user.json
- group: docs
  href: https://artifacts.apis.io/lattice/json-schema/lattice-review-cycle.json
  title: ''
  type: JSONSchema
  url: json-schema/lattice-review-cycle.json
- group: design
  href: https://artifacts.apis.io/lattice/json-ld/lattice-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/lattice-context.jsonld
- group: design
  href: https://artifacts.apis.io/lattice/vocabulary/lattice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lattice-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/lattice/examples/lattice-list-goals-example.json
  title: ''
  type: Examples
  url: examples/lattice-list-goals-example.json
- group: build
  href: https://artifacts.apis.io/lattice/examples/lattice-create-goal-example.json
  title: ''
  type: Examples
  url: examples/lattice-create-goal-example.json
- group: build
  href: https://artifacts.apis.io/lattice/examples/lattice-create-draft-review-example.json
  title: ''
  type: Examples
  url: examples/lattice-create-draft-review-example.json
created: 2026-06-12
description: 'Lattice is a people management platform used by over 5,000 companies to run performance reviews, track OKRs and goals, collect employee engagement survey data, manage compensation, and handle core HR (HRIS) workflows. The platform exposes two public REST APIs: the Lattice Talent API (v1) for performance, goals, feedback, and review data, and the Lattice HRIS API (v2) for employee records and organizational data. Both APIs use API-key authentication and are documented on the Lattice Developer Hub at developers.lattice.com. Lattice integrates with Slack, Gmail, Microsoft Teams, Salesforce, BambooHR, Okta, and other enterprise tools, and supports SCIM provisioning for identity management.'
examples:
- key_count: 2
  name: Lattice Create Draft Review Example
  slug: lattice-create-draft-review-example
- key_count: 2
  name: Lattice Create Goal Example
  slug: lattice-create-goal-example
- key_count: 4
  name: Lattice List Goals Example
  slug: lattice-list-goals-example
finops:
- has_sources: false
  method: generated
  name: Lattice Finops
  primary_unit: ''
  service_category: ''
  slug: lattice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lattice.png
json_schemas:
- name: Goal
  property_count: 27
  slug: lattice-goal
- name: ReviewCycle
  property_count: 18
  slug: lattice-review-cycle
- name: User
  property_count: 24
  slug: lattice-user
jsonld:
- class_count: 74
  name: Lattice Context
  property_count: 28
  slug: lattice-context
layout: provider
modified: '2026-06-12'
name: Lattice
nav: Providers
network: true
overview: 'Lattice publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Competencies API, Departments API, Feedbacks API, and 8 more. Tagged areas include Human Resources, People Management, Performance Management, OKRs, and Goals.


  The Lattice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lattice''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, and 19 more developer resources.'
plans:
- name: Lattice Plans Pricing
  plan_count: 6
  slug: lattice-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Lattice Rate Limits
  slug: lattice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lattice — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: lattice-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.1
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
    base: 38.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 67.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
screenshot: https://apis.io/screenshots/lattice/lattice-2026-06-20T184350.png
security:
- kind: authentication
  name: Lattice Authentication
  slug: lattice-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lattice Domain Security
  slug: lattice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lattice Trust Center
  slug: lattice-trust-center
  summary_line: SOC 2, GDPR
slug: lattice
tags:
- Human Resources
- People Management
- Performance Management
- OKRs
- Goals
- Employee Engagement
- HRIS
- Compensation
- Feedback
- Surveys
website: https://lattice.com
---
