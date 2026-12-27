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
  href: https://artifacts.apis.io/royalty-exchange/hosts/royalty-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/royalty-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/royalty-exchange/vendors/royalty-exchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/royalty-exchange-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://royaltyexchange.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://royaltyexchange.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.royaltyexchange.com/auth/sign-in
- group: company
  title: ''
  type: Blog
  url: https://royaltyexchange.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/royaltyexchange
- group: auth
  href: https://artifacts.apis.io/royalty-exchange/security/royalty-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royalty-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://royaltyexchange.com
coverage:
  checked: '2026-12-17'
  detail: Royalty Exchange operates a marketplace without a public developer API, offering no documented API surface.
  evidence:
  - status: 200
    url: https://royaltyexchange.com
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Royalty Exchange is a marketplace that enables creators and owners of music, film, and trademark royalties to sell their future royalty streams to investors. The platform provides a transparent, regulated environment where buyers can acquire royalty assets and receive ongoing payments, while sellers gain immediate capital. It offers tools for valuation, transaction management, and compliance, serving both individual artists and large rights holders.
image: https://cdn.prod.website-files.com/604a7d8abe731579c1cdfd8b/6af771138d48ae5a4f8dac1b_og-image.png
layout: provider
modified: '2026-12-17'
name: Royalty Exchange
nav: Providers
network: true
overview: 'Royalty Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Royalties, Music, and Film.


  Royalty Exchange''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Royalty Exchange Domain Security
  slug: royalty-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: royalty-exchange
tags:
- Company
- Marketplace
- Royalties
- Music
- Film
- Trademarks
website: https://royaltyexchange.com
---
