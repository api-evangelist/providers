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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Air Native is a conversion service that transforms Bubble web applications into native iOS and Android mobile apps. It delivers ready-made app builds within 24 hours (business days) at a one-time pric
  name: Zeroqode Air Native
  slug: air-native
- description: Zeroqode offers 800+ Bubble plugins covering maps (Mapbox), charts (Apex Charts), payments (Stripe), media (PDF, video, audio), AI (OpenAI image generation), third-party API connectors (Salesforce, Po
  name: Zeroqode Bubble Plugins
  slug: bubble-plugins
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/zeroqode/plans/zeroqode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeroqode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zeroqode/rate-limits/zeroqode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zeroqode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zeroqode/finops/zeroqode-finops.yml
  title: ''
  type: FinOps
  url: finops/zeroqode-finops.yml
- group: auth
  href: https://artifacts.apis.io/zeroqode/security/zeroqode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeroqode-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeroqode
- group: company
  title: Zeroqode Website
  type: Website
  url: https://zeroqode.com/
- group: docs
  title: Zeroqode Documentation
  type: Documentation
  url: https://docs.zeroqode.com/
- group: build
  title: Zeroqode Plugins for Bubble
  type: Integrations
  url: https://zeroqode.com/plugins
- group: operate
  title: Zeroqode Community Forum
  type: Forums
  url: https://forum.zeroqode.com/
- group: build
  title: Zeroqode GitHub
  type: GitHub
  url: https://github.com/zeroqode
- group: other
  title: Zeroqode on Product Hunt
  type: Social
  url: https://www.producthunt.com/products/zeroqode
created: '2025-03-01'
description: Zeroqode is a leading no-code development platform and Bubble agency that provides app templates, plugins, courses, and automation tools for building scalable applications without coding. It offers 800+ plugins for Bubble.io, the Air Native mobile app conversion service, and Framer plugins. Zeroqode helps founders and developers build apps 10x faster using no-code and AI tooling.
finops:
- has_sources: false
  method: generated
  name: Zeroqode Finops
  primary_unit: request
  service_category: API
  slug: zeroqode-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeroqode.png
layout: provider
modified: '2026-05-03'
name: Zeroqode
nav: Providers
network: true
overview: 'Zeroqode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include App Development, Automation, Bubble, Mobile, and No-Code.


  Zeroqode''s developer surface includes documentation, GitHub presence, and 9 more developer resources.'
plans:
- name: Zeroqode Plans Pricing
  plan_count: 3
  slug: zeroqode-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Zeroqode Rate Limits
  slug: zeroqode-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeroqode/zeroqode-2026-06-20T201842.png
security:
- kind: domain-security
  name: Zeroqode Domain Security
  slug: zeroqode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeroqode
tags:
- App Development
- Automation
- Bubble
- Mobile
- No-Code
- Plugins
website: https://zeroqode.com/
---
