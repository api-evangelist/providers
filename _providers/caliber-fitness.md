---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/caliber-fitness/security/caliber-fitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caliber-fitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caliberstrong.com
- group: company
  title: ''
  type: Blog
  url: https://caliberstrong.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://caliberstrong.com/faqs/
- group: commercial
  title: ''
  type: Pricing
  url: https://caliberstrong.com/membership/
- group: start
  title: ''
  type: SignUp
  url: https://caliberstrong.com/signup/
- group: start
  title: ''
  type: Login
  url: https://caliberstrong.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caliberstrong.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caliberstrong.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/caliber-fitness/terms/caliber-fitness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caliber-fitness-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caliber-fitness/privacy/caliber-fitness-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caliber-fitness-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caliber-fitness/eligibility/caliber-fitness-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caliber-fitness-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caliber-fitness/ai-preferences/caliber-fitness-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caliber-fitness-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caliber-fitness/data-license/caliber-fitness-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caliber-fitness-data-license.yml
created: '2026-07-17'
description: 'Caliber Fitness, Inc. is a consumer strength-training and fitness-coaching company behind the Caliber: Strength Training app (iOS and Android). Caliber combines data-driven resistance-training and nutrition programming, a library of 600+ exercises, workout tracking, and one-on-one video coaching from certified personal trainers across free, Caliber Plus, and Premium Coaching tiers. Founded by Justin Fauci and Chris Muir, the company is backed by Trinity Ventures. Caliber operates as a consumer mobile app and coaching service; it does not publish a public developer API, developer portal, or OpenAPI at this time. This profile tracks its public web, legal, and membership surface within the API Evangelist network.'
image: https://caliberstrong.com/wp-content/uploads/2022/02/caliber_open_graph.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.caliberstrong.com over HTTP.
  name: Caliber Fitness MCP Server
  slug: caliber-fitness
modified: '2026-07-18'
name: Caliber Fitness
nav: Providers
network: true
overview: 'Caliber Fitness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health, and Strength Training.


  Caliber Fitness'' developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caliber-fitness/caliber-fitness-2026-07-25T204227.png
security:
- kind: domain-security
  name: Caliber Fitness Domain Security
  slug: caliber-fitness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caliber-fitness
tags:
- Company
- Consumer
- Fitness
- Health
- Strength Training
- Coaching
- Nutrition
- Mobile App
website: https://caliberstrong.com
---
