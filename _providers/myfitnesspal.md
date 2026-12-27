---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.myfitnesspal.com/v2
  baseurl_source: declared
  description: Partner REST API for reading and writing a consenting user's food and exercise diary, body measurements, and profile, plus webhook subscriptions for data-change notifications. OAuth 2.0 authorization-
  name: MyFitnessPal API v2
  slug: myfitnesspal-api-v2
artifact_total: 8
asyncapis:
- description: Webhook notifications delivered by MyFitnessPal to partner applications when a subscribed user's data changes. A single POST may batch notifications about multiple items belonging to multiple users (u
  name: MyFitnessPal Subscription Notifications
  slug: myfitnesspal-notifications-asyncapi
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.myfitnesspal.com/feed/
- group: company
  title: ''
  type: Website
  url: http://www.myfitnesspal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://myfitnesspalapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://myfitnesspalapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://myfitnesspalapi.com/docs
- group: company
  title: ''
  type: Blog
  url: https://blog.myfitnesspal.com
- group: operate
  title: ''
  type: Support
  url: https://support.myfitnesspal.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myfitnesspal.com/premium
- group: start
  title: ''
  type: SignUp
  url: https://www.myfitnesspal.com/account/create
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myfitnesspal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myfitnesspal.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/myfitnesspal/well-known/myfitnesspal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myfitnesspal-security.txt
- group: agent
  href: https://artifacts.apis.io/myfitnesspal/well-known/myfitnesspal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myfitnesspal-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/myfitnesspal-mbb
- group: auth
  href: https://artifacts.apis.io/myfitnesspal/security/myfitnesspal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myfitnesspal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myfitnesspal/security/myfitnesspal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfitnesspal-domain-security.yml
- group: build
  href: https://artifacts.apis.io/myfitnesspal/packages/myfitnesspal-packages.yml
  title: ''
  type: Packages
  url: packages/myfitnesspal-packages.yml
- group: agent
  href: https://artifacts.apis.io/myfitnesspal/llms/myfitnesspal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myfitnesspal-llms.txt
- group: other
  href: https://artifacts.apis.io/myfitnesspal/privacy/myfitnesspal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myfitnesspal-privacy-policy.yml
created: '2026-07-17'
description: MyFitnessPal is a nutrition and fitness tracking platform built around a food diary, calorie counting, a large branded-food and barcode database, exercise logging, weight and body measurements, and goal setting. Its partner-facing REST API (v2, hosted at api.myfitnesspal.com) lets approved applications read and write a consenting user's diary (food and exercise), body measurements, and profile, and subscribe to webhook notifications when that data changes. Access uses OAuth 2.0 authorization-code grants with the diary, measurements, private-exercises, and subscriptions scopes. The developer program is currently closed to new applicants. This profile was surfaced as a portfolio lead and enriched by the API Evangelist pipeline.
image: https://www.myfitnesspal.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: MyFitnessPal
nav: Providers
network: true
overview: 'MyFitnessPal is listed with 1 API on the [APIs.io](https://apis.io/) network: API v2. Tagged areas include Company, Consumer, Health and Fitness, Nutrition, and Fitness Tracking.


  The MyFitnessPal catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MyFitnessPal''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, and 13 more developer resources.'
random_paper: 31
scopes:
- name: MyFitnessPal Scopes
  scope_count: 4
  slug: myfitnesspal-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 12.1
      score: 34.2
      weight: 0.15
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.81
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 44.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 41.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myfitnesspal/myfitnesspal-2026-08-07T184519.png
security:
- kind: authentication
  name: MyFitnessPal Authentication
  slug: myfitnesspal-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: MyFitnessPal Domain Security
  slug: myfitnesspal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MyFitnessPal Vulnerability Disclosure
  slug: myfitnesspal-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 2
skills:
- name: Log a food or exercise entry to a user's diary
  slug: myfitnesspal-log-diary-entry
  url: https://artifacts.apis.io/myfitnesspal/skills/myfitnesspal-log-diary-entry.md
- name: Subscribe to a user's data-change webhooks and process notifications
  slug: myfitnesspal-subscribe-to-user-updates
  url: https://artifacts.apis.io/myfitnesspal/skills/myfitnesspal-subscribe-to-user-updates.md
slug: myfitnesspal
tags:
- Company
- Consumer
- Health and Fitness
- Nutrition
- Fitness Tracking
- Food Diary
- Wellness
- Webhook
- OAuth
- Authentication
website: http://www.myfitnesspal.com
---
