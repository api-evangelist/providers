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
  href: https://artifacts.apis.io/tradeblock/security/tradeblock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeblock-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tradeblock/llms/tradeblock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeblock-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.tradeblock.us/
- group: start
  title: ''
  type: SignUp
  url: https://app.tradeblock.us/register
- group: operate
  title: ''
  type: Support
  url: https://tradeblock.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://tradeblock.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradeblock.zendesk.com/hc/en-us/articles/14865208526871-Terms-of-Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeblock.zendesk.com/hc/en-us/articles/14865368240919-Privacy-Policy
- group: company
  title: ''
  type: Blog
  url: https://marketing.tradeblock.us/
- group: other
  title: ''
  type: X
  url: https://x.com/tradeblock_us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradeblock-us
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/tradeblock-sneaker-trading/id1544090672
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.astrolab4native
- group: commercial
  href: https://artifacts.apis.io/tradeblock/terms/tradeblock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradeblock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradeblock/privacy/tradeblock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradeblock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradeblock/eligibility/tradeblock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradeblock-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tradeblock/data-license/tradeblock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradeblock-data-license.yml
created: '2026-07-17'
description: Tradeblock (operated by Astrolab, Inc. d/b/a Tradeblock, founded 2019) is a mobile-first, peer-to-peer sneaker trading marketplace that lets collectors use their sneakers as currency. Members build a Closet and Wishlist, browse a feed of public and private trade offers, and swap sneakers with other collectors, balancing uneven trades with cash. Every trade routes through Tradeblock's authentication centers, where shoes are verified for authenticity before shipping to each party. The service also surfaces supply-and-demand signals for individual sneaker models. Tradeblock is a consumer app (iOS, Android, and web) backed by Andreessen Horowitz (a16z), Trinity Ventures, and DCVC; it does not publish a public developer API, SDKs, or a developer portal at this time.
image: https://www.tradeblock.us/favicon.ico
layout: provider
modified: '2026-07-21'
name: Tradeblock
nav: Providers
network: true
overview: 'Tradeblock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sneakers, Marketplace, Trading, and Consumer.


  Tradeblock''s developer surface includes signup flow, support, engineering blog, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradeblock/tradeblock-2026-09-02T164045.png
security:
- kind: domain-security
  name: Tradeblock Domain Security
  slug: tradeblock-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tradeblock
tags:
- Company
- Sneakers
- Marketplace
- Trading
- Consumer
- E-Commerce
- Mobile App
- Authentication
- Resale
website: https://www.tradeblock.us/
---
