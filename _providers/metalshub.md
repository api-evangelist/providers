---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/metalshub/security/metalshub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metalshub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metals-hub.com
- group: company
  title: ''
  type: Blog
  url: https://www.metals-hub.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metals-hub.com/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metals-hub.com/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.metals-hub.com/en/contact/
- group: start
  title: ''
  type: Login
  url: https://trade.metals-hub.com/
- group: start
  title: ''
  type: SignUp
  url: https://trade.metals-hub.com/auth/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metalshub
- group: other
  href: https://artifacts.apis.io/metalshub/privacy/metalshub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metalshub-privacy-policy.yml
created: '2026-07-17'
description: Metalshub (Metals Hub GmbH) is a Berlin-based digital platform for the metals, mining, and recycling industries, enabling over 2,800 industry participants to buy, sell, and trade raw materials online. Its procurement, sales, and tolling solutions help companies source ferroalloys, minor metals, noble alloys, and recycled materials, discover new suppliers and customers, run digital tenders and auctions, and manage the full transaction lifecycle from negotiation to contract. Backed by Point Nine and other investors, Metalshub operates a login-gated trading application at trade.metals-hub.com. No public API or developer program was found during enrichment.
image: https://wp.metals-hub.com/wp-content/uploads/2026/07/Homepage-Feature.webp
layout: provider
modified: '2026-07-20'
name: Metalshub
nav: Providers
network: true
overview: 'Metalshub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Metals, Commodities, Procurement, and Marketplace.


  Metalshub''s developer surface includes engineering blog, pricing, support, signup flow, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metalshub/metalshub-2026-08-07T172652.png
security:
- kind: domain-security
  name: Metalshub Domain Security
  slug: metalshub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metalshub
tags:
- Company
- Metals
- Commodities
- Procurement
- Marketplace
- Trading
- Raw Materials
- Mining
- Supply Chain
- B2B
website: https://www.metals-hub.com
---
