---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
- group: agent
  href: https://artifacts.apis.io/trasia/llms/trasia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trasia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trasia/plans/trasia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trasia-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trasia/hosts/trasia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trasia-hosts.yml
- group: build
  href: https://artifacts.apis.io/trasia/integrations/trasia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trasia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trasia/vendors/trasia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trasia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trasia/security/trasia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trasia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trasia.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trasia.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trasia.xyz/getting-started/overview
- group: operate
  title: ''
  type: Support
  url: https://docs.trasia.xyz/account/notifications-and-support
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.trasia.xyz/resources/fees-minimums-and-risks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trasia.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trasia.xyz/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trasia.xyz/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/trasiaxyz
coverage:
  checked: '2026-12-24'
  detail: Trasia is a non-custodial trading front-end whose docs (docs.trasia.xyz, every page indexed in its llms.txt) describe only end-user trading on Hyperliquid, with no API, SDK or developer program of its own; api.trasia.xyz answers 404 at its root and the only API users touch is Hyperliquid's API-wallet key for sign-in.
  evidence:
  - status: 200
    url: https://docs.trasia.xyz/llms-full.txt
  - status: 200
    url: https://docs.trasia.xyz/
  - status: 404
    url: https://api.trasia.xyz/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trasia, operated by Trasia Labs Limited, is a non-custodial web and mobile interface for trading perpetual markets on Hyperliquid, covering crypto, stocks, indices, commodities, FX and Pre-IPO exposures, with portfolio tracking, referrals and the invite-only Asia Points program. Trading, matching and settlement are handled by Hyperliquid, HyperCore and HIP-3 markets; Trasia publishes no developer API of its own. Backed by Multicoin Capital.
image: https://trasia.xyz/og-v2.png
layout: provider
modified: '2026-12-24'
name: Trasia
nav: Providers
network: true
overview: 'Trasia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include USDC, S And P 500, Margin, Cryptocurrency, and Perpetual Futures.


  Trasia''s developer surface includes documentation, getting-started guide, support, pricing, and 11 more developer resources.'
plans:
- name: Trasia Plans Pricing
  plan_count: 2
  slug: trasia-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Trasia Rate Limits
  slug: trasia-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 20.6
      score: 18.9
      weight: 0.15
    base: 19.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trasia Domain Security
  slug: trasia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trasia
tags:
- USDC
- S And P 500
- Margin
- Cryptocurrency
- Perpetual Futures
- Trading
- Hyperliquid
- DeFi
- Non-custodial
website: https://trasia.xyz
---
