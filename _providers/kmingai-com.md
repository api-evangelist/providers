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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/kmingai-com/plans/kmingai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kmingai-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kmingai-com/hosts/kmingai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kmingai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kmingai-com/vendors/kmingai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kmingai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.kmingai.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.kmingai.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/kmingai-com/security/kmingai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kmingai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kmingai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://app.kmingai.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://kmingai.com/workbuddy
- group: docs
  title: ''
  type: APIReference
  url: https://kmingai.com/workbuddy
- group: start
  title: ''
  type: GettingStarted
  url: https://kmingai.com/workbuddy
- group: operate
  title: ''
  type: Support
  url: https://kmingai.com/contact
- group: company
  title: ''
  type: Blog
  url: https://kmingai.com/blog
created: '2026-11-13'
description: KONGMING AI provides an AI operating system for cross‑border e‑commerce companies, offering digital employee teams that understand business data, invoke tools, and deliver usable results. The platform includes a toolbox of AI‑powered tools such as WorkBuddy, Doubao, and Echo Work, integrates with Shopify, Amazon, and TikTok, and delivers automated content generation, advertising assets, and enterprise intelligence to accelerate growth.
layout: provider
modified: '2026-11-13'
name: KONGMING AI
nav: Providers
network: true
overview: 'KONGMING AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Digital Workforce, Automation, and Cross-Border.


  KONGMING AI''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, and 7 more developer resources.'
plans:
- name: KONGMING AI Plans Pricing
  plan_count: 6
  slug: kmingai-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/kmingai-com/kmingai-com-2026-12-08T223059.png
security:
- kind: domain-security
  name: KONGMING AI Domain Security
  slug: kmingai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kmingai-com
tags:
- Artificial Intelligence
- E-Commerce
- Digital Workforce
- Automation
- Cross-Border
website: https://kmingai.com/
---
