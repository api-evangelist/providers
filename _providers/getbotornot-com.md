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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://getbotornot.com
  baseurl_source: declared
  description: Read‑only public data API providing bot listings, scam watchlist, and Hyperliquid vault leaderboard.
  name: BotOrNot Data API
  slug: botornot-data-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/getbotornot-com/changelog/getbotornot-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getbotornot-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/getbotornot-com/conformance/getbotornot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getbotornot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getbotornot-com/llms/getbotornot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbotornot-com-llms.txt
- group: build
  href: https://artifacts.apis.io/getbotornot-com/mcp/getbotornot-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getbotornot-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getbotornot-com/mcp/getbotornot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getbotornot-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getbotornot-com/well-known/getbotornot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbotornot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbotornot-com/hosts/getbotornot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbotornot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbotornot-com/vendors/getbotornot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbotornot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getbotornot-com/security/getbotornot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbotornot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbotornot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getbotornot.com/methodology/
- group: docs
  title: ''
  type: APIReference
  url: https://getbotornot.com/api/index.json
- group: agent
  title: ''
  type: llms
  url: https://getbotornot.com/llms.txt
created: '2026-11-09'
description: BotOrNot provides a free service to check cryptocurrency trading bots against official scam records, documented bots, pricing, exchanges, and incidents. It aggregates data from 652 scam records and 110 documented bots, offering due‑diligence tools, a bot directory, and alerts to help users avoid fraudulent trading bots. The platform also offers a public API for developers and AI agents to access bot data.
image: https://getbotornot.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at getbotornot.com.
  name: BotOrNot MCP Server
  slug: getbotornot-com-mcp-yml
modified: '2026-11-09'
name: BotOrNot
nav: Providers
network: true
overview: 'BotOrNot is listed with 1 API on the [APIs.io](https://apis.io/) network: Data API. Tagged areas include Cryptocurrency, Bot, Due Diligence, and Scam Detection.


  BotOrNot''s developer surface includes changelog, documentation, API reference, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 21.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getbotornot-com/getbotornot-com-2026-12-08T212005.png
security:
- kind: domain-security
  name: BotOrNot Domain Security
  slug: getbotornot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getbotornot-com
tags:
- Cryptocurrency
- Bot
- Due Diligence
- Scam Detection
website: https://getbotornot.com/
---
