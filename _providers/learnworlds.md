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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LearnWorlds Agentic Access
  operation_count: 18
  slug: learnworlds-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Read the school's courses and their contents.
  name: LearnWorlds Courses API
  slug: learnworlds-courses-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Enroll and unenroll users on courses, bundles, and subscriptions.
  name: LearnWorlds Enrollments API
  slug: learnworlds-enrollments-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Read payments, subscriptions, and transactions.
  name: LearnWorlds Payments API
  slug: learnworlds-payments-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Read per-user course progress and completion.
  name: LearnWorlds Progress API
  slug: learnworlds-progress-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: List tags and attach / detach them from users.
  name: LearnWorlds Tags API
  slug: learnworlds-tags-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Manage school users (students / members) and their profiles.
  name: LearnWorlds Users API
  slug: learnworlds-users-api
- baseURL: https://{school}.learnworlds.com/admin/api/v2
  baseurl_source: declared
  description: Manage webhook subscriptions for school events.
  name: LearnWorlds Webhooks API
  slug: learnworlds-webhooks-api
artifact_total: 40
collections:
- collection_type: open
  name: LearnWorlds Courses API
  slug: open-learnworlds-courses-api
- collection_type: open
  name: LearnWorlds Courses Enrollments API
  slug: open-learnworlds-enrollments-api
- collection_type: open
  name: LearnWorlds Courses Payments API
  slug: open-learnworlds-payments-api
- collection_type: open
  name: LearnWorlds Courses Progress API
  slug: open-learnworlds-progress-api
- collection_type: open
  name: LearnWorlds Courses Tags API
  slug: open-learnworlds-tags-api
- collection_type: open
  name: LearnWorlds Courses Users API
  slug: open-learnworlds-users-api
- collection_type: open
  name: LearnWorlds Courses Webhooks API
  slug: open-learnworlds-webhooks-api
- collection_type: open
  name: LearnWorlds API
  slug: open-learnworlds
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.learnworlds.com/docs/lms-for-hr/
- group: design
  href: https://artifacts.apis.io/learnworlds/rules/learnworlds-rules.yml
  title: ''
  type: Spectral
  url: rules/learnworlds-rules.yml
- group: design
  href: https://artifacts.apis.io/learnworlds/json-ld/learnworlds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/learnworlds-context.jsonld
- group: design
  href: https://artifacts.apis.io/learnworlds/vocabulary/learnworlds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/learnworlds-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/learnworlds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/learnworlds/data-model/learnworlds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/learnworlds-data-model.yml
- group: design
  href: https://artifacts.apis.io/learnworlds/errors/learnworlds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/learnworlds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/learnworlds/conformance/learnworlds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/learnworlds-conformance.yml
- group: agent
  href: https://artifacts.apis.io/learnworlds/well-known/learnworlds-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/learnworlds-well-known.yml
- group: other
  href: https://artifacts.apis.io/learnworlds/hosts/learnworlds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/learnworlds-hosts.yml
- group: build
  href: https://artifacts.apis.io/learnworlds/integrations/learnworlds-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/learnworlds-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/learnworlds/vendors/learnworlds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/learnworlds-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.learnworlds.com/product/integrations/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.learnworlds.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.learnworlds.com/support/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.learnworlds.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.learnworlds.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.learnworlds.com/company/press/
- group: start
  title: ''
  type: Login
  url: https://account.learnworlds.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.learnworlds.com/whats-new/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.learnworlds.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.learnworlds.com/pricing/
- group: other
  href: https://artifacts.apis.io/learnworlds/capabilities/learnworlds-capability-edges.yml
  title: LearnWorlds Business Capability Map
  type: CapabilityMap
  url: capabilities/learnworlds-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/learnworlds/agentic-access/learnworlds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/learnworlds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/learnworlds/security/learnworlds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnworlds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/learnworlds/authentication/learnworlds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/learnworlds-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/learnworlds
- group: company
  title: ''
  type: Website
  url: https://www.learnworlds.com
