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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/statscompass-io/plans/statscompass-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statscompass-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/statscompass-io/hosts/statscompass-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statscompass-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/statscompass-io/vendors/statscompass-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statscompass-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://statscompass.io/pricing
- group: auth
  href: https://artifacts.apis.io/statscompass-io/security/statscompass-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statscompass-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statscompass.io/
- group: company
  title: ''
  type: Blog
  url: https://statscompass.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statscompass.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statscompass.io/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://statscompass.io/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: Stats Compass provides a free, privacy‑first analytics tool for Shopify merchants, helping them understand whether discounts and promotions actually increase revenue. The platform offers a simple calculator that compares actual sales against expected baselines, delivering plain‑language insights such as "expected", "real change", or "noise". Operated by Inference Labs, Stats Compass aims to make data‑driven decisions accessible without requiring data to leave the user’s computer.
image: https://statscompass.io/assets/commerce/promotions-og.png
layout: provider
modified: '2026-11-25'
name: Stats Compass
nav: Providers
network: true
overview: 'Stats Compass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Shopify, E-Commerce, and Data Visualization.


  Stats Compass'' developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Stats Compass Plans Pricing
  plan_count: 2
  slug: statscompass-io-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stats Compass Domain Security
  slug: statscompass-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: statscompass-io
tags:
- Analytics
- Shopify
- E-Commerce
- Data Visualization
website: https://statscompass.io/
---
