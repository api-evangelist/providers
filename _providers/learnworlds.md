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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-11-28'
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
artifact_total: 23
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
  title: ''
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
- group: auth
  href: https://artifacts.apis.io/learnworlds/scopes/learnworlds-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/learnworlds-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/learnworlds
- group: company
  title: ''
  type: Website
  url: https://www.learnworlds.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.learnworlds.dev/docs/api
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
created: '2026-07-05'
description: LearnWorlds is an online course and learning management (LMS) platform that lets creators, trainers, and businesses build, sell, and run branded online schools. Its REST API (v2) is served per-school from https://{school}.learnworlds.com/admin/api/v2 and exposes school entities - users, courses, enrollments, subscriptions, payments, course progress, tags, bundles, and certificates - plus webhooks for real-time events. Requests are authenticated with OAuth2 client credentials (a bearer access token) together with an Lw-Client header identifying the client application. API and webhook access is a plan-gated feature available on the Learning Center and High Volume & Corporate plans.
finops:
- has_sources: true
  method: generated
  name: LearnWorlds Finops
  primary_unit: ''
  service_category: Education and Learning Management
  slug: learnworlds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/learnworlds.png
layout: provider
modified: '2026-10-06'
name: LearnWorlds
nav: Providers
network: true
overview: 'LearnWorlds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Courses API, Enrollments API, Payments API, and 4 more. Tagged areas include Online Courses, LMS, E-Learning, Education, and Course Platform.


  The LearnWorlds catalog on APIs.io includes 1 Spectral governance ruleset.


  LearnWorlds'' developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: LearnWorlds Plans Pricing
  plan_count: 7
  slug: learnworlds-plans-pricing
random_paper: 1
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
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 18.4
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 14.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
