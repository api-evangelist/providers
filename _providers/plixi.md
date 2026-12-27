---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
- group: operate
  href: https://artifacts.apis.io/plixi/rate-limits/plixi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plixi-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://plixi.com/resources/feed
- group: company
  title: ''
  type: Website
  url: https://plixi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://plixi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://plixi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://plixi.com/login
- group: company
  title: ''
  type: Blog
  url: https://plixi.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://plixi.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plixi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plixi.com/privacy
- group: auth
  href: https://artifacts.apis.io/plixi/security/plixi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plixi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plixi/plans/plixi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plixi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plixi/llms/plixi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plixi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plixi/terms/plixi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plixi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plixi/privacy/plixi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plixi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plixi/eligibility/plixi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plixi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plixi/ai-preferences/plixi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plixi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plixi/data-license/plixi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plixi-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Plixi is a consumer Instagram-growth subscription with no developer surface at all — /api, /developers, /docs and /openapi.json return 404, no api./docs./developer. subdomain resolves, and the only /.well-known/ 200s are the marketing site's HTML single-page-app shell rather than documents.
  evidence:
  - status: 404
    url: https://plixi.com/developers
  - status: 404
    url: https://plixi.com/openapi.json
  - status: 404
    url: https://plixi.com/graphql
  - status: 200
    url: https://plixi.com/.well-known/agent-card.json
  - status: 530
    url: https://help.plixi.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Plixi is an AI-powered Instagram growth platform that helps influencers, businesses, e-commerce brands, and content creators gain authentic followers through organic automation rather than bots or fake accounts. The service combines paid advertising, micro-interactions, and niche audience-data clustering with a machine-learning targeting feature (AI-Match) that lets users train the algorithm by rating accounts. It provides a real-time analytics dashboard, optional expert account management (Plixi Experts), and a subscription model across Basic, Pro, and Experts tiers. Plixi is a consumer SaaS product and does not publish a public developer API; it was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network.
image: https://cdn.plixi.com/images/plixi-logo-new.png
layout: provider
modified: '2026-10-06'
name: Plixi
nav: Providers
network: true
overview: 'Plixi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Instagram, Marketing, and Growth.


  Plixi''s developer surface includes pricing, signup flow, engineering blog, support, and 14 more developer resources.'
plans:
- name: Plixi Plans Pricing
  plan_count: 3
  slug: plixi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Plixi Rate Limits
  slug: plixi-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.4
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
screenshot: https://apis.io/screenshots/plixi/plixi-2026-09-02T151524.png
security:
- kind: domain-security
  name: Plixi Domain Security
  slug: plixi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plixi
tags:
- Company
- Social Media
- Instagram
- Marketing
- Growth
- Analytics
- Software-as-a-Service
- Influencer
website: https://plixi.com
---
