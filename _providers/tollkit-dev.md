---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 1
  name: Tollkit Agentic Access
  operation_count: 51
  slug: tollkit-dev-agentic-access
  summary_line: 51 operations · 40 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://attest.tollkit.dev
  baseurl_source: declared
  description: The Attestation API from Tollkit — 3 operation(s) for attestation.
  name: Tollkit Attestation API
  slug: tollkit-dev-attestation-api
- baseURL: https://extract.tollkit.dev
  baseurl_source: declared
  description: The Extraction API from Tollkit — 3 operation(s) for extraction.
  name: Tollkit Extraction API
  slug: tollkit-dev-extraction-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Finance API from Tollkit — 3 operation(s) for finance.
  name: Tollkit Finance API
  slug: tollkit-dev-finance-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Maps API from Tollkit — 1 operation(s) for maps.
  name: Tollkit Maps API
  slug: tollkit-dev-maps-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Market data API from Tollkit — 3 operation(s) for market data.
  name: Tollkit Market data API
  slug: tollkit-dev-market-data-api
- baseURL: https://extract.tollkit.dev
  baseurl_source: declared
  description: The Meta API from Tollkit — 1 operation(s) for meta.
  name: Tollkit Meta API
  slug: tollkit-dev-meta-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Network API from Tollkit — 1 operation(s) for network.
  name: Tollkit Network API
  slug: tollkit-dev-network-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Public data API from Tollkit — 2 operation(s) for public data.
  name: Tollkit Public data API
  slug: tollkit-dev-public-data-api
- baseURL: https://web.tollkit.dev
  baseurl_source: declared
  description: The Text API from Tollkit — 1 operation(s) for text.
  name: Tollkit Text API
  slug: tollkit-dev-text-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Travel API from Tollkit — 1 operation(s) for travel.
  name: Tollkit Travel API
  slug: tollkit-dev-travel-api
- baseURL: https://data.tollkit.dev
  baseurl_source: declared
  description: The Weather API from Tollkit — 1 operation(s) for weather.
  name: Tollkit Weather API
  slug: tollkit-dev-weather-api
- baseURL: https://web.tollkit.dev
  baseurl_source: declared
  description: The Web API from Tollkit — 7 operation(s) for web.
  name: Tollkit Web API
  slug: tollkit-dev-web-api
- baseURL: https://extract.tollkit.dev
  baseurl_source: declared
  description: The Weigh Station API from Tollkit — 4 operation(s) for weigh station.
  name: Tollkit Weigh Station API
  slug: tollkit-dev-weigh-station-api
- baseURL: https://chain.tollkit.dev
  baseurl_source: declared
  description: The On Chain API from Tollkit — 12 operation(s) for on chain.
  name: Tollkit On Chain API
  slug: tollkit-dev-on-chain-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/tollkit-dev/capabilities/tollkit-dev-capability-edges.yml
  title: Tollkit Business Capability Map
  type: CapabilityMap
  url: capabilities/tollkit-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tollkit-dev/agentic-access/tollkit-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tollkit-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tollkit-dev/rules/tollkit-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tollkit-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tollkit-dev/vocabulary/tollkit-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tollkit-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tollkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tollkit-dev/errors/tollkit-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tollkit-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tollkit-dev/conformance/tollkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tollkit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tollkit-dev/llms/tollkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tollkit-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tollkit-dev/mcp/tollkit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tollkit-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/tollkit-dev/hosts/tollkit-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tollkit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tollkit-dev/vendors/tollkit-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tollkit-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tollkit.dev/
- group: auth
  href: https://artifacts.apis.io/tollkit-dev/security/tollkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tollkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tollkit.dev/
created: '2026-11-26'
description: Tollkit provides a self‑custody crypto wallet that lets AI agents, bots, and autopilot tools trade on Base, Ethereum and Solana networks. Users set per‑trade, daily and total spend caps, and approve each AI‑driven action. The platform offers paid AI‑accessible tools (e.g., web page reading, screenshot, market data) priced per call in USDC, with no account or API key required. It emphasizes security, user‑controlled keys, and transparent pricing.
image: https://tollkit.dev/wallet/img/autopilot.webp?v=1113
layout: provider
mcp_servers:
- description: Remote MCP server at api.tollkit.dev.
  name: Tollkit MCP Server
  slug: tollkit-dev-mcp-yml
modified: '2026-11-26'
name: Tollkit
nav: Providers
network: true
overview: 'Tollkit publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Attestation API, Extraction API, Finance API, and 11 more. Tagged areas include Artificial Intelligence, Cryptocurrency, Wallets, Automation, and Payments.


  The Tollkit catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Tollkit API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: tollkit-dev-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 19.5
      score: 4.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 51.8
    developer_ergonomics: 1.7
    discoverability: 80.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tollkit Domain Security
  slug: tollkit-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: tollkit-dev-attest-page
  slug: tollkit-dev-attest-page
  url: https://artifacts.apis.io/tollkit-dev/skills/tollkit-dev-attest-page.md
- name: tollkit-dev-wallet-overview
  slug: tollkit-dev-wallet-overview
  url: https://artifacts.apis.io/tollkit-dev/skills/tollkit-dev-wallet-overview.md
slug: tollkit-dev
tags:
- Artificial Intelligence
- Cryptocurrency
- Wallets
- Automation
- Payments
website: https://tollkit.dev/
---
