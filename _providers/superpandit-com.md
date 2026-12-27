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
  href: https://artifacts.apis.io/superpandit-com/plans/superpandit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superpandit-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/superpandit-com/llms/superpandit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superpandit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/superpandit-com/hosts/superpandit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superpandit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/superpandit-com/vendors/superpandit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superpandit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/superpandit-com/security/superpandit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpandit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superpandit.com/
- group: company
  title: ''
  type: Blog
  url: https://superpandit.com/predictions
- group: start
  title: ''
  type: Login
  url: https://app.superpandit.com/
- group: company
  title: ''
  type: Newsroom
  url: https://superpandit.com/muhurat/news
- group: commercial
  title: ''
  type: Pricing
  url: https://superpandit.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superpandit.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://superpandit.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superpandit.com/terms
coverage:
  checked: '2026-11-26'
  detail: SuperPandit provides astrology content via a website with no public API surface.
  evidence:
  - status: 200
    url: https://superpandit.com/
  reason: not-a-software-company
  state: none
created: '2026-11-26'
description: SuperPandit offers free Vedic astrology services, providing users with personalized kundli (birth charts), daily horoscopes, rashifal, and panchang. The platform delivers accurate Jyotish insights without requiring sign‑up, targeting individuals seeking astrological guidance for personal and spiritual decisions. It emphasizes privacy, data security, and a seamless web experience across devices.
image: https://superpandit.com/og/home.png
layout: provider
modified: '2026-11-26'
name: SuperPandit
nav: Providers
network: true
overview: 'SuperPandit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Vedic, Horoscope, and Birth Chart.


  SuperPandit''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
plans:
- name: SuperPandit Plans Pricing
  plan_count: 3
  slug: superpandit-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuperPandit Domain Security
  slug: superpandit-com-domain-security
  summary_line: TLSv1.3
slug: superpandit-com
tags:
- Company
- Astrology
- Vedic
- Horoscope
- Birth Chart
website: https://superpandit.com/
---
