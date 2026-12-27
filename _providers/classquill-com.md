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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: ClassQuill Agentic Access
  operation_count: 99
  slug: classquill-com-agentic-access
  summary_line: 99 operations · 35 acting
api_count: 1
apis:
- description: The Billing API from ClassQuill — 6 operation(s) for billing.
  name: ClassQuill Billing API
  slug: classquill-com-billing-api
- description: The Blog API from ClassQuill — 3 operation(s) for blog.
  name: ClassQuill Blog API
  slug: classquill-com-blog-api
- description: The Bookings API from ClassQuill — 4 operation(s) for bookings.
  name: ClassQuill Bookings API
  slug: classquill-com-bookings-api
- description: The Coursework API from ClassQuill — 7 operation(s) for coursework.
  name: ClassQuill Coursework API
  slug: classquill-com-coursework-api
- description: The Curriculum API from ClassQuill — 7 operation(s) for curriculum.
  name: ClassQuill Curriculum API
  slug: classquill-com-curriculum-api
- description: The General API from ClassQuill — 21 operation(s) for general.
  name: ClassQuill General API
  slug: classquill-com-general-api
- description: The Operations API from ClassQuill — 5 operation(s) for operations.
  name: ClassQuill Operations API
  slug: classquill-com-operations-api
- description: The Pricing API from ClassQuill — 3 operation(s) for pricing.
  name: ClassQuill Pricing API
  slug: classquill-com-pricing-api
- description: The Reports API from ClassQuill — 1 operation(s) for reports.
  name: ClassQuill Reports API
  slug: classquill-com-reports-api
- description: The Sessions API from ClassQuill — 6 operation(s) for sessions.
  name: ClassQuill Sessions API
  slug: classquill-com-sessions-api
- description: The Students & Parents API from ClassQuill — 11 operation(s) for students & parents.
  name: ClassQuill Students & Parents API
  slug: classquill-com-students-parents-api
- description: The Tutors API from ClassQuill — 7 operation(s) for tutors.
  name: ClassQuill Tutors API
  slug: classquill-com-tutors-api
artifact_total: 70
asyncapis:
- description: ''
  name: Classquill Com Webhooks
  slug: classquill-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/classquill-com/capabilities/classquill-com-capability-edges.yml
  title: ClassQuill Business Capability Map
  type: CapabilityMap
  url: capabilities/classquill-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/classquill-com/agentic-access/classquill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/classquill-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/classquill-com/rate-limits/classquill-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classquill-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classquill-com/plans/classquill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classquill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/rules/classquill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/classquill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/json-ld/classquill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/classquill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/classquill-com/vocabulary/classquill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/classquill-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/classquill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/asyncapi/classquill-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/classquill-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/data-model/classquill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/classquill-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/conventions/classquill-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/classquill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/conventions/classquill-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/classquill-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/classquill-com/authentication/classquill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/classquill-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/errors/classquill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/classquill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/classquill-com/conformance/classquill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/classquill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/classquill-com/llms/classquill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/classquill-com-llms.txt
- group: other
  href: https://artifacts.apis.io/classquill-com/a2a/classquill-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/classquill-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/classquill-com/well-known/classquill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/classquill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/classquill-com/hosts/classquill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/classquill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/classquill-com/vendors/classquill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/classquill-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://classquill.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://classquill.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://classquill.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://classquill.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://classquill.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://classquill.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.classquill.com/guides/org-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.classquill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.classquill.com/introduction
- group: auth
  href: https://artifacts.apis.io/classquill-com/security/classquill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classquill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://classquill.com/
- group: commercial
  href: https://artifacts.apis.io/classquill-com/terms/classquill-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/classquill-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/classquill-com/privacy/classquill-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/classquill-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/classquill-com/eligibility/classquill-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/classquill-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/classquill-com/ai-preferences/classquill-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/classquill-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/classquill-com/data-license/classquill-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/classquill-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.classquill.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.classquill.com/.well-known/skills/index.json
created: '2026-11-03'
description: ClassQuill provides scheduling, invoicing, payroll, and a learning platform for tutoring businesses. It offers an operating system that automates lesson creation, auto‑marks practice, and gives tutors and parents visibility into results. Pricing starts at US$20 per month for the first tutor, with additional tutors at US$6 each.
finops:
- has_sources: true
  method: derived
  name: ClassQuill Finops
  primary_unit: subscription
  service_category: ''
  slug: classquill-com-finops
  template: false
image: https://classquill.com/og-image.png
json_schemas:
- name: AdjustmentCreate
  property_count: 5
  slug: classquill-com-adjustment-create
- name: Adjustment
  property_count: 8
  slug: classquill-com-adjustment
- name: BlogPostCreate
  property_count: 15
  slug: classquill-com-blog-post-create
- name: BlogPost
  property_count: 21
  slug: classquill-com-blog-post
- name: BlogPostUpdate
  property_count: 13
  slug: classquill-com-blog-post-update
- name: BulkInviteRequest
  property_count: 1
  slug: classquill-com-bulk-invite-request
