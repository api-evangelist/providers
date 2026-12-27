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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GasNow Agentic Access
  operation_count: 4
  slug: gasnow-tools-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Live crypto fee data from GasNow, including gas prices, Bitcoin fees, and exchange costs.
  name: GasNow API
  slug: gasnow-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/j0n777/gasnow/security/policy
- group: agent
  href: https://artifacts.apis.io/gasnow-tools/agentic-access/gasnow-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gasnow-tools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gasnow-tools/rules/gasnow-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/gasnow-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/gasnow-tools/conformance/gasnow-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gasnow-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gasnow-tools/llms/gasnow-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gasnow-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/gasnow-tools/mcp/gasnow-tools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gasnow-tools-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gasnow-tools/well-known/gasnow-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gasnow-tools-security.txt
- group: agent
  href: https://artifacts.apis.io/gasnow-tools/well-known/gasnow-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gasnow-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/gasnow-tools/hosts/gasnow-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gasnow-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/gasnow-tools/vendors/gasnow-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gasnow-tools-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gasnow.tools/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://gasnow.tools/news/page/2.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gasnow.tools</code
- group: docs
  title: ''
  type: APIReference
  url: https://gasnow.tools/llms.txt
- group: auth
  href: https://artifacts.apis.io/gasnow-tools/security/gasnow-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gasnow-tools-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gasnow-tools/security/gasnow-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gasnow-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gasnow.tools/
created: '2026-11-09'
description: GasNow is an independent cryptocurrency analytics platform offering a real‑time gas fee tracker for Ethereum and Bitcoin, alongside market data such as Fear & Greed Index, market cap, derivatives, trending tokens and crypto news. The service updates every few minutes, providing free access to live fee data, price charts, and a dashboard for developers and traders. It is actively maintained and hosted at gasnow.tools, with open APIs for data retrieval.
image: https://gasnow.tools/images/og-gasnow.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gasnow.tools.
  name: GasNow MCP Server
  slug: gasnow-tools-mcp-yml
modified: '2026-11-09'
name: GasNow
nav: Providers
network: true
overview: 'GasNow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Analytics, Gas Fees, Dashboards, and Real-Time.


  The GasNow catalog on APIs.io includes 1 Spectral governance ruleset.


  GasNow''s developer surface includes API reference and 16 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: GasNow API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: gasnow-tools-rules
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 86.7
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gasnow-tools/gasnow-tools-2026-12-08T211427.png
security:
- kind: domain-security
  name: GasNow Domain Security
  slug: gasnow-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GasNow Vulnerability Disclosure
  slug: gasnow-tools-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gasnow-tools
tags:
- Cryptocurrency
- Analytics
- Gas Fees
- Dashboards
- Real-Time
- Free
website: https://gasnow.tools/
---
