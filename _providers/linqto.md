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
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the Linqto website at www.linqto.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Linqto Website (WordPress REST)
  slug: linqto-com-website-wordpress-rest
- description: Linqto publishes an RSS 2.0 feed of its blog and market-insights posts at https://www.linqto.com/feed/ (also available at /blog/feed/), covering private-market commentary, company profiles, and corpor
  name: Linqto Blog RSS Feed
  slug: rss-feed
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/linqto/security/linqto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linqto-domain-security.yml
- group: build
  href: https://artifacts.apis.io/linqto/packages/linqto-packages.yml
  title: ''
  type: Packages
  url: packages/linqto-packages.yml
- group: agent
  href: https://artifacts.apis.io/linqto/llms/linqto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linqto-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.linqto.com/
- group: company
  title: ''
  type: Blog
  url: https://www.linqto.com/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://www.linqto.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://app.linqto.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.linqto.com/faq/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.linqto.com/how-it-works/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Linqto-Team
- group: start
  title: ''
  type: SignUp
  url: https://app.linqto.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.linqto.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linqto.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linqto.com/privacy/
- group: company
  title: ''
  type: Press
  url: https://www.linqto.com/press/
- group: company
  title: ''
  type: About
  url: https://www.linqto.com/about/
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.linqto.investor.id
- group: commercial
  href: https://artifacts.apis.io/linqto/terms/linqto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linqto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linqto/privacy/linqto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linqto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linqto/eligibility/linqto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linqto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linqto/ai-preferences/linqto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linqto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linqto/data-license/linqto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linqto-data-license.yml
created: '2026-08-01'
description: Linqto is a San Jose, California private-markets investment platform that gives individual accredited investors access to equity in mid-to-late-stage private technology companies before an IPO or acquisition. Rather than operating as a marketplace intermediary, Linqto buys shares itself and delivers them to investors as units in a series-LLC private fund ("Liquidshares") that holds the underlying company's stock, with a stated single purchase-premium fee and no carry, profit, legal, or administrative fees. Investing runs through a web and mobile application at app.linqto.com covering accreditation and KYC/identity verification, a cash account funded by bank transfer or wire, order placement, and portfolio and document management. The company filed for Chapter 11 protection in the U.S. Bankruptcy Court for the Southern District of Texas in 2025 and has paused transactions while continuing operations. Linqto publishes no public developer API, SDK, OpenAPI, or developer portal;
  the only public machine-readable surfaces are the WordPress REST API and RSS feed behind its marketing site, and the investor application is served by a private, session-authenticated backend at api.app.linqto.com. This profile captures company identity, the discovered public surfaces, and the domain-security posture for the API Evangelist network.
image: https://www.linqto.com/wp-content/uploads/2025/06/linqto_featureimage.jpg
layout: provider
modified: '2026-08-01'
name: Linqto
nav: Providers
network: true
overview: 'Linqto is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Markets, Pre-IPO, Secondary Market, and Investing.


  Linqto''s developer surface includes engineering blog, support, FAQ, getting-started guide, signup flow, and 17 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/linqto/linqto-2026-08-07T171717.png
security:
- kind: domain-security
  name: Linqto Domain Security
  slug: linqto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linqto
tags:
- Company
- Private Markets
- Pre-IPO
- Secondary Market
- Investing
- Fintech
- Equity
- Accredited Investors
- Venture Capital
website: https://www.linqto.com/
---
