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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/viavia/hosts/viavia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viavia-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.viavia.live/login
- group: auth
  href: https://artifacts.apis.io/viavia/security/viavia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viavia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viavia.live/
- group: company
  title: ''
  type: About
  url: https://www.viavia.live/about/our-story
- group: company
  title: ''
  type: Press
  url: https://www.viavia.live/about/press
- group: operate
  title: ''
  type: Support
  url: https://www.viavia.live/service/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.viavia.live/service/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viavia.live/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viavia.live/legal/privacypolicy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/viavia.live/
created: '2026-12-24'
description: VIAVIA (ViaVia Corporation / Viavia Corp.) is a video-first fashion e-commerce company based in West Hollywood, California. It runs VIAVIA.live, a multi-brand online fashion retail destination aimed at Gen Z shoppers that offers new designers and clothing, denim, dresses and accessories, with creator-driven video content. In 2022 it announced a seed round led by New Enterprise Associates and Basis Set Ventures. It publishes no public developer API.
image: https://www.viavia.live/favicon.ico
layout: provider
modified: '2026-12-24'
name: VIAVIA
nav: Providers
network: true
overview: 'VIAVIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fashion, Retail, and Video Commerce.


  VIAVIA''s developer surface includes support, FAQ, and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VIAVIA Domain Security
  slug: viavia-domain-security
  summary_line: TLSv1.3
slug: viavia
tags:
- Company
- E-Commerce
- Fashion
- Retail
- Video Commerce
- Consumer
website: https://www.viavia.live/
---
