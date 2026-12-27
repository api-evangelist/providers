---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Educative API is a platform that provides developers with access to a wide range of educational materials and resources through an easy-to-use interface. With Educative API, developers can access tuto
  name: Educative API
  slug: educative
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/educative/plans/educative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/educative-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/educative/rate-limits/educative-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/educative-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/educative/finops/educative-finops.yml
  title: ''
  type: FinOps
  url: finops/educative-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.educative.io/
- group: auth
  href: https://artifacts.apis.io/educative/security/educative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/educative-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.educative.io/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/educative-inc
- group: build
  title: ''
  type: Integrations
  url: https://www.educative.io/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.educative.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.educative.io/unlimited
- group: start
  title: ''
  type: SignUp
  url: https://www.educative.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.educative.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.educative.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.educative.io/faq/general-faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Educative-Inc
- group: commercial
  href: https://artifacts.apis.io/educative/terms/educative-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/educative-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/educative/privacy/educative-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/educative-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/educative/eligibility/educative-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/educative-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/educative/ai-preferences/educative-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/educative-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/educative/data-license/educative-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/educative-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: 'Educative ships an end-user learning product only — there is no developer program to profile: api., developers., developer., docs. and help.educative.io do not resolve in DNS, /developers, /docs and /api all 404 on the marketing site, the 318KB llms.txt the company itself publishes names every course and blog section but not one endpoint, and the /integrations page offers only Slack, Google Calendar and Figma "Connect" buttons with no API, webhook, SSO, SCIM or LTI surface behind them.'
  evidence:
  - status: 404
    url: https://www.educative.io/developers
  - status: 404
    url: https://www.educative.io/openapi.json
  - status: 404
    url: https://www.educative.io/.well-known/api-catalog
  - status: 200
    url: https://www.educative.io/llms.txt
  - status: 200
    url: https://www.educative.io/integrations
  reason: no-developer-program
  state: none
created: '2025-03-01'
description: Educative is an online learning platform that provides high-quality, interactive courses for developers of all skill levels. With a focus on practical, hands-on learning, Educative offers courses on a wide range of topics, from programming languages like Python and JavaScript to data structures and algorithms. Each course is created by expert instructors and includes quizzes, coding challenges, and real-world projects to help learners apply their knowledge.
finops:
- has_sources: false
  method: generated
  name: Educative Finops
  primary_unit: request
  service_category: API
  slug: educative-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/educative.png
layout: provider
modified: '2026-09-06'
name: Educative
nav: Providers
network: true
overview: 'Educative is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Courses, Education, Learning, E-Learning, and Developer Training.


  Educative''s developer surface includes engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: Educative Plans Pricing
  plan_count: 0
  slug: educative-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Educative Rate Limits
  slug: educative-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/educative/educative-2026-06-20T180500.png
security:
- kind: domain-security
  name: Educative Domain Security
  slug: educative-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: educative
tags:
- Courses
- Education
- Learning
- E-Learning
- Developer Training
- Interview Preparation
- EdTech
website: https://www.educative.io/
---
