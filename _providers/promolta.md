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
- group: company
  title: ''
  type: Website
  url: https://promolta.com
- group: company
  title: ''
  type: Blog
  url: https://blog.promolta.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.promolta.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.promolta.com/user/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promolta.com/user/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promolta.com/user/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.promolta.com/login
- group: start
  title: ''
  type: Login
  url: https://www.promolta.com/advertiser/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/promolta
- group: auth
  href: https://artifacts.apis.io/promolta/security/promolta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promolta-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/promolta/llms/promolta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promolta-llms.txt
- group: commercial
  href: https://artifacts.apis.io/promolta/terms/promolta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/promolta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/promolta/privacy/promolta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/promolta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/promolta/eligibility/promolta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/promolta-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/promolta/data-license/promolta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/promolta-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Promolta ships an end-user self-service video-ad product only — every unknown path on www.promolta.com (/api, /graphql, /openapi.json, /docs, /developers, /.well-known/*) answers HTTP 200 with a ZERO-BYTE body from a catch-all, api./developer./docs.promolta.com do not resolve in DNS, the "Promolta Inc" GitHub org has zero public repositories, and npm, PyPI and RubyGems return no first-party packages.
  evidence:
  - status: 200
    url: https://www.promolta.com/openapi.json
  - status: 200
    url: https://www.promolta.com/graphql
  - status: 200
    url: https://www.promolta.com/.well-known/agent-card.json
  - status: 0
    url: https://api.promolta.com/
  - status: 200
    url: https://api.github.com/orgs/promolta
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Promolta is a self-service video advertising platform that promotes YouTube and other videos across a network of blogs, websites, mobile apps, and social networks to grow views, subscribers, and engagement. Advertisers fund campaigns and target audiences, while publishers in the Promolta network earn by distributing sponsored video content. Promolta is a portfolio company of 500 Global. Campaigns start at a $10 minimum budget, go live within 24 hours, and can be optimized for views, YouTube likes, YouTube subscribers, or mobile app installs, with targeting by age, gender, location, and keyword. As of the 2026-08-12 enrichment pass the company publishes no public developer API, SDK, OpenAPI/GraphQL contract, developer portal, or webhook surface — this profile captures its public web, legal, blog, and domain-security footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/promolta.png
layout: provider
modified: '2026-08-12'
name: Promolta
nav: Providers
network: true
overview: 'Promolta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, YouTube, Advertising, and Marketing.


  Promolta''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promolta/promolta-2026-09-02T152142.png
security:
- kind: domain-security
  name: Promolta Domain Security
  slug: promolta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: promolta
tags:
- Company
- Video
- YouTube
- Advertising
- Marketing
- Video Promotion
- Social Media
- Creators
website: https://promolta.com
---
