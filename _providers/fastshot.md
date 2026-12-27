---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://fastshot.ai/blog
- group: auth
  href: https://artifacts.apis.io/fastshot/security/fastshot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastshot-domain-security.yml
- group: company
  href: https://fastshot.ai/
  title: ''
  type: Website
  url: https://fastshot.ai/?utm_source=apisio&utm_medium=directory&utm_campaign=listings-2026-10
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fastshot.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fastshot.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fastshot.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/4UHnKKmj9q
- group: start
  title: ''
  type: SignUp
  url: https://fastshot.ai/login
- group: start
  title: ''
  type: Login
  url: https://fastshot.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastshot.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastshot.ai/privacy
- group: agent
  href: https://artifacts.apis.io/fastshot/llms/fastshot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastshot-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fastshot/terms/fastshot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastshot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastshot/privacy/fastshot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastshot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastshot/eligibility/fastshot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastshot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fastshot/ai-preferences/fastshot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fastshot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fastshot/data-license/fastshot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fastshot-data-license.yml
created: '2026-07-17'
description: Fastshot is the AI app builder for native iOS and Android apps. Describe your idea, get a working app in minutes and publish it to the App Store and Google Play. Build APK, AAB and IPA files without a Mac. Earn with subscriptions and AdMob ads.
image: https://fastshot.ai/fastshot/logos/FS-original-circle.svg
layout: provider
modified: '2026-10-06'
name: Fastshot
nav: Providers
network: true
overview: 'Fastshot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Mobile, App Builder, and Artificial Intelligence.


  Fastshot''s developer surface includes engineering blog, documentation, getting-started guide, support, signup flow, and 12 more developer resources.'
plans:
- name: Fastshot Plans Pricing
  plan_count: 2
  slug: fastshot-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fastshot/fastshot-2026-07-25T214248.png
security:
- kind: domain-security
  name: Fastshot Domain Security
  slug: fastshot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fastshot
tags:
- Company
- No-Code
- Mobile
- App Builder
- Artificial Intelligence
- Mobile Development
- App Development
- Y Combinator
website: https://fastshot.ai/
---
