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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.wintermute.com/
- group: start
  title: ''
  type: Login
  url: https://node.wintermute.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wintermute.com/insights
- group: auth
  href: https://artifacts.apis.io/wintermute/security/wintermute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wintermute-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wintermute/well-known/wintermute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wintermute-well-known.yml
created: '2026-07-17'
description: Wintermute is a leading global algorithmic trading firm and cryptocurrency market maker providing institutional-grade liquidity across centralized exchanges, decentralized finance (DeFi) protocols, and over-the-counter (OTC) markets. Its offerings span OTC spot trading for hundreds of tokens, options with bespoke structures, forwards, CFDs, programmatic "API liquidity", and a DeFi trading and liquidity-provisioning arm, plus Wintermute Ventures, an early-stage investment vehicle. Access to Wintermute's trading services is institutional and onboarding-gated through the node.wintermute.com portal (authenticated via an Auth0-backed OIDC / OAuth2 identity provider); there is no public self-serve developer API or open OpenAPI at this time. Added to the API Evangelist network as a portfolio company of Lightspeed Venture Partners and Pantera Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wintermute.png
layout: provider
modified: '2026-07-21'
name: Wintermute
nav: Providers
network: true
overview: 'Wintermute is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Market Making, and Liquidity.


  Wintermute''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wintermute/wintermute-2026-09-02T170817.png
security:
- kind: domain-security
  name: Wintermute Domain Security
  slug: wintermute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wintermute
tags:
- Company
- Cryptocurrency
- Trading
- Market Making
- Liquidity
- DeFi
- OTC
- Digital Assets
- Finance
website: https://www.wintermute.com/
---
