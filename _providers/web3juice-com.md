---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Web3Juice provides stablecoin yield data via its public API documented on the website.
  name: Web3Juice API
  slug: web3juice-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/web3juice-com/plans/web3juice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/web3juice-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/web3juice-com/llms/web3juice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/web3juice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/web3juice-com/mcp/web3juice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/web3juice-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/web3juice-com/well-known/web3juice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/web3juice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/web3juice-com/hosts/web3juice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/web3juice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/web3juice-com/vendors/web3juice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/web3juice-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/web3juice-com/security/web3juice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/web3juice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://web3juice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://web3juice.com/guides/defi-apy-history
- group: commercial
  title: ''
  type: Pricing
  url: https://web3juice.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web3juice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web3juice.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://web3juice.com/?view=account
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://web3juice.com/guides/defi-apy-history
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Web3Juice provides a stablecoin yield monitoring platform that aggregates APY and TVL data across DeFi protocols. Users can set free alerts for rate drops or pool size changes, compare yields, and access AI‑agent integrations. The service does not hold funds or require wallet connections, focusing on transparent, data‑driven insights for stablecoin holders and DeFi participants.
image: https://web3juice.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at web3juice.com.
  name: Web3Juice MCP Server
  slug: web3juice-com-mcp-yml
modified: '2026-11-28'
name: Web3Juice
nav: Providers
network: true
overview: 'Web3Juice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Stablecoins, Yield Monitoring, Alerts, and Cryptocurrency.


  Web3Juice''s developer surface includes documentation, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Web3Juice Plans Pricing
  plan_count: 4
  slug: web3juice-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Web3Juice Domain Security
  slug: web3juice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: web3juice-com
tags:
- DeFi
- Stablecoins
- Yield Monitoring
- Alerts
- Cryptocurrency
website: https://web3juice.com/
---