- name: ClassroomCreate
  property_count: 6
  slug: classquill-com-classroom-create
- name: Classroom
  property_count: 12
  slug: classquill-com-classroom
- name: InviteCreate
  property_count: 8
  slug: classquill-com-invite-create
- name: Invoice
  property_count: 13
  slug: classquill-com-invoice
- name: LeadCreate
  property_count: 8
  slug: classquill-com-lead-create
- name: Lead
  property_count: 15
  slug: classquill-com-lead
- name: LessonParticipant
  property_count: 9
  slug: classquill-com-lesson-participant
- name: Location
  property_count: 9
  slug: classquill-com-location
- name: OffboardResult
  property_count: 6
  slug: classquill-com-offboard-result
- name: Page[Adjustment]
  property_count: 2
  slug: classquill-com-page-adjustment
- name: Page[BookingRequest]
  property_count: 2
  slug: classquill-com-page-booking-request
- name: Page[Classroom]
  property_count: 2
  slug: classquill-com-page-classroom
- name: Page[ExpenseClaim]
  property_count: 2
  slug: classquill-com-page-expense-claim
- name: Page[Invoice]
  property_count: 2
  slug: classquill-com-page-invoice
- name: Page[Lead]
  property_count: 2
  slug: classquill-com-page-lead
- name: Page[LessonParticipant]
  property_count: 2
  slug: classquill-com-page-lesson-participant
- name: Page[MileageTrip]
  property_count: 2
  slug: classquill-com-page-mileage-trip
- name: Page[Payment]
  property_count: 2
  slug: classquill-com-page-payment
- name: Page[RateBand]
  property_count: 2
  slug: classquill-com-page-rate-band
- name: Page[RateCell]
  property_count: 2
  slug: classquill-com-page-rate-cell
- name: Page[StudentGroup]
  property_count: 2
  slug: classquill-com-page-student-group
- name: Page[TutorTier]
  property_count: 2
  slug: classquill-com-page-tutor-tier
- name: ParentCreate
  property_count: 6
  slug: classquill-com-parent-create
- name: Parent
  property_count: 9
  slug: classquill-com-parent
- name: PaymentCreate
  property_count: 7
  slug: classquill-com-payment-create
- name: Payment
  property_count: 11
  slug: classquill-com-payment
- name: Payout
  property_count: 8
  slug: classquill-com-payout
- name: RecommendedTutors
  property_count: 3
  slug: classquill-com-recommended-tutors
- name: Result
  property_count: 10
  slug: classquill-com-result
- name: SessionComplete
  property_count: 2
  slug: classquill-com-session-complete
- name: SessionCreate
  property_count: 8
  slug: classquill-com-session-create
- name: Session
  property_count: 15
  slug: classquill-com-session
- name: SessionUpdate
  property_count: 5
  slug: classquill-com-session-update
- name: StudentCreate
  property_count: 9
  slug: classquill-com-student-create
- name: StudentGroup
  property_count: 11
  slug: classquill-com-student-group
- name: Student
  property_count: 9
  slug: classquill-com-student
- name: SubjectList
  property_count: 1
  slug: classquill-com-subject-list
- name: Summary
  property_count: 6
  slug: classquill-com-summary
- name: Tutor
  property_count: 27
  slug: classquill-com-tutor
jsonld:
- class_count: 120
  name: Classquill Com Context
  property_count: 267
  slug: classquill-com-context
layout: provider
modified: '2026-11-03'
name: ClassQuill
nav: Providers
network: true
overview: 'ClassQuill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Billing API, Blog API, Bookings API, and 9 more. Tagged areas include Tutoring, Scheduling, Invoicing, Payroll, and Learning Platform.


  The ClassQuill catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ClassQuill''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 31 more developer resources.'
plans:
- name: ClassQuill Plans Pricing
  plan_count: 2
  slug: classquill-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: ClassQuill Rate Limits
  slug: classquill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ClassQuill API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 8
  slug: classquill-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.45
  coverage:
    artifact_dirs: 39
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 40.5
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClassQuill Authentication
  slug: classquill-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ClassQuill Domain Security
  slug: classquill-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: classquill-com-billing-retrieve-payment
  slug: classquill-com-billing-retrieve-payment
  url: https://artifacts.apis.io/classquill-com/skills/classquill-com-billing-retrieve-payment.md
- name: classquill-com-create-and-get-lead
  slug: classquill-com-create-and-get-lead
  url: https://artifacts.apis.io/classquill-com/skills/classquill-com-create-and-get-lead.md
- name: classquill-com-create-and-list-sessions
  slug: classquill-com-create-and-list-sessions
  url: https://artifacts.apis.io/classquill-com/skills/classquill-com-create-and-list-sessions.md
- name: classquill-com-create-student-and-link-parent
  slug: classquill-com-create-student-and-link-parent
  url: https://artifacts.apis.io/classquill-com/skills/classquill-com-create-student-and-link-parent.md
slug: classquill-com
tags:
- Tutoring
- Scheduling
- Invoicing
- Payroll
- Learning Platform
- Education
website: https://classquill.com/
---
