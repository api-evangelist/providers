---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The CBS Sports Fantasy Platform REST API, version 3.0. Opened to third-party developers in January 2012 so apps could read league, team, player, draft, transaction and scoring data out of CBS Sports f
  name: CBS Sports Fantasy API
  slug: cbs-sports-fantasy-api
- description: CBS News publishes a family of public RSS 2.0 feeds covering top stories and each editorial section (US, world, politics, technology, entertainment, health, moneywatch, science, space and the network'
  name: CBS News RSS Feeds
  slug: cbs-news-rss-feeds
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/cbs/security/cbs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cbs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cbs/well-known/cbs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cbs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cbs/authentication/cbs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cbs-authentication.yml
- group: design
  href: https://artifacts.apis.io/cbs/conformance/cbs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cbs-conformance.yml
- group: design
  href: https://artifacts.apis.io/cbs/conventions/cbs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cbs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cbs/errors/cbs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cbs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cbs/lifecycle/cbs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cbs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cbs/data-model/cbs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cbs-data-model.yml
- group: build
  href: https://artifacts.apis.io/cbs/packages/cbs-packages.yml
  title: ''
  type: Packages
  url: packages/cbs-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cbs/plans/cbs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cbs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cbs/rate-limits/cbs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cbs-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cbs/llms/cbs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cbs-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cbsinteractive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paramount-global
- group: company
  title: ''
  type: Website
  url: https://www.cbs.com
- group: company
  title: ''
  type: CBSNews
  url: https://www.cbsnews.com/
- group: other
  title: ''
  type: CBSSports
  url: https://www.cbssports.com/
- group: other
  title: ''
  type: Streaming
  url: https://www.paramountplus.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.paramount.com/
- group: company
  title: ''
  type: About
  url: https://www.paramount.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.paramount.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.paramount.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.paramount.com/press-releases
- group: operate
  title: ''
  type: Support
  url: https://help.cbs.com/s/
- group: start
  title: ''
  type: SignUp
  url: https://www.cbs.com/account/signup/createaccount/
- group: start
  title: ''
  type: Login
  url: https://www.cbs.com/account/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viacomcbs.legal/us/en/cbsi/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.paramount.com/en/policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://privacy.paramount.com/cookies
- group: other
  title: ''
  type: Accessibility
  url: https://www.cbs.com/closed-captioning/
- group: company
  title: ''
  type: Blog
  url: https://www.cbsnews.com/latest/rss/main
- group: commercial
  href: https://artifacts.apis.io/cbs/terms/cbs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cbs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cbs/privacy/cbs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cbs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cbs/eligibility/cbs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cbs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cbs/ai-preferences/cbs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cbs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cbs/data-license/cbs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cbs-data-license.yml
created: '2026-03-23'
description: 'CBS is the flagship broadcast television network of Paramount (Paramount Skydance Corporation, formerly Paramount Global), covering CBS Entertainment, CBS News, CBS Sports and the CBS owned-and-operated stations, and feeding Paramount+. CBS publishes no developer portal and no OpenAPI, AsyncAPI or GraphQL contract. Two first-party machine-readable surfaces are nonetheless live and anonymously reachable and are catalogued here: the legacy CBS Sports Fantasy REST API at api.cbssports.com/fantasy (v3.0, opened to third-party developers in 2012 and still returning HTTP 200 in September 2026, though its portal at developer.cbssports.com is now NXDOMAIN and its host serves Disallow to every robot), and the CBS News RSS feeds at cbsnews.com/latest/rss. Partner, syndication, advertising (EyeQ / Conduit) and distribution APIs stay private with no public contract.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cbs.png
layout: provider
modified: '2026-09-05'
name: CBS (Paramount Global)
nav: Providers
network: true
overview: 'CBS (Paramount Global) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Broadcasting, CBS News, CBS Sports, Entertainment, and Media.


  CBS (Paramount Global)''s developer surface includes authentication, support, signup flow, engineering blog, and 32 more developer resources.'
plans:
- name: CBS (Paramount Global) Plans Pricing
  plan_count: 0
  slug: cbs-plans-pricing
press:
- date: ''
  title: Veritone Expands CBS News Partnership and Adds ...
  url: https://investors.veritone.com/news-events/press-releases/detail/395/veritone-expands-cbs-news-partnership-and-adds-cbs-media-ventures-iconic-entertainment-programs
- date: ''
  title: CBS 60 minutes ai art segment
  url: https://www.facebook.com/groups/698593531630485/posts/1526442915512205/
- date: ''
  title: “BB AI” IS TAKING OVER THE “BIG BROTHER” HOUSE ...
  url: https://www.paramountpressexpress.com/cbs-entertainment/shows/big-brother/releases/?view=110010-bb-ai-is-taking-over-the-big-brother-house-this-summer
- date: ''
  title: AI in Business Initiative | Columbia Business School
  url: https://business.columbia.edu/ai-in-business
- date: ''
  title: Artificial Intelligence news - Today's latest updates
  url: https://www.cbsnews.com/atlanta/tag/artificial-intelligence/
random_paper: 32
rate_limits:
- limit_count: 0
  name: CBS (Paramount Global) Rate Limits
  slug: cbs-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cbs/cbs-2026-06-20T174059.png
security:
- kind: authentication
  name: CBS (Paramount Global) Authentication
  slug: cbs-authentication
  summary_line: oauth2/openIdConnect/token · 2 schemes
- kind: domain-security
  name: CBS (Paramount Global) Domain Security
  slug: cbs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cbs
tags:
- Broadcasting
- CBS News
- CBS Sports
- Entertainment
- Media
- News
- Paramount
- Streaming
- Television
- Fantasy Sports
- Syndication
- RSS
- Fortune 500
website: https://www.cbs.com
---
