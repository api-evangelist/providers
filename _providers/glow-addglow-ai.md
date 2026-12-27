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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/glow-addglow-ai/hosts/glow-addglow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glow-addglow-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/glow-addglow-ai/security/glow-addglow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glow-addglow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.addglow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.addglow.com/privacy-policy
created: '2026-12-16'
description: AddGlow AI (AddGlow, Inc., listed in the Stellation portfolio as Glow) is an AI-powered, human-reviewed video generation service for e-commerce brands and retailers. Merchants upload one or two product photos, the service generates short product videos that experts review and refine, and the company says its API makes it easy to upload the finished videos to existing product pages. It serves apparel, handbags, shoes, home and beauty categories, with videos usable on product pages, social media and ads.
image: https://framerusercontent.com/images/nY1ZiKvbWkrSbUEefppZi9QU8sQ.png
layout: provider
modified: '2026-12-16'
name: AddGlow AI
nav: Providers
network: true
overview: AddGlow AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, E-Commerce, and Product Videos.
plans:
- name: AddGlow AI Plans Pricing
  plan_count: 0
  slug: glow-addglow-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: AddGlow AI Rate Limits
  slug: glow-addglow-ai-rate-limits
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 17.9
      score: 7.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AddGlow AI Domain Security
  slug: glow-addglow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glow-addglow-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- E-Commerce
- Product Videos
- Retail
website: https://www.addglow.com/
---
