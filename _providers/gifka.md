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
api_count: 1
apis:
- description: Public API for searching and retrieving GIFs and stickers.
  name: Gifka API
  slug: gifka-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gifka/hosts/gifka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gifka-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gifka.me/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://gifka.me/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gifka.me/privacy
- group: start
  title: ''
  type: Login
  url: https://gifka.me/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gifka.me/developer
- group: company
  title: ''
  type: Blog
  url: https://gifka.me/blog
- group: auth
  href: https://artifacts.apis.io/gifka/security/gifka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gifka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gifka.me/
- group: docs
  title: ''
  type: Documentation
  url: https://api.gifka.me/docs
coverage:
  checked: '2026-12-15'
  detail: Developer portal pages render via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://gifka.me/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Gifka operates a Russian-language catalog of animated GIFs and stickers, serving users across Russia and the CIS. The platform offers searchable collections, downloadable media in GIF, MP4, and WebP formats, and integrates with messaging services like Telegram. It provides a public API for searching and retrieving media assets, documented at https://api.gifka.me/docs.
image: https://gifka.me/brand/og-1200x630.png
layout: provider
modified: '2026-12-14'
name: Gifka
nav: Providers
network: true
overview: 'Gifka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, GIF, Stickers, and Russia.


  Gifka''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 17.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gifka Domain Security
  slug: gifka-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gifka
tags:
- Company
- Media
- GIF
- Stickers
- Russia
website: https://gifka.me/
---
