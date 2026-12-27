---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Google Classroom Agentic Access
  operation_count: 105
  slug: google-classroom-agentic-access
  summary_line: 105 operations · 61 acting
api_count: 4
apis:
- baseURL: https://classroom.googleapis.com
  baseurl_source: declared
  description: The Courses API from Google Classroom — 9 operation(s) for courses.
  name: Google Classroom Courses API
  phrasing_intents:
  - id: classroom.courses.get
    intent: Get a course
    question: How do I look up a course's name, section and room?
  - id: classroom.courses.update
    intent: Replace a course's details
    question: How do I rename a course or change its room?
  - id: classroom.courses.delete
    intent: Delete a course
    question: How do I permanently delete a course?
  - id: classroom.courses.patch
    intent: Change selected course fields
    question: Can I change just a course's description without resending everything?
  - id: classroom.courses.getGradingPeriodSettings
    intent: Get a course's grading periods
    question: What grading periods are set up in a course?
  - id: classroom.courses.updateGradingPeriodSettings
    intent: Update a course's grading periods
    question: How do I add a new grading period to a course?
  - id: classroom.courses.create
    intent: Create a course
    question: How do I create a new course for the upcoming term?
  - id: classroom.courses.list
    intent: List my courses
    question: Which courses do I teach or have access to?
  phrasing_ops: 90
  slug: google-classroom-courses-api
- baseURL: https://classroom.googleapis.com
  baseurl_source: declared
  description: The Invitations API from Google Classroom — 1 operation(s) for invitations.
  name: Google Classroom Invitations API
  phrasing_intents:
  - id: classroom.invitations.get
    intent: Get a course invitation
    question: What is the status of a specific invitation to a course?
  - id: classroom.invitations.delete
    intent: Delete a course invitation
    question: How do I withdraw an invitation to a course?
  - id: classroom.invitations.list
    intent: List course invitations
    question: Which invitations have been sent to a particular course?
  - id: classroom.invitations.create
    intent: Invite a user to a course
    question: How do I invite a teacher or student to a course?
  - id: classroom.invitations.accept
    intent: Accept a course invitation
    question: How does a teacher accept an invitation to join a course?
  phrasing_ops: 5
  slug: google-classroom-invitations-api
- baseURL: https://classroom.googleapis.com
  baseurl_source: declared
  description: The Registrations API from Google Classroom — 2 operation(s) for registrations.
  name: Google Classroom Registrations API
  phrasing_intents:
  - id: classroom.registrations.create
    intent: Register a feed for Classroom notifications
    question: How do I get Classroom roster changes pushed to a Cloud Pub/Sub topic?
  - id: classroom.registrations.delete
    intent: Unregister a Classroom notification feed
    question: How do I stop Classroom from sending notifications for a feed?
  phrasing_ops: 2
  slug: google-classroom-registrations-api
- baseURL: https://classroom.googleapis.com
  baseurl_source: declared
  description: The User Profiles API from Google Classroom — 1 operation(s) for user profiles.
  name: Google Classroom User Profiles API
  phrasing_intents:
  - id: classroom.userProfiles.get
    intent: Get a user profile
    question: Can I look up a student's profile by their email?
  - id: classroom.userProfiles.guardianInvitations.create
    intent: Send a guardian invitation
    question: How do I invite a parent to be a guardian for a student?
  - id: classroom.userProfiles.guardianInvitations.list
    intent: List guardian invitations
    question: Which guardian invitations have been sent to a particular email address?
  - id: classroom.userProfiles.guardianInvitations.patch
    intent: Withdraw a guardian invitation
    question: Can I withdraw a guardian invitation before the parent accepts it?
  - id: classroom.userProfiles.guardianInvitations.get
    intent: Get a guardian invitation
    question: Can I check the status of one guardian invitation?
  - id: classroom.userProfiles.guardians.delete
    intent: Remove a guardian
    question: How do I remove a guardian from a student?
  - id: classroom.userProfiles.guardians.get
    intent: Get a guardian
    question: Can I look up one guardian linked to a student?
  - id: classroom.userProfiles.guardians.list
    intent: List guardians
    question: Who are the guardians linked to a student?
  phrasing_ops: 8
  slug: google-classroom-user-profiles-api
artifact_total: 27
asyncapis:
- description: ''
  name: Google Classroom Webhooks
  slug: google-classroom-webhooks
collections:
- collection_type: postman
  name: Google Classroom Courses API
  slug: postman-google-classroom-courses-api
- collection_type: postman
  name: Google Classroom Courses Invitations API
  slug: postman-google-classroom-invitations-api
- collection_type: postman
  name: Google Classroom Courses userProfiles API
  slug: postman-google-classroom-userprofiles-api
- collection_type: open
  name: Google Classroom Courses API
  slug: open-google-classroom-courses-api
- collection_type: open
  name: Google Classroom Courses Invitations API
  slug: open-google-classroom-invitations-api
- collection_type: open
  name: Google Classroom Courses userProfiles API
  slug: open-google-classroom-userprofiles-api
