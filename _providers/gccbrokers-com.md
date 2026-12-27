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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gccbrokers-com/llms/gccbrokers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gccbrokers-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gccbrokers-com/mcp/gccbrokers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gccbrokers-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gccbrokers-com/well-known/gccbrokers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gccbrokers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gccbrokers-com/hosts/gccbrokers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gccbrokers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gccbrokers-com/vendors/gccbrokers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gccbrokers-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gccbrokers.com/en/legal-documents/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gccbrokers.com/en/legal-documents/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://gccbrokers.com/en/login
- group: auth
  href: https://artifacts.apis.io/gccbrokers-com/security/gccbrokers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gccbrokers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gccbrokers.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gccbrokers.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://gccbrokers.com/openapi.json
  - status: 404
    url: https://api.gccbrokers.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GCC Brokers is an FSC‑licensed Forex and CFD broker established in 2016, operating under a Mauritius licence since 2022 with a representative office in Dubai since 2023. It offers STP trading, does not requote orders, and provides a range of financial instruments for retail and professional traders.
image: https://gccbrokers.com/en/opengraph-image-1syllj?0cb6813fc0f44cec
layout: provider
mcp_servers:
- description: Remote MCP server at gccbrokers.com.
  name: GCC Brokers MCP Server
  slug: gccbrokers-com-mcp-yml
modified: '2026-11-09'
name: GCC Brokers
nav: Providers
network: true
overview: GCC Brokers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Foreign Exchange, CFD, and Brokerage.
random_paper: 25
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.25
      facet: regulatory
      mean: 20.6
      score: 12.3
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gccbrokers-com/gccbrokers-com-2026-12-08T211453.png
security:
- kind: domain-security
  name: GCC Brokers Domain Security
  slug: gccbrokers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gccbrokers-com
tags:
- Company
- Finance
- Foreign Exchange
- CFD
- Brokerage
- Trading
website: https://gccbrokers.com/
---
