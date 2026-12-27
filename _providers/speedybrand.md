---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
  url: https://speedybrand.io
- group: commercial
  title: ''
  type: Pricing
  url: https://speedybrand.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://speedybrand.io/login
- group: company
  title: ''
  type: Blog
  url: https://speedybrand.io/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speedybrand.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speedybrand.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpeedyBrand
- group: auth
  href: https://artifacts.apis.io/speedybrand/security/speedybrand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speedybrand-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/speedybrand/plans/speedybrand-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speedybrand-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/speedybrand/rate-limits/speedybrand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/speedybrand-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/speedybrand/llms/speedybrand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speedybrand-llms.txt
- group: design
  href: https://artifacts.apis.io/speedybrand/lifecycle/speedybrand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speedybrand-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/speedybrand/privacy/speedybrand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/speedybrand-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: SpeedyBrand's only programmatic surface is a "Speedy" app inside Zapier exposing a New Blog Post trigger; its own developer surface has decayed away — the help centre at learn.speedybrand.io returns nginx 502 on every path, the former ChatGPT-plugin host api.speedybrand.io completes a TLS handshake but never sends an HTTP response, and the SpeedyBrand/docs GitHub repo is an unmodified Mintlify starter whose openapi.json is Mintlify's sample Plant Store spec.
  evidence:
  - status: 502
    url: https://learn.speedybrand.io/
  - status: 0
    url: https://api.speedybrand.io/.well-known/ai-plugin.json
  - status: 404
    url: https://speedybrand.io/developers
  - status: 404
    url: https://speedybrand.io/openapi.json
  - status: 200
    url: https://zapier.com/apps/speedy/integrations
  reason: marketplace-only
  state: gated
created: '2026-07-17'
description: SpeedyBrand (Speedy) is an AI-powered content marketing and SEO platform that helps businesses generate SEO-optimized blog posts, social media content, AI images, and Google Ads, along with keyword research, competitor analysis, technical SEO audits, and backlink recommendations. It generates content in 49+ languages across 100+ regions and offers one-click publishing plus integrations with WordPress, Webflow, Shopify, Zapier, Google Search Console, LinkedIn, Twitter, Instagram, and Facebook. Backed by GV (Google Ventures), Speedy targets small businesses and enterprises seeking to scale organic traffic. The product is a no-code SaaS web application; no public developer API or API documentation is published as of this profile.
image: https://speedybrand.io/favicon.ico
layout: provider
modified: '2026-08-13'
name: SpeedyBrand
nav: Providers
network: true
overview: 'SpeedyBrand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, SEO, Content Marketing, and Artificial Intelligence.


  SpeedyBrand''s developer surface includes pricing, signup flow, engineering blog, and 10 more developer resources.'
plans:
- name: SpeedyBrand Plans Pricing
  plan_count: 2
  slug: speedybrand-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: SpeedyBrand Rate Limits
  slug: speedybrand-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speedybrand/speedybrand-2026-09-02T160405.png
security:
- kind: domain-security
  name: SpeedyBrand Domain Security
  slug: speedybrand-domain-security
  summary_line: TLSv1.2 · DMARC
slug: speedybrand
tags:
- Company
- Enterprise
- SEO
- Content Marketing
- Artificial Intelligence
- Content Generation
- Marketing
- Software-as-a-Service
website: https://speedybrand.io
---
