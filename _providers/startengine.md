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
  href: https://artifacts.apis.io/startengine/security/startengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startengine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.startengine.com/
- group: company
  title: ''
  type: About
  url: https://www.startengine.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.startengine.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.startengine.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.startengine.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://user.startengine.com/signup
- group: start
  title: ''
  type: Login
  url: https://user.startengine.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.startengine.com/secure
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.startengine.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.startengine.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StartEngine
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/startengine_stock/
- group: build
  href: https://artifacts.apis.io/startengine/packages/startengine-packages.yml
  title: ''
  type: Packages
  url: packages/startengine-packages.yml
- group: agent
  href: https://artifacts.apis.io/startengine/llms/startengine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startengine-llms.txt
- group: commercial
  href: https://artifacts.apis.io/startengine/terms/startengine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/startengine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/startengine/privacy/startengine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/startengine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/startengine/eligibility/startengine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/startengine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/startengine/data-license/startengine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/startengine-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: StartEngine ships an investor app and the StartEngine Secure cap-table product to end users only; api.startengine.com, developer.startengine.com and docs.startengine.com all return NXDOMAIN, and www.startengine.com/robots.txt disallows /api for every crawler because the only /api path is the site's own internal backend.
  evidence:
  - status: 200
    url: https://www.startengine.com/robots.txt
  - status: 404
    url: https://www.startengine.com/api/openapi.json
  - status: 404
    url: https://www.startengine.com/api-docs
  - status: 500
    url: https://status.startengine.com/
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: StartEngine is a Los Angeles based online private-market investment platform that lets everyday investors buy equity in startups and pre-IPO companies, and lets founders raise capital under Regulation Crowdfunding, Regulation A+ and Regulation D. The company operates StartEngine Capital, its FINRA-registered funding portal; StartEngine Private, a fund vehicle for later-stage pre-IPO companies; a secondary marketplace for trading eligible private shares; and StartEngine Secure, an SEC-registered transfer agent and cap-table management service sold to issuers on a published monthly plan. StartEngine publishes no public developer API, SDK, webhook catalog or developer portal - its public engineering output is an internal design-system npm scope, agent examples, and Ethereum security-token standards work (the ERC-1450 reference implementation).
image: https://d17th0s7i8wl11.cloudfront.net/SE_Thumbnail_5d5cb9e21b.png
layout: provider
modified: '2026-08-05'
name: StartEngine
nav: Providers
network: true
overview: 'StartEngine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Crowdfunding, Private Markets, and Capital Markets.


  StartEngine''s developer surface includes engineering blog, support, signup flow, pricing, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/startengine/startengine-2026-09-02T160811.png
security:
- kind: domain-security
  name: StartEngine Domain Security
  slug: startengine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: startengine
tags:
- Company
- Investing
- Crowdfunding
- Private Markets
- Capital Markets
- Financial Services
- Transfer Agent
- Securities
website: https://www.startengine.com/
---
