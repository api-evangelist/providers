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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/masterpiece/llms/masterpiece-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masterpiece-llms.txt
- group: other
  href: https://artifacts.apis.io/masterpiece/a2a/masterpiece-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/masterpiece-a2a.yml
- group: agent
  href: https://artifacts.apis.io/masterpiece/mcp/masterpiece-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/masterpiece-mcp.yml
- group: agent
  href: https://artifacts.apis.io/masterpiece/well-known/masterpiece-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/masterpiece-well-known.yml
- group: other
  href: https://artifacts.apis.io/masterpiece/hosts/masterpiece-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/masterpiece-hosts.yml
- group: build
  href: https://artifacts.apis.io/masterpiece/integrations/masterpiece-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/masterpiece-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/masterpiece/vendors/masterpiece-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/masterpiece-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.masterpiecelabs.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.masterpiecelabs.xyz/reference/faq
- group: auth
  href: https://artifacts.apis.io/masterpiece/security/masterpiece-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masterpiece-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masterpiecelabs.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.masterpiecelabs.xyz/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.masterpiecelabs.xyz/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://loans.masterpiecelabs.xyz/sign-up
coverage:
  checked: '2026-12-24'
  detail: Masterpiece Labs is an invoice-financing lender; docs.masterpiecelabs.xyz is a Mintlify-hosted borrower guide (how to apply, sign a loan agreement, upload proof of remittance) with no API reference, and api.masterpiecelabs.xyz is a private backend that answers 401 at its root, at /openapi.json, and at /graphql.
  evidence:
  - status: 401
    url: https://api.masterpiecelabs.xyz/
  - status: 401
    url: https://api.masterpiecelabs.xyz/openapi.json
  - status: 401
    url: https://api.masterpiecelabs.xyz/graphql
  - status: 404
    url: https://docs.masterpiecelabs.xyz/openapi.json
  - status: 200
    url: https://docs.masterpiecelabs.xyz/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Masterpiece Labs is a Y Combinator-backed invoice financing company that advances up to seventy percent of an unpaid invoice from a frontier AI lab, giving data vendors cash today and taking repayment from the lab payment once it lands through a bank account Masterpiece Labs controls. The product targets vendors selling training data, evaluation work, and reinforcement learning environments to labs such as OpenAI, Anthropic, and xAI, who typically wait thirty to ninety days to be paid and need working capital to fund contributors and operations in the meantime.
image: https://masterpiecelabs.xyz/assets/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.masterpiecelabs.xyz over streamable HTTP; 3 tools listed.
  name: Masterpiece Labs
  slug: masterpiece-labs
modified: '2026-12-24'
name: Masterpiece Labs
nav: Providers
network: true
overview: 'Masterpiece Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Invoice Financing, Working Capital, and Lending.


  Masterpiece Labs'' developer surface includes API reference, documentation, getting-started guide, signup flow, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Masterpiece Labs Domain Security
  slug: masterpiece-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masterpiece
tags:
- Company
- Finance
- Invoice Financing
- Working Capital
- Lending
- Artificial Intelligence
- Data
- Capital
- Startups
website: https://masterpiecelabs.xyz/
---
