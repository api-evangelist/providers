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
  href: https://artifacts.apis.io/commons/security/commons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commons-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/commons/llms/commons-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commons-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.thecommons.earth/
- group: company
  title: ''
  type: About
  url: https://www.thecommons.earth/about-us
- group: other
  title: ''
  type: HowItWorks
  url: https://www.thecommons.earth/how-it-works
- group: operate
  title: ''
  type: FAQ
  url: https://www.thecommons.earth/faq
- group: operate
  title: ''
  type: Support
  url: mailto:info@thecommons.earth
- group: company
  title: ''
  type: Careers
  url: https://www.thecommons.earth/careers
- group: company
  title: ''
  type: Blog
  url: https://www.thecommons.earth/blog
- group: company
  title: ''
  type: BlogFeeds
  url: https://www.thecommons.earth/blog/rss.xml
- group: other
  title: ''
  type: Podcast
  url: https://www.thecommons.earth/second-nature-podcast
- group: company
  title: ''
  type: Press
  url: https://guiltless-cent-6ba.notion.site/COMMONS-PRESS-KIT-2f7360be3dd74eb9be47643560b945e9
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CommonsTech
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/commons-smart-money-for-good/id1438446236
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=tech.joro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thecommons.earth/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thecommons.earth/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commonsearth/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/commonsearth/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/commonsearth/about/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@commons.earth
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/commons_stock/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://equityzen.com/company/joro/
- group: commercial
  href: https://artifacts.apis.io/commons/terms/commons-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commons-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commons/privacy/commons-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commons-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commons/eligibility/commons-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commons-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/commons/data-license/commons-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commons-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: Commons is a direct-to-consumer mobile app that consumes Plaid rather than exposing anything of its own — thecommons.earth is a Webflow marketing site that returns a real 404 for /openapi.json, /llms.txt and every /.well-known/ path, api./docs./developer.thecommons.earth do not resolve at all, and the only public GitHub organization, CommonsTech, holds one 2023 repository of carbon-offset provider evaluations with no code in it.
  evidence:
  - status: 404
    url: https://www.thecommons.earth/openapi.json
  - status: 404
    url: https://www.thecommons.earth/llms.txt
  - status: 404
    url: https://www.thecommons.earth/.well-known/agent-card.json
  - status: 404
    url: https://brands.thecommons.earth/openapi.json
  - status: 0
    url: https://api.thecommons.earth/
  - status: 404
    url: https://joro.tech/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Commons is an Oakland, California consumer climate-fintech company founded in 2018 by Sanchali Seth Pal and operated under the name Joro until its March 2023 rebrand. Its free iOS and Android app connects a user''s bank accounts and credit cards through Plaid and runs every transaction through a proprietary carbon-estimation engine, the Carbonizer, which translates dollars spent into an estimate of kilograms of CO2e, alongside budgeting, savings goals, expert-reviewed sustainable brand ratings, a rewards program, monthly community challenges and an optional paid offset membership. The company has raised roughly USD 13.9 million across three rounds from investors including Sequoia Capital and Amasia. Commons is a direct-to-consumer mobile product rather than an API vendor: thecommons.earth is a Webflow marketing site with no developer portal, no API reference and no machine-readable contract, its brand directory and member exchange run on Next.js and Softr respectively, and
  its only public GitHub organization, CommonsTech, holds a single 2023 repository publishing carbon-offset provider evaluations rather than code.'
image: https://cdn.prod.website-files.com/638c4a662a2fb8862605c818/657249a045c2ae42715e27e9_icon_1024_circle.png
layout: provider
modified: '2026-08-09'
name: Commons
nav: Providers
network: true
overview: 'Commons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Carbon Footprint, Carbon Offsets, and Personal Finance.


  Commons'' developer surface includes FAQ, support, engineering blog, and 24 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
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
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/commons/commons-2026-09-02T145125.png
security:
- kind: domain-security
  name: Commons Domain Security
  slug: commons-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commons
tags:
- Company
- Climate Tech
- Carbon Footprint
- Carbon Offsets
- Personal Finance
- Consumer Fintech
- Sustainability
- Mobile App
- Consumer Applications
- California
website: https://www.thecommons.earth/
---
