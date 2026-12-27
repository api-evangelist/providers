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
  href: https://artifacts.apis.io/gameon2/hosts/gameon2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gameon2-hosts.yml
- group: other
  href: https://artifacts.apis.io/gameon2/vendors/gameon2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gameon2-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gameon2.com/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://gameon2.com/news/4.html
- group: auth
  href: https://artifacts.apis.io/gameon2/security/gameon2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameon2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gameon2.com
coverage:
  checked: '2026-12-02'
  detail: The provider’s website serves only a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://www.gameon2.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gameon2 is a Hong Kong‑based gaming and entertainment company that develops and publishes mobile and online games. It operates a portfolio of titles across multiple platforms, engages in partnerships with technology providers, and maintains a corporate site with investor relations, product information, and recruitment pages. The company’s public presence includes detailed news releases, product showcases, and contact information for business inquiries.
layout: provider
modified: '2026-12-02'
name: Gameon2
nav: Providers
network: true
overview: Gameon2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Entertainment, Mobile Games, Hong Kong, and Technology.
random_paper: 1
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gameon2/gameon2-2026-12-08T211346.png
security:
- kind: domain-security
  name: Gameon2 Domain Security
  slug: gameon2-domain-security
  summary_line: TLSv1.3
slug: gameon2
tags:
- Gaming
- Entertainment
- Mobile Games
- Hong Kong
- Technology
website: https://www.gameon2.com
---
