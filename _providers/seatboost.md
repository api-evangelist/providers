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
  href: https://artifacts.apis.io/seatboost/hosts/seatboost-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seatboost-hosts.yml
- group: other
  href: https://artifacts.apis.io/seatboost/vendors/seatboost-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seatboost-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seatboost.com/terms_and_conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seatboost.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://seatboost.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://seatboost.com/team/
- group: auth
  href: https://artifacts.apis.io/seatboost/security/seatboost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seatboost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seatboost.com/
coverage:
  checked: '2026-12-21'
  detail: SeatBoost does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://seatboost.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SeatBoost provides a platform that allows airline passengers to bid for seat upgrades in real‑time auctions before departure. The service integrates with airline reservation systems, offering travelers the chance to secure premium seats at potentially lower cost while giving airlines a tool to increase ancillary revenue. SeatBoost emphasizes a user‑friendly mobile app experience, secure payments, and transparent bidding processes.
image: https://seatboost.com/wp-content/uploads/2024/08/SeatBoost-Social-Share-02-logo.jpg
layout: provider
modified: '2026-12-21'
name: SeatBoost
nav: Providers
network: true
overview: SeatBoost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Airlines, Bidding, and Seat Upgrade.
random_paper: 20
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SeatBoost Domain Security
  slug: seatboost-domain-security
  summary_line: TLSv1.3
slug: seatboost
tags:
- Company
- Travel
- Airlines
- Bidding
- Seat Upgrade
website: https://seatboost.com/
---
