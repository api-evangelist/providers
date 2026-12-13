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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Teachable Agentic Access
  operation_count: 28
  slug: teachable-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 2
apis:
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Course management endpoints
  name: Teachable Courses API
  slug: teachable-courses-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Enrollment management endpoints
  name: Teachable Enrollments API
  slug: teachable-enrollments-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Lecture management endpoints
  name: Teachable Lectures API
  slug: teachable-lectures-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Quiz and quiz response endpoints
  name: Teachable Quizzes API
  slug: teachable-quizzes-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Transaction and sales endpoints
  name: Teachable Transactions API
  slug: teachable-transactions-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: User management endpoints
  name: Teachable Users API
  slug: teachable-users-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Video access endpoints for current user
  name: Teachable Videos API
  slug: teachable-videos-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Webhook configuration and event endpoints
  name: Teachable Webhooks API
  slug: teachable-webhooks-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Endpoints for the authenticated current user
  name: Teachable Current User API
  slug: teachable-current-user-api
- baseURL: https://developers.teachable.com/v1
  baseurl_source: declared
  description: Pricing plan endpoints
  name: Teachable Pricing Plans API
  slug: teachable-pricing-plans-api
artifact_total: 42
collections:
- collection_type: open
  name: Teachable Admin Courses API
  slug: open-teachable-courses-api
- collection_type: open
  name: Teachable Admin Courses CurrentUser API
  slug: open-teachable-currentuser-api
- collection_type: open
  name: Teachable Admin Courses Enrollments API
  slug: open-teachable-enrollments-api
- collection_type: open
  name: Teachable Admin Courses Lectures API
  slug: open-teachable-lectures-api
- collection_type: open
  name: Teachable Admin Courses PricingPlans API
  slug: open-teachable-pricingplans-api
- collection_type: open
  name: Teachable Admin Courses Quizzes API
  slug: open-teachable-quizzes-api
- collection_type: open
  name: Teachable Admin Courses Transactions API
  slug: open-teachable-transactions-api
- collection_type: open
  name: Teachable Admin Courses Users API
  slug: open-teachable-users-api
- collection_type: open
  name: Teachable Admin Courses Videos API
  slug: open-teachable-videos-api
- collection_type: open
  name: Teachable Admin Courses Webhooks API
  slug: open-teachable-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/teachable/capabilities/teachable-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/teachable-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teachable/agentic-access/teachable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teachable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teachable/security/teachable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teachable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teachable/security/teachable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teachable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teachable/security/teachable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teachable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teachable/authentication/teachable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teachable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/teachable/scopes/teachable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/teachable-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://teachable.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teachable.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usefedora
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teachable
- group: other
  title: ''
  type: X
  url: https://x.com/teachable
- group: company
  title: ''
  type: Blog
  url: https://www.teachable.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.teachable.com
- group: commercial
  title: ''
  type: Pricing
  url: https://teachable.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.teachablestatus.com
- group: operate
  title: ''
  type: Support
  url: https://support.teachable.com
- group: commercial
  href: https://artifacts.apis.io/teachable/plans/teachable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teachable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teachable/rate-limits/teachable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teachable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teachable/finops/teachable-finops.yml
  title: ''
  type: FinOps
  url: finops/teachable-finops.yml
- group: other
  href: https://artifacts.apis.io/teachable/compliance/teachable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/teachable-compliance.yml
created: '2026-06-12'
description: 'Teachable is an online course and coaching platform that empowers creators to build and sell educational content without technical expertise. The Teachable REST API provides programmatic access to school management capabilities including course management, user enrollment, quiz responses, and sales transaction data. The API supports two authentication patterns: a server-side Admin API using API keys and an OAuth API for third-party application integrations. API access is available on Growth and Advanced plans, with webhook support for event-driven workflows covering enrollment, lecture completion, sales, and user lifecycle events.'
examples:
- key_count: 4
  name: Teachable Create User Request
  slug: teachable-create-user-request
- key_count: 2
  name: Teachable Enroll User Request
  slug: teachable-enroll-user-request
- key_count: 1
  name: Teachable Get Course Response
  slug: teachable-get-course-response
- key_count: 2
  name: Teachable List Courses Response
  slug: teachable-list-courses-response
- key_count: 2
  name: Teachable List Transactions Response
  slug: teachable-list-transactions-response
finops:
- has_sources: true
  method: derived
  name: Teachable Finops
  primary_unit: transaction
  service_category: ''
  slug: teachable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teachable.png
json_schemas:
- name: TeachableCourse
  property_count: 8
  slug: teachable-course
- name: TeachableEnrollment
  property_count: 5
  slug: teachable-enrollment
- name: TeachableTransaction
  property_count: 21
  slug: teachable-transaction
- name: TeachableUser
  property_count: 8
  slug: teachable-user
- name: TeachableWebhook
  property_count: 5
  slug: teachable-webhook
jsonld:
- class_count: 98
  name: Teachable Context
  property_count: 17
  slug: teachable-context
layout: provider
modified: '2026-06-12'
name: Teachable
nav: Providers
network: true
overview: 'Teachable publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Courses API, Enrollments API, Lectures API, and 7 more. Tagged areas include Online Courses, E-Learning, Education, Course Management, and Enrollment.


  The Teachable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teachable''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, support, and 15 more developer resources.'
plans:
- name: Teachable Plans Pricing
  plan_count: 13
  slug: teachable-plans-pricing
- name: Teachable Price Estimates
  plan_count: 0
  slug: teachable-price-estimates
random_paper: 25
rate_limits:
- limit_count: 1
  name: Teachable Rate Limits
  slug: teachable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Teachable — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: teachable-jsonschema-spectral-rules
scopes:
- name: Teachable Scopes
  scope_count: 4
  slug: teachable-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 18.4
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.3
    catalog_earned_first_party: 12.0
    catalog_gap: 46.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 63.5
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teachable/teachable-2026-06-20T194953.png
security:
- kind: authentication
  name: Teachable Authentication
  slug: teachable-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Teachable Domain Security
  slug: teachable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Teachable Vulnerability Disclosure
  slug: teachable-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Teachable Trust Center
  slug: teachable-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: teachable
tags:
- Online Courses
- E-Learning
- Education
- Course Management
- Enrollment
- Coaching
- Membership
- Transaction
- Creator Economy
website: https://teachable.com
---
