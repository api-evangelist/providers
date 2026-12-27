---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/propxchain-com/authentication/propxchain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propxchain-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/propxchain-com/llms/propxchain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propxchain-com-llms.txt
- group: other
  href: https://artifacts.apis.io/propxchain-com/a2a/propxchain-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/propxchain-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/propxchain-com/mcp/propxchain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propxchain-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propxchain-com/well-known/propxchain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propxchain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propxchain-com/hosts/propxchain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propxchain-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://propxchain.com/support
- group: start
  title: ''
  type: SignUp
  url: https://propxchain.com/register
- group: company
  title: ''
  type: Newsroom
  url: https://propxchain.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://propxchain.com/agent
- group: auth
  href: https://artifacts.apis.io/propxchain-com/security/propxchain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propxchain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propxchain.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://propxchain.com/pricing
- group: company
  title: ''
  type: About
  url: https://propxchain.com/about
- group: agent
  title: ''
  type: llms
  url: https://propxchain.com/llms.txt
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://propxchain.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PropXchain provides an online platform for buying and selling residential property in the United Kingdom. It offers free access to sellers, buyers, conveyancers, solicitors and estate agents, coordinating transaction steps, title checks, searches and AML/KYC via the Internet Computer blockchain, while charging only for third‑party items such as searches and ID checks.
image: https://propxchain.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.propxchain.com requiring OAuth.
  name: PropXchain MCP Server
  slug: propxchain-com-mcp-yml
modified: '2026-11-22'
name: PropXchain
nav: Providers
network: true
overview: 'PropXchain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Conveyancing, Real Estate, Property Transactions, and Blockchain.


  PropXchain''s developer surface includes authentication, support, signup flow, getting-started guide, pricing, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PropXchain Authentication
  slug: propxchain-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PropXchain Domain Security
  slug: propxchain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: propxchain-com
tags:
- Conveyancing
- Real Estate
- Property Transactions
- Blockchain
website: https://propxchain.com/
---
