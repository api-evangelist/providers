---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    markdown_negotiation: na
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/varsity-tutors/security/varsity-tutors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varsity-tutors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.varsitytutors.com/
- group: company
  title: ''
  type: Blog
  url: https://www.varsitytutors.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.varsitytutors.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.varsitytutors.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.varsitytutors.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/varsitytutors
- group: agent
  href: https://artifacts.apis.io/varsity-tutors/llms/varsity-tutors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varsity-tutors-llms.txt
- group: design
  href: https://artifacts.apis.io/varsity-tutors/conformance/varsity-tutors-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varsity-tutors-conformance.yml
- group: design
  href: https://artifacts.apis.io/varsity-tutors/lifecycle/varsity-tutors-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/varsity-tutors-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/varsity-tutors/plans/varsity-tutors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varsity-tutors-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/varsity-tutors/rate-limits/varsity-tutors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/varsity-tutors-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/varsity-tutors/terms/varsity-tutors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/varsity-tutors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/varsity-tutors/privacy/varsity-tutors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/varsity-tutors-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/varsity-tutors/ai-preferences/varsity-tutors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/varsity-tutors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/varsity-tutors/data-license/varsity-tutors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/varsity-tutors-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Varsity Tutors runs a real first-party API gateway at api.varsitytutors.com (its responses carry `server: vt-apigw`), but its robots.txt reads `Allow: /vtwa/v1/link_blocks_directory/lookup` then `Disallow: /` — the gateway exists only to serve the company''s own web and mobile clients, and the company publishes no developer portal, API reference, SDK or machine-readable contract on any of its four first-party hosts; its sole documented third-party integration is a Clever app-gallery listing in which Varsity Tutors CONSUMES Clever''s Instant Login and Secure Sync rostering APIs rather than exposing one of its own.'
  evidence:
  - status: 200
    url: https://api.varsitytutors.com/robots.txt
  - status: 404
    url: https://api.varsitytutors.com/openapi.json
  - status: 403
    url: https://api.varsitytutors.com/graphql
  - status: 404
    url: https://www.varsitytutors.com/.well-known/agent-card.json
  - status: 404
    url: https://developer.varsitytutors.com/
  - status: 404
    url: https://docs.varsitytutors.com/
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: 'Varsity Tutors, a Nerdy company (NYSE: NRDY), is a St. Louis based live online learning platform that connects K-12, college, graduate and professional learners with expert instructors for private one-on-one tutoring, small-group and large-format live classes, test preparation, practice tests and diagnostics across more than 3,000 subjects. Alongside its direct-to-consumer memberships it sells Varsity Tutors for Schools to school districts, and it ships an AI-enhanced learning surface at ai.varsitytutors.com. The company operates a production API gateway at api.varsitytutors.com that serves its own web and mobile clients, but it publishes no public developer portal, API reference or machine-readable contract; its only documented third-party integration surface is its Clever app-gallery listing, which provides Clever Instant Login SSO and Clever Secure Sync rostering to districts.'
image: https://www.varsitytutors.com/favicon.ico
layout: provider
modified: '2026-09-02'
name: Varsity Tutors
nav: Providers
network: true
overview: 'Varsity Tutors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Tutoring.


  Varsity Tutors'' developer surface includes engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: Varsity Tutors Plans Pricing
  plan_count: 0
  slug: varsity-tutors-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Varsity Tutors Rate Limits
  slug: varsity-tutors-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 16.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/varsity-tutors/varsity-tutors-2026-10-11T131628.png
security:
- kind: domain-security
  name: Varsity Tutors Domain Security
  slug: varsity-tutors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: varsity-tutors
tags:
- Company
- Education
- EdTech
- E-Learning
- Tutoring
- Test Preparation
- K-12
- Live Classes
- Rostering
- SSO
- Artificial Intelligence
website: https://www.varsitytutors.com/
---
