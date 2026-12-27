---
access_model:
  confidence: high
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.influenxio.com/en-US/plans
  - https://www.influenxio.com/sign-up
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.influenxio.com/en-US
- group: commercial
  title: ''
  type: Pricing
  url: https://www.influenxio.com/en-US/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influenxio.com/en-US/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influenxio.com/en-US/privacy
- group: operate
  title: ''
  type: Support
  url: https://m.me/influenxio
- group: company
  title: ''
  type: Blog
  url: https://blog.influenxio.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.influenxio.com/feed/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.influenxio.com/en-US/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.influenxio.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.influenxio.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Influenxio
- group: auth
  href: https://artifacts.apis.io/influenxio/security/influenxio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influenxio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/influenxio/plans/influenxio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/influenxio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/influenxio/rate-limits/influenxio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/influenxio-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/influenxio/llms/influenxio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influenxio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/influenxio/terms/influenxio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/influenxio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/influenxio/eligibility/influenxio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/influenxio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/influenxio/ai-preferences/influenxio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/influenxio-ai-preferences.yml
coverage:
  checked: '2026-08-13'
  detail: Influenxio ships only an end-user SaaS product — its full 106-URL sitemap contains no developer, docs, or API page, and the one API host that exists, api.influenxio.com, is the web app's private backend that answers HTTP 401 JSON on every path probed including /openapi.json, /graphql, /mcp and every /.well-known/ location.
  evidence:
  - status: 401
    url: https://api.influenxio.com/openapi.json
  - status: 404
    url: https://www.influenxio.com/en-US/api
  - status: 200
    url: https://www.influenxio.com/sitemap-0.xml
  - status: 404
    url: https://www.influenxio.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Influenxio is an Instagram influencer-marketing platform that connects brands with a database of more than 500,000 influencer profiles through an AI-powered matching system. Brands use its campaign-management tooling to search, invite, and collaborate with influencers at scale for brand awareness, website traffic, and affiliate marketing, including a pay-per-click affiliate model and content-authorization workflows for reusing user-generated content. It is a B2B SaaS product aimed at marketers and brands rather than developers, and does not publish a public API, developer portal, or SDKs.
image: https://res.cloudinary.com/influenxio/image/upload/v1609926905/static/influenxio-thumbnail-2021.jpg
layout: provider
modified: '2026-08-13'
name: Influenxio
nav: Providers
network: true
overview: 'Influenxio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Influencer Marketing, Marketing, and Social Media.


  Influenxio''s developer surface includes pricing, support, engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: Influenxio Plans Pricing
  plan_count: 2
  slug: influenxio-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Influenxio Rate Limits
  slug: influenxio-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 18.2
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
screenshot: https://apis.io/screenshots/influenxio/influenxio-2026-07-25T222414.png
security:
- kind: domain-security
  name: Influenxio Domain Security
  slug: influenxio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: influenxio
tags:
- Company
- Enterprise
- Influencer Marketing
- Marketing
- Social Media
- Instagram
- Creator Economy
- Affiliate Marketing
- Software-as-a-Service
website: https://www.influenxio.com/en-US
---
