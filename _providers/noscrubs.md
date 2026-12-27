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
  href: https://artifacts.apis.io/noscrubs/security/noscrubs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noscrubs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noscrubs.com/
- group: agent
  href: https://artifacts.apis.io/noscrubs/llms/noscrubs-llms.txt
  title: NoScrubs llms.txt
  type: LLMsTxt
  url: llms/noscrubs-llms.txt
- group: start
  title: How It Works
  type: GettingStarted
  url: https://noscrubs.com/how-it-works
- group: commercial
  title: Pricing
  type: Pricing
  url: https://noscrubs.com/pricing
- group: company
  title: NoScrubs Blog
  type: Blog
  url: https://noscrubs.com/blog
- group: company
  title: NoScrubs Blog RSS
  type: BlogRSS
  url: https://noscrubs.com/blog/rss.xml
- group: operate
  title: Support
  type: Support
  url: https://noscrubs.com/support
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://noscrubs.com/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://noscrubs.com/privacy
- group: commercial
  href: https://artifacts.apis.io/noscrubs/terms/noscrubs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noscrubs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noscrubs/privacy/noscrubs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noscrubs-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/noscrubs/ai-preferences/noscrubs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noscrubs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noscrubs/data-license/noscrubs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noscrubs-data-license.yml
created: '2026-07-17'
description: NoScrubs (NoScrubs, Inc., dba NoScrubs Laundry Delivery) is an on-demand wash-and-fold laundry pickup and delivery service operating across US metros including the Bay Area, Los Angeles, Dallas-Fort Worth, Miami, Phoenix, Austin, and Houston. Customers schedule a pickup through the NoScrubs mobile app or website; trained laundry professionals ("Scrubbers") collect laundry from the doorstep within a two-hour window, professionally wash, dry, and fold it using hypoallergenic unscented detergents, and return it the same day in as little as four hours. NoScrubs also offers monthly subscription plans, gift cards, and a wash-and-fold service for businesses. It is a consumer service company with no public developer API; the site publishes an llms.txt for AI agents.
image: https://noscrubs.com/noscrubs-logo.png
layout: provider
modified: '2026-07-20'
name: NoScrubs
nav: Providers
network: true
overview: 'NoScrubs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Laundry, Delivery, and On-Demand.


  NoScrubs'' developer surface includes getting-started guide, pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/noscrubs/noscrubs-2026-08-07T185536.png
security:
- kind: domain-security
  name: NoScrubs Domain Security
  slug: noscrubs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noscrubs
tags:
- Company
- Consumer
- Laundry
- Delivery
- On-Demand
- Logistics
- Local Services
- Subscription
website: https://noscrubs.com/
---
