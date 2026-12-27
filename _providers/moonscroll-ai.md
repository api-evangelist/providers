---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: API for MoonScroll video intelligence platform
  name: MoonScroll API
  slug: moonscroll-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/moonscroll-ai/plans/moonscroll-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moonscroll-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/moonscroll-ai/hosts/moonscroll-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonscroll-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonscroll-ai/vendors/moonscroll-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moonscroll-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moonscroll-ai/security/moonscroll-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonscroll-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonscroll.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://moonscroll.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://my.moonscroll.ai/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://moonscroll.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonscroll.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonscroll.ai/privacy-policy/
coverage:
  checked: '2026-11-19'
  detail: Pricing page loads a JavaScript app, no machine‑readable OpenAPI spec found
  evidence:
  - status: 200
    url: https://moonscroll.ai/pricing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: MoonScroll is a video intelligence platform that uses AI to analyze short-form video content across TikTok, Reels, and Shorts. It provides creators, brands, agencies, and platforms with actionable insights, competitive intelligence, and content strategy recommendations, delivering brief daily reports instead of raw data dumps. The service offers a free trial, API access, and aims to level the playing field for content creators of all sizes.
image: https://moonscroll.ai/og-default.png
layout: provider
modified: '2026-11-19'
name: MoonScroll
nav: Providers
network: true
overview: 'MoonScroll is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Analytics, and Short-form.


  MoonScroll''s developer surface includes getting-started guide, support, pricing, and 7 more developer resources.'
plans:
- name: MoonScroll Plans Pricing
  plan_count: 3
  slug: moonscroll-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.17
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoonScroll Domain Security
  slug: moonscroll-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moonscroll-ai
tags:
- Company
- Video
- Artificial Intelligence
- Analytics
- Short-form
- Marketing
website: https://moonscroll.ai/
---
