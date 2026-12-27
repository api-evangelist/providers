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
  href: https://artifacts.apis.io/wedsociety/hosts/wedsociety-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wedsociety-hosts.yml
- group: other
  href: https://artifacts.apis.io/wedsociety/vendors/wedsociety-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wedsociety-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wedsociety.com/terms-of-use/
- group: company
  title: ''
  type: Newsroom
  url: https://www.wedsociety.com/resources/news/bold-colors-at-weddings
- group: start
  title: ''
  type: Login
  url: https://www.wedsociety.com/login/
- group: auth
  href: https://artifacts.apis.io/wedsociety/security/wedsociety-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wedsociety-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wedsociety.com/
- group: company
  title: ''
  type: About
  url: https://www.wedsociety.com/about/
- group: other
  title: ''
  type: Advertise
  url: https://www.wedsociety.com/advertise/
- group: other
  title: ''
  type: Franchise
  url: https://franchise.wedsociety.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wedsociety.com/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://franchise.wedsociety.com/legal-franchise/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wedsociety/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@wedsociety
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/WedSociety/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wedsociety
created: '2026-12-24'
description: Wed Society (styled Wed Society®) is a nationally franchised wedding media and wedding planning platform founded in 2007 by Kami Huddleston and Ashley Bowen Murphy. Its locally owned market brands use digital, social and print media to showcase inspirational weddings and local wedding vendors, connecting engaged couples with wedding professionals, and it sells vendor advertising memberships and home-based franchise territories. Originally surfaced via the API Evangelist harvest backlog (EquityZen secondary-market listing); no public developer API is advertised on its site.
image: https://media.wedsociety.com/wp-content/uploads/2025/09/Wed-Society-Homepage_STEPHANIE-BRAZZLE-PHOTOGRAPHY.jpg
layout: provider
modified: '2026-12-24'
name: Wed Society
nav: Providers
network: true
overview: 'Wed Society is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weddings, Wedding Planning, Media, and Franchising.


  Wed Society''s developer surface includes legal docs and 15 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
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
    developer_ergonomics: 0.0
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wed Society Domain Security
  slug: wedsociety-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wedsociety
tags:
- Company
- Weddings
- Wedding Planning
- Media
- Franchising
- Advertising
- Local Vendors
website: https://www.wedsociety.com/
---
