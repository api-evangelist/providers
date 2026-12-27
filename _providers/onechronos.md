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
api_count: 3
apis:
- description: Order entry and execution for the OneChronos US equities dark ATS over a modern variant of the FIX 4.2 protocol. Standard and Target orders, and Expressive Bids, are submitted electronically via FIX o
  name: OneChronos US Equities ATS (FIX 4.2)
  slug: onechronos-us-equities-ats-fix-42
- description: Order entry for the OneChronos spot foreign exchange Smart Market over the FIX 4.2 protocol variant, applying the same combinatorial-auction matching to global FX.
  name: OneChronos FX Smart Market (FIX 4.2)
  slug: onechronos-fx-smart-market-fix-42
- description: Order entry for the OneChronos UK and EU equities multilateral trading facilities over the FIX 4.2 protocol variant.
  name: OneChronos European Equities MTF (FIX 4.2)
  slug: onechronos-european-equities-mtf-fix-42
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.onechronos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.onechronos.com/documentation/fix/primer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.onechronos.com/documentation/user-manual/us-equities/
- group: docs
  title: ''
  type: APIReference
  url: https://www.onechronos.com/documentation/fix/fix-42/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onechronos.com/documentation/fix/primer/
- group: operate
  title: ''
  type: Support
  url: https://www.onechronos.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.onechronos.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onechronos
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onechronos.com/products/us-equities/fees/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onechronos.com/legal/privacy-policy/
- group: build
  href: https://artifacts.apis.io/onechronos/packages/onechronos-packages.yml
  title: ''
  type: Packages
  url: packages/onechronos-packages.yml
- group: agent
  href: https://artifacts.apis.io/onechronos/well-known/onechronos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onechronos-well-known.yml
- group: design
  href: https://artifacts.apis.io/onechronos/conformance/onechronos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onechronos-conformance.yml
- group: auth
  href: https://artifacts.apis.io/onechronos/security/onechronos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onechronos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onechronos/llms/onechronos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onechronos-llms.txt
- group: other
  href: https://artifacts.apis.io/onechronos/privacy/onechronos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onechronos-privacy-policy.yml
created: '2026-07-17'
description: OneChronos operates AI-powered "Smart Market" alternative trading systems that match institutional orders using Nobel Prize-winning combinatorial auction techniques and mathematical optimization rather than traditional price-time priority matching. Operated by OneChronos Markets LLC, a broker-dealer subsidiary of OCX Group Inc., the venue runs point-in-time periodic auctions roughly ten times per second across US equities (a dark ATS launched in 2022), spot foreign exchange, and UK/EU equities multilateral trading facilities. Subscribers connect and submit orders electronically over a modern variant of the FIX 4.2 protocol, with "expressive bidding" that lets traders encode custom constraints, spreads, pairs, portfolio and hedging strategies into each auction.
image: https://www.onechronos.com/og-image.png
layout: provider
modified: '2026-07-20'
name: OneChronos
nav: Providers
network: true
overview: 'OneChronos is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Trading, and Stocks.


  OneChronos'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 20.6
      score: 11.1
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onechronos/onechronos-2026-08-07T190304.png
security:
- kind: domain-security
  name: OneChronos Domain Security
  slug: onechronos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onechronos
tags:
- Company
- Financial Services
- Capital Markets
- Trading
- Stocks
- Alternative Trading System
- FIX Protocol
- Foreign Exchange
- Institutional Investing
- Market Infrastructure
website: https://www.onechronos.com/
---
