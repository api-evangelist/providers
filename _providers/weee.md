---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.sayweee.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.weee.com/en — a different registrable domain (sayweee.com -> weee.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/weee/security/weee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sayweee.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.sayweee.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sayweee.com/en/help
- group: start
  title: ''
  type: Login
  url: https://www.sayweee.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sayweee.com/en/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sayweee.com/en/about/privacy-policy
- group: agent
  href: https://artifacts.apis.io/weee/llms/weee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weee-llms.txt
- group: agent
  href: https://artifacts.apis.io/weee/well-known/weee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weee-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/weee/terms/weee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weee/privacy/weee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weee/eligibility/weee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/weee/ai-preferences/weee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/weee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/weee/data-license/weee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weee-data-license.yml
created: '2026-07-17'
description: Weee! is America's largest online Asian grocery store and delivery platform, operating as a direct-to-consumer online supermarket serving major metropolitan areas across the United States. It curates and fulfills inventory through regional distribution centers and cold-chain logistics, bringing together products and ingredients commonly found in Chinese, Japanese, Korean, Vietnamese, Thai, Filipino, and Indian supermarkets. The storefront spans fresh produce, frozen meats, seafood, pantry staples, snacks, sauces, hot pot ingredients, beverages, and household essentials, accepts EBT/SNAP in eligible cities, and runs a multilingual experience (English, Chinese, Korean, Japanese, Vietnamese, Thai). Weee is backed by Lightspeed Venture Partners and the SoftBank Vision Fund. As of this profile Weee publishes no public developer API; this record captures its public web identity and AI-indexing (llms.txt) surface.
image: https://www.sayweee.com/favicons/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Weee
nav: Providers
network: true
overview: 'Weee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, E-Commerce, Food and Beverage, and Delivery.


  Weee''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weee/weee-2026-09-02T170553.png
security:
- kind: domain-security
  name: Weee Domain Security
  slug: weee-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weee
tags:
- Company
- Grocery
- E-Commerce
- Food and Beverage
- Delivery
- Retail
- Marketplace
- Asian Groceries
website: https://www.sayweee.com/
---
