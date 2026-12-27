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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/thunkable/security/thunkable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thunkable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thunkable.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thunkable.com/
- group: company
  title: ''
  type: Blog
  url: https://thunkable.com/blog
- group: operate
  title: ''
  type: Support
  url: https://community.thunkable.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://thunkable.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ai.thunkable.com/signup
- group: start
  title: ''
  type: Login
  url: https://ai.thunkable.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thunkable.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thunkable.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/thunkable/llms/thunkable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thunkable-llms.txt
- group: commercial
  href: https://artifacts.apis.io/thunkable/terms/thunkable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thunkable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thunkable/privacy/thunkable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thunkable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thunkable/eligibility/thunkable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thunkable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thunkable/ai-preferences/thunkable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thunkable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thunkable/data-license/thunkable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thunkable-data-license.yml
created: '2026-07-17'
description: Thunkable is a no-code, AI-powered platform for building native iOS and Android mobile applications through a visual drag-and-drop designer, a block-based logic editor, and conversational AI prompts. Creators assemble screens and app logic without writing code, and connect their apps to external services using the built-in Web API blocks (HTTP GET/POST/PUT/DELETE against any REST endpoint), realtime databases, cloud storage, maps, media, push notifications, and payment providers such as Stripe. More than 5 million users across 185 countries have created over 11 million apps on the platform. Note that Thunkable itself does not publish a first-party developer REST API, OpenAPI specification, or SDK for programmatically managing Thunkable projects; its "API" surface is the in-app Web API component used to consume third-party APIs from within apps built on Thunkable.
image: https://cdn.prod.website-files.com/63b59ece6123439ac23e226f/6893938472a1cf43c78a4f66_open%20graph%20image%20(2).png
layout: provider
modified: '2026-07-21'
name: Thunkable
nav: Providers
network: true
overview: 'Thunkable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, App Builder, Mobile App, and Low-Code.


  Thunkable''s developer surface includes documentation, engineering blog, support, pricing, signup flow, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thunkable/thunkable-2026-09-02T163649.png
security:
- kind: domain-security
  name: Thunkable Domain Security
  slug: thunkable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thunkable
tags:
- Company
- No-Code
- App Builder
- Mobile App
- Low-Code
- iOS
- Android
- Visual Development
- AI App Builder
website: https://thunkable.com
---
