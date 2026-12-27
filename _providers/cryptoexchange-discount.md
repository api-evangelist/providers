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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Crypto Exchange Discount Agentic Access
  operation_count: 1
  slug: cryptoexchange-discount-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public discovery API for exchange discount lookups.
  name: CryptoExchange Discount API
  slug: cryptoexchange-discount-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/cryptoexchange-discount/agentic-access/cryptoexchange-discount-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptoexchange-discount-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cryptoexchange-discount/rules/cryptoexchange-discount-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptoexchange-discount-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptoexchange-discount/conformance/cryptoexchange-discount-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptoexchange-discount-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cryptoexchange-discount/llms/cryptoexchange-discount-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptoexchange-discount-llms.txt
- group: build
  href: https://artifacts.apis.io/cryptoexchange-discount/mcp/cryptoexchange-discount-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cryptoexchange-discount-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cryptoexchange-discount/mcp/cryptoexchange-discount-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cryptoexchange-discount-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cryptoexchange-discount/well-known/cryptoexchange-discount-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptoexchange-discount-well-known.yml
- group: other
  href: https://artifacts.apis.io/cryptoexchange-discount/hosts/cryptoexchange-discount-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cryptoexchange-discount-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptoexchange-discount/vendors/cryptoexchange-discount-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cryptoexchange-discount-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptoexchange.discount/terms-of-service
- group: start
  title: ''
  type: GettingStarted
  url: https://cryptoexchange.discount/blog/binance-copy-trading
- group: docs
  title: ''
  type: APIReference
  url: https://cryptoexchange.discount/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/cryptoexchange-discount/security/cryptoexchange-discount-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptoexchange-discount-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptoexchange.discount/
- group: docs
  title: ''
  type: Documentation
  url: https://cryptoexchange.discount/guides
- group: company
  title: ''
  type: Blog
  url: https://cryptoexchange.discount/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptoexchange.discount/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cryptoexchange.discount/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Crypto Exchange Discount aggregates the best cryptocurrency exchange promo codes and referral bonuses, offering users up to 20% lifetime fee discounts on major platforms such as Binance, OKX, Kraken, Bybit and more. The site provides curated discount codes, detailed guides, and up-to-date offers for crypto traders seeking savings across multiple exchanges.
image: https://cryptoexchange.discount/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at cryptoexchange.discount.
  name: Crypto Exchange Discount MCP Server
  slug: cryptoexchange-discount-mcp-yml
modified: '2026-11-04'
name: Crypto Exchange Discount
nav: Providers
network: true
overview: 'Crypto Exchange Discount is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Discounts, Exchange, Referrals, and Promotions.


  The Crypto Exchange Discount catalog on APIs.io includes 1 Spectral governance ruleset.


  Crypto Exchange Discount''s developer surface includes getting-started guide, API reference, documentation, engineering blog, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Crypto Exchange Discount API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: cryptoexchange-discount-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 23.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crypto Exchange Discount Domain Security
  slug: cryptoexchange-discount-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cryptoexchange-discount
tags:
- Cryptocurrency
- Discounts
- Exchange
- Referrals
- Promotions
website: https://cryptoexchange.discount/
---