- collection_type: open
  name: Google Classroom API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-classroom/rules/google-classroom-rules.yml
  title: ''
  type: Spectral
  url: rules/google-classroom-rules.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/rules/google-classroom-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-classroom-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/json-ld/google-classroom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-classroom-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-classroom/vocabulary/google-classroom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-classroom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-classroom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/asyncapi/google-classroom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-classroom-webhooks.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/data-model/google-classroom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-classroom-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-classroom/changelog/google-classroom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-classroom-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/conventions/google-classroom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-classroom-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/lifecycle/google-classroom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-classroom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/errors/google-classroom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-classroom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-classroom/conformance/google-classroom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-classroom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-classroom/llms/google-classroom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-classroom-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-classroom/well-known/google-classroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-classroom-security.txt
- group: agent
  href: https://artifacts.apis.io/google-classroom/well-known/google-classroom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-classroom-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-classroom/hosts/google-classroom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-classroom-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-classroom/integrations/google-classroom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-classroom-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-classroom/packages/google-classroom-packages.yml
  title: ''
  type: SDKs
  url: packages/google-classroom-packages.yml
- group: build
  href: https://artifacts.apis.io/google-classroom/packages/google-classroom-packages.yml
  title: ''
  type: Packages
  url: packages/google-classroom-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S67443197:1794444130842153
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: auth
  href: https://artifacts.apis.io/google-classroom/authentication/google-classroom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-classroom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-classroom/scopes/google-classroom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-classroom-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-classroom/plans/google-classroom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-classroom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-classroom/rate-limits/google-classroom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-classroom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-classroom/finops/google-classroom-finops.yml
  title: ''
  type: FinOps
  url: finops/google-classroom-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-classroom/capabilities/google-classroom-capability-edges.yml
  title: Google Classroom Business Capability Map
  type: CapabilityMap
  url: capabilities/google-classroom-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-classroom/overview
- group: agent
  href: https://artifacts.apis.io/google-classroom/agentic-access/google-classroom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-classroom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-classroom/security/google-classroom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-classroom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-classroom/security/google-classroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-classroom-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/workspace/classroom
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/classroom/guides/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: commercial
  title: ''
  type: Pricing
  url: https://edu.google.com/workspace-for-education/editions/overview/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/workspace/classroom/support
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/
- group: design
  href: https://artifacts.apis.io/google-classroom/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-classroom/terms/google-classroom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-classroom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-classroom/privacy/google-classroom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-classroom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-classroom/eligibility/google-classroom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-classroom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-classroom/data-license/google-classroom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-classroom-data-license.yml
created: '2026-03-13'
description: The Google Classroom API provides programmatic access to Google Classroom, enabling management of courses, coursework, student submissions, rosters, and invitations. It supports creating and organizing courses, distributing assignments and materials, managing student and teacher enrollments, tracking submissions and grades, and integrating with third-party educational tools through add-on attachments.
finops:
- has_sources: true
  method: derived
  name: Google Classroom Finops
  primary_unit: user
  service_category: ''
  slug: google-classroom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-classroom.png
jsonld:
- class_count: 20
  name: Google Classroom Context
  property_count: 43
  slug: google-classroom-context
- class_count: 4
  name: Json Ld Context
  property_count: 7
  slug: json-ld
layout: provider
modified: '2026-05-19'
name: Google Classroom
nav: Providers
network: true
overview: 'Google Classroom is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Courses API, Invitations API, Registrations API, and 1 more. Tagged areas include Assignments, Classroom, Courses, Education, and Google.


  The Google Classroom catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Google Classroom''s developer surface includes changelog, sandbox, documentation, authentication, developer portal, getting-started guide, pricing, and 42 more developer resources.'
plans:
- name: Google Classroom Plans Pricing
  plan_count: 3
  slug: google-classroom-plans-pricing
- name: Google Classroom Price Estimates
  plan_count: 0
  slug: google-classroom-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Google Classroom Rate Limits
  slug: google-classroom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Classroom — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-classroom-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Google Classroom API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 3
  slug: google-classroom-rules
scopes:
- name: Google Classroom Scopes
  scope_count: 24
  slug: google-classroom-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 18.4
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.91
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.2
    catalog_earned_first_party: 24.0
    catalog_gap: 25.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-classroom/google-classroom-2026-06-20T182040.png
security:
- kind: authentication
  name: Google Classroom Authentication
  slug: google-classroom-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Classroom Domain Security
  slug: google-classroom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Classroom Vulnerability Disclosure
  slug: google-classroom-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-classroom-manage-coursework
  slug: google-classroom-manage-coursework
  url: https://artifacts.apis.io/google-classroom/skills/google-classroom-manage-coursework.md
- name: google-classroom-roster-notifications
  slug: google-classroom-roster-notifications
  url: https://artifacts.apis.io/google-classroom/skills/google-classroom-roster-notifications.md
slug: google-classroom
tags:
- Assignments
- Classroom
- Courses
- Education
- Google
- Google Workspace
- Students
website: https://www.google.com/
---