- group: commercial
  href: https://artifacts.apis.io/learnworlds/plans/learnworlds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/learnworlds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/learnworlds/rate-limits/learnworlds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/learnworlds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/learnworlds/finops/learnworlds-finops.yml
  title: ''
  type: FinOps
  url: finops/learnworlds-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.learnworlds.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.learnworlds.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.learnworlds.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.learnworlds.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://learnworlds.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://learnworlds.com/.well-known/skills/index.json
created: '2026-07-05'
description: LearnWorlds provides a comprehensive Learning Management System (LMS) that enables creators, trainers, and businesses to build, brand, and sell online schools. The platform offers flexible course creation, website building, marketing tools, AI features, mobile app support, SCORM compliance, interactive video, and robust analytics. It supports subscriptions, bundles, certifications, custom user roles, and white‑label solutions. LearnWorlds also supplies a REST API (v2) per school for managing users, courses, enrollments, payments, progress, tags, and webhooks, secured via OAuth2 client credentials. The service is offered as a SaaS solution with plan‑gated API access for Learning Center and High Volume customers.
finops:
- has_sources: true
  method: generated
  name: LearnWorlds Finops
  primary_unit: ''
  service_category: Education and Learning Management
  slug: learnworlds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/learnworlds.png
json_schemas:
- name: CourseList
  property_count: 2
  slug: learnworlds-course-list
- name: Course
  property_count: 7
  slug: learnworlds-course
- name: EnrollmentInput
  property_count: 5
  slug: learnworlds-enrollment-input
- name: EnrollmentList
  property_count: 2
  slug: learnworlds-enrollment-list
- name: Enrollment
  property_count: 5
  slug: learnworlds-enrollment
- name: GenericSuccess
  property_count: 1
  slug: learnworlds-generic-success
- name: PaymentList
  property_count: 2
  slug: learnworlds-payment-list
- name: ProgressList
  property_count: 2
  slug: learnworlds-progress-list
- name: SubscriptionList
  property_count: 2
  slug: learnworlds-subscription-list
- name: TagInput
  property_count: 1
  slug: learnworlds-tag-input
- name: UserInput
  property_count: 7
  slug: learnworlds-user-input
- name: UserList
  property_count: 2
  slug: learnworlds-user-list
- name: User
  property_count: 10
  slug: learnworlds-user
- name: WebhookInput
  property_count: 2
  slug: learnworlds-webhook-input
- name: Webhook
  property_count: 4
  slug: learnworlds-webhook
jsonld:
- class_count: 18
  name: Learnworlds Context
  property_count: 41
  slug: learnworlds-context
layout: provider
modified: '2026-10-06'
name: LearnWorlds
nav: Providers
network: true
overview: 'LearnWorlds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Courses API, Enrollments API, Payments API, and 4 more. Tagged areas include Online Courses, LMS, E-Learning, Education, and Course Platform.


  The LearnWorlds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LearnWorlds'' developer surface includes documentation, support, changelog, pricing, authentication, engineering blog, and 31 more developer resources.'
plans:
- name: LearnWorlds Plans Pricing
  plan_count: 7
  slug: learnworlds-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: LearnWorlds Rate Limits
  slug: learnworlds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: LearnWorlds API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: learnworlds-rules
scopes:
- name: LearnWorlds Scopes
  scope_count: 0
  slug: learnworlds-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 18.4
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 30
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 24.9
    discoverability: 67.9
    operational_transparency: 40.5
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/learnworlds/learnworlds-2026-07-25T224802.png
security:
- kind: authentication
  name: LearnWorlds Authentication
  slug: learnworlds-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: LearnWorlds Domain Security
  slug: learnworlds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: enrollment
  slug: learnworlds-enrollment-skill
  url: https://artifacts.apis.io/learnworlds/skills/learnworlds-enrollment-skill.md
slug: learnworlds
tags:
- Online Courses
- LMS
- E-Learning
- Education
- Course Platform
- Creator Economy
website: https://www.learnworlds.com
---
