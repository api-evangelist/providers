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
- description: Guides and reviews for cars and automotive technology.
  name: Car Guides
  slug: car-guides
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/digitaltrends/plans/digitaltrends-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digitaltrends-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/digitaltrends/hosts/digitaltrends-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitaltrends-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.digitaltrends.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.digitaltrends.com/cars/guides
- group: auth
  href: https://artifacts.apis.io/digitaltrends/security/digitaltrends-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitaltrends-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitaltrends.com
coverage:
  checked: '2026-12-01'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.digitaltrends.com/cars/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Digital Trends Media Group, operating the Digital Trends website, publishes technology news, reviews, and how‑to guides covering computing, mobile, gaming, automotive, and entertainment. The site serves a large audience with editorial content, product recommendations, and industry analysis, and it maintains a corporate presence with terms of use, privacy policy, and contact information.
image: https://i0.wp.com/cdn.dtmg.xyz/uploads/2020/10/dt_logo_lockup_blue.jpg?resize=1200%2C630&ssl=1
layout: provider
modified: '2026-11-30'
name: Digitaltrends
nav: Providers
network: true
overview: 'Digitaltrends is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Digitaltrends'' developer surface includes documentation and 5 more developer resources.'
plans:
- name: Digitaltrends Plans Pricing
  plan_count: 6
  slug: digitaltrends-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Digitaltrends Domain Security
  slug: digitaltrends-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digitaltrends
tags:
- Company
website: https://www.digitaltrends.com
---
