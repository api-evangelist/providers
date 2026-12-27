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
  href: https://artifacts.apis.io/propertyroomcom/hosts/propertyroomcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propertyroomcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/propertyroomcom/vendors/propertyroomcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propertyroomcom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.propertyroom.com/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.propertyroom.com/account/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.propertyroom.com/media/epk-backgrounder
- group: start
  title: ''
  type: Login
  url: https://www.propertyroom.com/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.propertyroom.com/about-us/management
- group: company
  title: ''
  type: Blog
  url: https://blog.propertyroom.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.propertyroom.com/support/solutions/folders/44001196777
- group: docs
  title: ''
  type: Documentation
  url: https://help.propertyroom.com/
- group: auth
  href: https://artifacts.apis.io/propertyroomcom/security/propertyroomcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertyroomcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.propertyroom.com
coverage:
  checked: '2026-12-17'
  detail: The provider's support site (help.propertyroom.com) contains only HTML documentation with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://help.propertyroom.com/support/home
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: PropertyRoom.com operates an online marketplace for police auctions and government surplus items, connecting buyers with a wide range of assets including vehicles, jewelry, electronics, and collectibles. Founded in 1999, the platform provides auction services, consignment options, and support for sellers, while offering tools for bidders to track activity, place bids, and manage purchases. The company emphasizes secure transactions, transparent listings, and a user-friendly experience for both individual and commercial buyers.
layout: provider
modified: '2026-12-17'
name: PropertyRoom.com
nav: Providers
network: true
overview: 'PropertyRoom.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Marketplace, Government Surplus, and Consumer.


  PropertyRoom.com''s developer surface includes support, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PropertyRoom.com Domain Security
  slug: propertyroomcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: propertyroomcom
tags:
- Company
- Auctions
- Marketplace
- Government Surplus
- Consumer
- Online
website: https://www.propertyroom.com
---
