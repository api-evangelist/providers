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
  href: https://artifacts.apis.io/gosats/hosts/gosats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gosats-hosts.yml
- group: other
  href: https://artifacts.apis.io/gosats/vendors/gosats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gosats-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gosats/security/gosats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gosats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gosats.io
- group: company
  title: ''
  type: About
  url: https://gosats.io/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gosats/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/gosatsapp
- group: company
  title: ''
  type: Careers
  url: https://www.workatastartup.com/companies/gosats
created: '2026-12-16'
description: GoSats is an Indian cashback and rewards app, operated by Saffroncoin Solutions Pvt Ltd and backed by Y Combinator, Accel and Konvoy, that lets consumers earn rewards in Bitcoin (sats) or gold when they shop online at Indian brands, buy brand gift vouchers, pay bills, and spend with the GoSats VISA prepaid card. Rewards are auto-credited to an in-app wallet and can be redeemed for vouchers or withdrawn. The company publishes no public developer API or developer documentation on gosats.io.
image: https://gosats.io/images/ogTag.png
layout: provider
modified: '2026-12-16'
name: GoSats
nav: Providers
network: true
overview: GoSats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Cashback, Rewards, and Fintech.
random_paper: 17
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GoSats Domain Security
  slug: gosats-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gosats
tags:
- Company
- Bitcoin
- Cashback
- Rewards
- Fintech
- Prepaid Cards
- India
website: https://gosats.io
---
