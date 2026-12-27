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
- description: Artfinder provides a marketplace API (no public machine‑readable contract discovered).
  name: Artfinder API
  slug: artfinder-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/artfinder/hosts/artfinder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artfinder-hosts.yml
- group: other
  href: https://artifacts.apis.io/artfinder/vendors/artfinder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artfinder-vendors.yml
- group: build
  href: https://artifacts.apis.io/artfinder/packages/artfinder-packages.yml
  title: ''
  type: SDKs
  url: packages/artfinder-packages.yml
- group: build
  href: https://artifacts.apis.io/artfinder/packages/artfinder-packages.yml
  title: ''
  type: Packages
  url: packages/artfinder-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.artfinder.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artfinder.com/help/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.artfinder.com/art/price_max-500/
- group: company
  title: ''
  type: Newsroom
  url: https://www.artfinder.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.artfinder.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/artfinder
- group: auth
  href: https://artifacts.apis.io/artfinder/security/artfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artfinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artfinder.com
- group: docs
  title: ''
  type: Documentation
  url: https://about.artfinder.com/
- group: company
  title: ''
  type: About
  url: https://about.artfinder.com/
- group: other
  title: ''
  type: Sustainability
  url: https://about.artfinder.com/sustainability
- group: other
  title: ''
  type: Team
  url: https://about.artfinder.com/team
- group: other
  title: ''
  type: BCorp
  url: https://about.artfinder.com/b-corp
- group: other
  title: ''
  type: SellOn
  url: https://about.artfinder.com/sell
- group: other
  title: ''
  type: Curators
  url: https://about.artfinder.com/curators
- group: other
  title: ''
  type: TradeProgram
  url: https://about.artfinder.com/trade
- group: other
  title: ''
  type: PersonalShopping
  url: https://about.artfinder.com/personal-shopping
- group: other
  href: https://artifacts.apis.io/artfinder/privacy/artfinder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artfinder-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://about.artfinder.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Artfinder is an online marketplace that connects independent artists with buyers worldwide, offering a curated selection of original artworks, prints, and sculptures. The platform enables artists to showcase and sell their creations directly to collectors, providing detailed artist profiles, secure transactions, and worldwide shipping. Artfinder emphasizes supporting creative communities and fostering a vibrant art‑selling ecosystem.
image: https://d2m7ibezl7l5lt.cloudfront.net/img/v2/default-share-image.bca336466cdd.jpg
layout: provider
modified: '2026-09-26'
name: Artfinder
nav: Providers
network: true
overview: 'Artfinder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Art, E-Commerce, and Community.


  Artfinder''s developer surface includes support, pricing, engineering blog, documentation, and 18 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artfinder/artfinder-2026-10-11T100414.png
security:
- kind: domain-security
  name: Artfinder Domain Security
  slug: artfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artfinder
tags:
- Company
- Marketplace
- Art
- E-Commerce
- Community
website: https://www.artfinder.com
---
