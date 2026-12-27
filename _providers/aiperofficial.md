---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aiperofficial/plans/aiperofficial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiperofficial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aiperofficial/rate-limits/aiperofficial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiperofficial-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://aiper.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://aiper.com/blogs/feed/
- group: build
  href: https://artifacts.apis.io/aiperofficial/packages/aiperofficial-packages.yml
  title: ''
  type: Packages
  url: packages/aiperofficial-packages.yml
- group: agent
  href: https://artifacts.apis.io/aiperofficial/llms/aiperofficial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiperofficial-llms.txt
- group: auth
  href: https://artifacts.apis.io/aiperofficial/security/aiperofficial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiperofficial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiper.com/us/home
- group: operate
  title: ''
  type: Support
  url: https://aiper.com/us/support
- group: company
  title: ''
  type: Blog
  url: https://poolblog.aiper.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiper.com/us/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiper.com/us/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/aiperofficial/terms/aiperofficial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiperofficial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiperofficial/privacy/aiperofficial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiperofficial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiperofficial/eligibility/aiperofficial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiperofficial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiperofficial/ai-preferences/aiperofficial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiperofficial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aiperofficial/data-license/aiperofficial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiperofficial-data-license.yml
coverage:
  checked: '2026-09-14'
  detail: Aiper sells consumer pool-cleaning robots controlled only by its own mobile app - there is no developer portal, API reference, SDK or GitHub organization anywhere, and its real regional app-cloud hosts (apiamerica/apieurope/apiasia.aiper.com) answer EVERY path, /.well-known/* included, with HTTP 200 carrying the JSON body {"code":"401","message":"Your login has expired"}, so there is no anonymous contract surface to read.
  evidence:
  - status: 200
    url: https://apiamerica.aiper.com/openapi.json
  - status: 200
    url: https://apiamerica.aiper.com/.well-known/api-catalog
  - status: 200
    url: https://www.aiper.com/llms.txt
  - status: 404
    url: https://aiper.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/aiper
  reason: no-developer-program
  state: none
created: '2026-09-14'
description: 'Aiper is a consumer robotics company that designs and sells cordless robotic pool cleaners, solar-powered pool skimmers and smart yard-care hardware (the Scuba, Surfer/EcoSurfer, Pilot and IrriSense lines), sold in more than 7,000 stores across 50+ countries with a US base in The Woodlands, Texas. Its devices are paired to the Aiper mobile app, which talks to a regional cloud control plane at apiamerica/apieurope/apiasia.aiper.com plus an AWS IoT MQTT layer. That cloud surface is a private first-party app backend: Aiper publishes no developer portal, no API reference, no SDK and no machine-readable contract, and every anonymous request to those hosts is answered with an authentication error. The only clients that speak it are unofficial, community reverse-engineered Home Assistant and Homebridge integrations.'
image: https://d1274tx8ixnt7d.cloudfront.net/20250611/17496348246021749634730323_lQDPJxtgagiJ-NPNAyDNAyCw5tV7PWNRyTEIKTTbrt39AA_800_800.jpg
layout: provider
modified: '2026-10-06'
name: Aiper
nav: Providers
network: true
overview: 'Aiper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Consumer Electronics, IoT, and Smart Home.


  Aiper''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Aiper Plans Pricing
  plan_count: 0
  slug: aiperofficial-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Aiper Rate Limits
  slug: aiperofficial-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiperofficial/aiperofficial-2026-10-11T093343.png
security:
- kind: domain-security
  name: Aiper Domain Security
  slug: aiperofficial-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiperofficial
tags:
- Company
- Robotics
- Consumer Electronics
- IoT
- Smart Home
- Home & Garden
- Hardware
- Artificial Intelligence
- Pool Care
website: https://aiper.com/us/home
---
