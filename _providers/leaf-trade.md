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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leaf.trade/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaf.trade/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://leaf.trade/press/
- group: start
  title: ''
  type: Login
  url: https://app.leaf.trade/account/login/
- group: other
  title: ''
  type: Leadership
  url: https://leaf.trade/team/james-yi/
- group: company
  title: ''
  type: Blog
  url: https://leaf.trade/blog/
- group: other
  href: https://artifacts.apis.io/leaf-trade/hosts/leaf-trade-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leaf-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/leaf-trade/vendors/leaf-trade-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leaf-trade-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leaf-trade/security/leaf-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaf-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leaf.trade
coverage:
  detail: Documentation pages are publicly reachable but no machine‑readable API contract (OpenAPI/GraphQL/AsyncAPI) was found.
  evidence:
  - status: 200
    url: https://leaf.trade/wholesale-cannabis-marketplace/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Leaf Trade operates a wholesale cannabis marketplace that connects cannabis brands, cultivators, distributors, and licensed dispensaries. Its platform provides tools for ordering, inventory management, fulfillment, and digital payments, enabling participants to conduct B2B transactions across multiple markets. The service also offers integrations with industry systems such as Metrc and BioTrack, as well as advertising solutions for brands.
image: https://leaf.trade/wp-content/uploads/2022/08/Leaf-Trade-Blog-Image.png
layout: provider
modified: '2026-12-05'
name: Leaf Trade
nav: Providers
network: true
overview: 'Leaf Trade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale Marketplace, Cannabis, Cultivators, Distributor, and Dispensaries.


  Leaf Trade''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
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
  name: Leaf Trade Domain Security
  slug: leaf-trade-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leaf-trade
tags:
- Wholesale Marketplace
- Cannabis
- Cultivators
- Distributor
- Dispensaries
- Payments
- Integration
- Advertising
website: https://leaf.trade
---
