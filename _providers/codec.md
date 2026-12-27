---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
- group: commercial
  href: https://artifacts.apis.io/codec/plans/codec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/codec/rate-limits/codec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codec-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://codec.ai
- group: company
  title: ''
  type: Blog
  url: https://codec.ai/insights
- group: operate
  title: ''
  type: Support
  url: https://codec.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codec.ai/privacy
- group: auth
  href: https://artifacts.apis.io/codec/security/codec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codec-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/codec/llms/codec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codec-llms.txt
- group: other
  href: https://artifacts.apis.io/codec/privacy/codec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codec-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Codec sells audience-intelligence consulting delivered through a proprietary internal platform; its public presence is a seven-page Webflow marketing site with no developer, docs, pricing or sign-up path, and the only non-www host that resolves (app.codec.ai, the customer platform login) fails at the origin with a Cloudflare 525 SSL handshake error, so there is no developer program to profile.
  evidence:
  - status: 404
    url: https://codec.ai/openapi.json
  - status: 404
    url: https://codec.ai/.well-known/api-catalog
  - status: 525
    url: https://app.codec.ai/
  - status: 404
    url: https://www.codec.ai/pricing
  - status: 200
    url: https://codec.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Codec (CODEC AI) is an AI-powered audience-intelligence consultancy that helps ambitious global brands identify, understand, and activate high-value cultural communities to accelerate growth. Its work spans marketing strategy, brand and creative, and activation and measurement, powered by an award-winning proprietary AI platform, with case studies for enterprise brands such as Stella Artois, Frank's RedHot, and Moncler. Codec is a B2B consultancy rather than a developer-facing API provider — it publishes no public API, SDKs, or developer documentation. It was surfaced as a 500 Global portfolio company and added to the API Evangelist network for enrichment.
image: https://cdn.prod.website-files.com/65b296cf1c033f89b07ba342/65f48906d951be63c90d1342_open-graph.jpg
layout: provider
modified: '2026-08-13'
name: Codec
nav: Providers
network: true
overview: 'Codec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Audience Intelligence, Marketing, and Community.


  Codec''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: Codec Plans Pricing
  plan_count: 0
  slug: codec-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Codec Rate Limits
  slug: codec-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codec/codec-2026-07-25T205919.png
security:
- kind: domain-security
  name: Codec Domain Security
  slug: codec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codec
tags:
- Company
- Artificial Intelligence
- Audience Intelligence
- Marketing
- Community
- Brand Strategy
- Consulting
website: https://codec.ai
---
