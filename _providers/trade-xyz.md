---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/trade-xyz/plans/trade-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trade-xyz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trade-xyz/changelog/trade-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trade-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/trade-xyz/lifecycle/trade-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trade-xyz-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/trade-xyz/llms/trade-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trade-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/trade-xyz/hosts/trade-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trade-xyz-hosts.yml
- group: build
  href: https://artifacts.apis.io/trade-xyz/integrations/trade-xyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trade-xyz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trade-xyz/vendors/trade-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trade-xyz-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trade.xyz/getting-started/account-types
- group: company
  title: ''
  type: Website
  url: https://trade.xyz
- group: auth
  href: https://artifacts.apis.io/trade-xyz/security/trade-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trade-xyz-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trade.xyz
- group: start
  title: ''
  type: Login
  url: https://app.trade.xyz/
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.trade.xyz/changelog
- group: operate
  title: ''
  type: Support
  url: https://app.trade.xyz/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trade.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trade.xyz/privacyPolicy
- group: other
  title: ''
  type: X
  url: https://x.com/tradexyz
- group: operate
  title: ''
  type: StatusPage
  url: https://hyperliquid.statuspage.io/
created: '2026-12-24'
description: Trade[XYZ] (stylized trade[XYZ], operated by XYZ Ltd) deploys perpetual futures markets on the Hyperliquid blockchain through HIP-3 builder-deployed perpetuals, covering stocks, equity indices, commodities, currencies and pre-IPO companies, and is developing HIP-4 Events markets. It also provides app.trade.xyz, a non-custodial web interface for trading these and other Hyperliquid markets 24/7. Backed by Paradigm.
image: https://trade.xyz/images/og.jpg
layout: provider
modified: '2026-12-24'
name: Trade[XYZ]
nav: Providers
network: true
overview: 'Trade[XYZ] is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Perpetual Futures, Decentralized Finance, and Hyperliquid.


  Trade[XYZ]''s developer surface includes changelog, getting-started guide, documentation, support, and 14 more developer resources.'
plans:
- name: Trade[XYZ] Plans Pricing
  plan_count: 14
  slug: trade-xyz-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Trade[XYZ] Rate Limits
  slug: trade-xyz-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 25.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 28.6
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trade[XYZ] Domain Security
  slug: trade-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trade-xyz
tags:
- Company
- Trading
- Perpetual Futures
- Decentralized Finance
- Hyperliquid
- Blockchain
- Derivatives
website: https://trade.xyz
---
