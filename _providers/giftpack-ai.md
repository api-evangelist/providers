---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Giftpack AI provides a platform for custom merchandise, branded storefronts, and automated rewards via its API.
  name: Giftpack AI API
  slug: giftpack-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/giftpack-ai/plans/giftpack-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giftpack-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/giftpack-ai/llms/giftpack-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giftpack-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/giftpack-ai/hosts/giftpack-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giftpack-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giftpack.ai/terms/
- group: auth
  title: ''
  type: Security
  url: https://giftpack.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giftpack.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://giftpack.ai/press/
- group: start
  title: ''
  type: Login
  url: https://giftpack.ai/user/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Giftpack
- group: auth
  href: https://artifacts.apis.io/giftpack-ai/security/giftpack-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giftpack-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giftpack.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://giftpack.ai/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.giftpack.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://giftpack.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.giftpack.ai/
- group: operate
  title: ''
  type: Support
  url: https://giftpack.ai/contact/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://giftpack.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Giftpack AI provides a platform for custom merchandise, branded storefronts, and automated rewards. Founded in 2016, it enables organizations to design, produce, and globally deliver personalized gifts and experiences, leveraging AI-driven design tools and a supply chain network. The service supports companies of all sizes to build brand‑safe merchandise, automate gifting programs, and measure impact across 195 countries, serving over 1,400 clients with millions of gifts delivered.
image: https://giftpack.ai/_next/static/media/logo.12345.png
layout: provider
modified: '2026-12-02'
name: Giftpack AI
nav: Providers
network: true
overview: 'Giftpack AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Merchandise, Rewards, Artificial Intelligence, and Global.


  Giftpack AI''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: Giftpack AI Plans Pricing
  plan_count: 3
  slug: giftpack-ai-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giftpack-ai/giftpack-ai-2026-12-08T212327.png
security:
- kind: domain-security
  name: Giftpack AI Domain Security
  slug: giftpack-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: giftpack-ai
tags:
- Company
- Merchandise
- Rewards
- Artificial Intelligence
- Global
website: https://giftpack.ai/
---
