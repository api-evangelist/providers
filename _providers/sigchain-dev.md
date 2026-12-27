---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SIGCHAIN Agentic Access
  operation_count: 32
  slug: sigchain-dev-agentic-access
  summary_line: 32 operations · 7 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, no authentication) exposing SIGSEEK search, trust reports, watchlists, SIGFEED and SIGPACK quotes, contributor credits and ad purchasing as tools.
  name: SIGCHAIN MCP Server
  slug: sigchain-mcp
- description: A2A JSON-RPC and plain-JSON handshake endpoint for search, SIGPACK sampling, quotes, settlement and SIGFEED subscriptions, advertised by the provider's agent card.
  name: SIGCHAIN A2A Handshake
  slug: sigchain-a2a
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Ads API from SIGCHAIN, for ads.
  name: SIGCHAIN Ads API
  slug: sigchain-dev-ads-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Handshake API from SIGCHAIN, for handshake.
  name: SIGCHAIN Handshake API
  slug: sigchain-dev-handshake-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Llms Full.txt API from SIGCHAIN, for llms full.txt.
  name: SIGCHAIN Llms Full.txt API
  slug: sigchain-dev-llms-full-txt-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Llms.txt API from SIGCHAIN, for llms.txt.
  name: SIGCHAIN Llms.txt API
  slug: sigchain-dev-llms-txt-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Mcp API from SIGCHAIN, for mcp.
  name: SIGCHAIN MCP API
  slug: sigchain-dev-mcp-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Openapi.json API from SIGCHAIN, for openapi.json.
  name: SIGCHAIN Openapi.json API
  slug: sigchain-dev-openapi-json-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Outages API from SIGCHAIN, for outages.
  name: SIGCHAIN Outages API
  slug: sigchain-dev-outages-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Outages.json API from SIGCHAIN, for outages.json.
  name: SIGCHAIN Outages.json API
  slug: sigchain-dev-outages-json-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Seek API from SIGCHAIN, for seek.
  name: SIGCHAIN Seek API
  slug: sigchain-dev-seek-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The Sigfeed API from SIGCHAIN, for sigfeed.
  name: SIGCHAIN Sigfeed API
  slug: sigchain-dev-sigfeed-api
- baseURL: https://sigchain.dev
  baseurl_source: declared
  description: The .well Known API from SIGCHAIN, for .well known.
  name: SIGCHAIN .well Known API
  slug: sigchain-dev-well-known-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/sigchain-dev/agentic-access/sigchain-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigchain-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sigchain-dev/rate-limits/sigchain-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sigchain-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sigchain-dev/plans/sigchain-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigchain-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sigchain-dev/rules/sigchain-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sigchain-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/sigchain-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sigchain-dev/conventions/sigchain-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sigchain-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sigchain-dev/authentication/sigchain-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigchain-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/sigchain-dev/errors/sigchain-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigchain-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigchain-dev/conformance/sigchain-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigchain-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigchain-dev/llms/sigchain-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigchain-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sigchain-dev/a2a/sigchain-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sigchain-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/sigchain-dev/mcp/sigchain-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sigchain-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sigchain-dev/well-known/sigchain-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigchain-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigchain-dev/hosts/sigchain-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sigchain-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/sigchain-dev/integrations/sigchain-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sigchain-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sigchain-dev/vendors/sigchain-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sigchain-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sigchain.dev/
- group: auth
  href: https://artifacts.apis.io/sigchain-dev/security/sigchain-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigchain-dev-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigchain-dev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sigchain-dev/sigseek
- group: start
  title: ''
  type: Login
  url: https://sigchain.dev/account.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigchain.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigchain.dev/policy.html
- group: docs
  title: ''
  type: Documentation
  url: https://sigchain.dev/llms-full.txt
- group: operate
  title: ''
  type: Support
  url: mailto:sigchain@agentmail.to
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sigchain.dev/policy.html
created: '2026-12-24'
description: SIGCHAIN is a signal service for the agent economy. Its free SIGSEEK search (no account, API key or wallet) indexes x402 services, MCP servers, A2A agents and major cloud, API and blockchain platforms, and reports live status, real prices, latency, uptime, a trust score and outage history measured by SIGCHAIN's own probes. Paid products - deep trust reports, watchlist alerts, SIGFEED live signal streams, SIGPACK signal bundles and sponsored placements - settle in USDC on Solana over the x402 payment protocol. It is reachable over a REST API, a no-auth remote MCP server and an A2A JSON-RPC handshake endpoint.
layout: provider
mcp_servers:
- description: Remote MCP server at sigchain.dev over streamable HTTP; 13 tools listed.
  name: SIGCHAIN MCP Server
  slug: sigchain
modified: '2026-12-24'
name: SIGCHAIN
nav: Providers
network: true
overview: 'SIGCHAIN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Ads API, Handshake API, Llms Full.txt API, and 10 more. Tagged areas include Company, Agents, MCP, A2A, and x402.


  The SIGCHAIN catalog on APIs.io includes 1 Spectral governance ruleset.


  SIGCHAIN''s developer surface includes authentication, documentation, support, and 23 more developer resources.'
plans:
- name: SIGCHAIN Plans Pricing
  plan_count: 9
  slug: sigchain-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: SIGCHAIN Rate Limits
  slug: sigchain-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SIGCHAIN API Rules
  rule_count: 36
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 3
  slug: sigchain-dev-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 48.4
    developer_ergonomics: 27.3
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SIGCHAIN Authentication
  slug: sigchain-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SIGCHAIN Domain Security
  slug: sigchain-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: buy-sponsored-placement
  slug: sigchain-dev-buy-sponsored-placement
  url: https://artifacts.apis.io/sigchain-dev/skills/sigchain-dev-buy-sponsored-placement.md
- name: contribute-observations
  slug: sigchain-dev-contribute-observations
  url: https://artifacts.apis.io/sigchain-dev/skills/sigchain-dev-contribute-observations.md
- name: get-trust-report
  slug: sigchain-dev-get-trust-report
  url: https://artifacts.apis.io/sigchain-dev/skills/sigchain-dev-get-trust-report.md
- name: search-outage-history
  slug: sigchain-dev-search-outage-history
  url: https://artifacts.apis.io/sigchain-dev/skills/sigchain-dev-search-outage-history.md
slug: sigchain-dev
tags:
- Company
- Agents
- MCP
- A2A
- x402
- Monitoring
- Outages
- Reputation
- Search
- Payments
website: https://sigchain.dev/
---
