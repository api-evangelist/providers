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
- description: API documented on the developer portal but no machine‑readable contract found.
  name: Splint Invest API
  slug: splint-invest-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/splint-invest/hosts/splint-invest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/splint-invest-hosts.yml
- group: other
  href: https://artifacts.apis.io/splint-invest/vendors/splint-invest-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/splint-invest-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splintinvest.com/en/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.splintinvest.com/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.splintinvest.com/en/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.splintinvest.com/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.splintinvest.com/
- group: auth
  href: https://artifacts.apis.io/splint-invest/security/splint-invest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splint-invest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.splintinvest.com/
created: '2026-12-22'
description: Splint Invest offers European investors the ability to buy affordable shares in alternative assets such as art, collectibles, wine and trading cards. The platform sources, stores, insures and sells the physical assets, providing co‑ownership shares (Splints) that can be traded on a 24/7 marketplace. Investors can choose active or passive investing, with a minimum investment of 50 EUR per asset.
image: https://splintinvest.com/og-image.png
layout: provider
modified: '2026-12-22'
name: Splint Invest
nav: Providers
network: true
overview: 'Splint Invest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Alternative Investing, Art, Collectibles, Marketplace, and Co-Ownership.


  Splint Invest''s developer surface includes changelog, engineering blog, documentation, and 6 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Splint Invest Domain Security
  slug: splint-invest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: splint-invest
tags:
- Alternative Investing
- Art
- Collectibles
- Marketplace
- Co-Ownership
website: https://www.splintinvest.com/
---
