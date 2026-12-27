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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/shikomel/well-known/shikomel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shikomel-well-known.yml
- group: other
  href: https://artifacts.apis.io/shikomel/hosts/shikomel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shikomel-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shikomel/security/shikomel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shikomel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shikomel.com/
- group: company
  title: ''
  type: About
  url: https://corp.shikomel.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://corp.shikomel.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://corp.shikomel.com/news
- group: company
  title: ''
  type: Blog
  url: https://note.com/shikomel
- group: company
  title: ''
  type: Careers
  url: https://corp.shikomel.com/recruit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shikomel.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shikomel.com/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/shikomel_o
created: '2026-12-21'
description: 'Shikomel Food Tech Inc. (株式会社シコメルフードテック), founded December 2019 and based in Shibuya, Tokyo, operates Shikomel (シコメル), a smartphone-app platform that acts as a shared central kitchen for restaurants: operators order prep-ready (仕込み済み) items from well-known restaurants or have their own recipes reproduced, then simply wait for delivery, cutting prep and ordering work. The company also offers menu development and consulting for restaurants and food businesses under the mission of food supply-chain DX. Its websites link to no developer API.'
image: https://shikomel.com/images/shikomel-ogp_main.webp
layout: provider
modified: '2026-12-24'
name: Shikomel Food Tech
nav: Providers
network: true
overview: 'Shikomel Food Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Restaurant, Central Kitchen, and Food Supply Chain.


  Shikomel Food Tech''s developer surface includes support, engineering blog, and 10 more developer resources.'
plans:
- name: Shikomel Food Tech Plans Pricing
  plan_count: 0
  slug: shikomel-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Shikomel Food Tech Rate Limits
  slug: shikomel-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shikomel Food Tech Domain Security
  slug: shikomel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shikomel
tags:
- Company
- Food Tech
- Restaurant
- Central Kitchen
- Food Supply Chain
- Mobile App
- Japan
website: https://shikomel.com/
---
