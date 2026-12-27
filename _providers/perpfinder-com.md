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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PerpFinder Agentic Access
  operation_count: 26
  slug: perpfinder-com-agentic-access
  summary_line: 26 operations
api_count: 1
apis:
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: 'Execution cost: fee, half-spread and price impact, live and stored.'
  name: PerpFinder Costs API
  slug: perpfinder-com-costs-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: Protocol fees and the builder fees that trading apps add.
  name: PerpFinder Fees API
  slug: perpfinder-com-fees-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: Funding rates, stored funding history, forecast accuracy and the spot-perp premium.
  name: PerpFinder Funding API
  slug: perpfinder-com-funding-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: Liquidation totals and the stored hourly liquidation history.
  name: PerpFinder Liquidations API
  slug: perpfinder-com-liquidations-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: Market enrichment, RWA markets and market sentiment.
  name: PerpFinder Meta API
  slug: perpfinder-com-meta-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: EU MiCA authorization register of tracked venues.
  name: PerpFinder Mi CA API
  slug: perpfinder-com-mica-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: BTC and ETH options and implied volatility.
  name: PerpFinder Options API
  slug: perpfinder-com-options-api
- baseURL: https://perpfinder.com
  baseurl_source: declared
  description: Perpetual volume, open interest, volume quality and venue history.
  name: PerpFinder Volume API
  slug: perpfinder-com-volume-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/perpfinder-com/capabilities/perpfinder-com-capability-edges.yml
  title: PerpFinder Business Capability Map
  type: CapabilityMap
  url: capabilities/perpfinder-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perpfinder-com/agentic-access/perpfinder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perpfinder-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perpfinder-com/rules/perpfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/perpfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/perpfinder-com/vocabulary/perpfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perpfinder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perpfinder-com/errors/perpfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perpfinder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perpfinder-com/conformance/perpfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perpfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perpfinder-com/llms/perpfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perpfinder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/perpfinder-com/llms/perfpinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perfpinder-com-llms.txt
- group: build
  href: https://artifacts.apis.io/perpfinder-com/mcp/perfpinder-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/perfpinder-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/perpfinder-com/mcp/perpfinder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perpfinder-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/perpfinder-com/hosts/perpfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perpfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/perpfinder-com/vendors/perpfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perpfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perpfinder.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://perpfinder.com/status
- group: auth
  title: ''
  type: Security
  url: https://perpfinder.com/best-perp-dex/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perpfinder.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://perpfinder.com/team/data
- group: docs
  title: ''
  type: APIReference
  url: https://perpfinder.com/docs/api
- group: auth
  href: https://artifacts.apis.io/perpfinder-com/security/perpfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perpfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perpfinder.com/
created: '2026-11-20'
description: PerpFinder (perpfinder.com) compares perpetual futures exchanges. It publishes measured order‑book costs, volume, open interest and funding rates for 100+ centralized and decentralized venues, providing research reports and guides for traders and analysts.
image: https://perpfinder.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at perpfinder.com.
  name: PerpFinder MCP Server
  slug: perpfinder-com-mcp-yml
modified: '2026-11-20'
name: PerpFinder
nav: Providers
network: true
overview: 'PerpFinder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Costs API, Fees API, Funding API, and 5 more. Tagged areas include Cryptocurrency, Derivatives, Perpetual Futures, Market Data, and Research.


  The PerpFinder catalog on APIs.io includes 1 Spectral governance ruleset.


  PerpFinder''s developer surface includes API reference and 19 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PerpFinder API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: perpfinder-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 36.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 7.0
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PerpFinder Domain Security
  slug: perpfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: perpfinder-com
tags:
- Cryptocurrency
- Derivatives
- Perpetual Futures
- Market Data
- Research
website: https://perpfinder.com/
---
