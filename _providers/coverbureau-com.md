---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (JSON-RPC 2.0 over HTTP POST) that reads US ACORD 25 Certificates of Insurance, judges them against caller-supplied requirements and returns Ed25519-signed verdicts. Tools are extrac
  name: CoverBureau MCP Server
  slug: coverbureau-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/coverbureau-com/plans/coverbureau-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coverbureau-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coverbureau-com/conventions/coverbureau-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coverbureau-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coverbureau-com/authentication/coverbureau-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coverbureau-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/coverbureau-com/conformance/coverbureau-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coverbureau-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coverbureau-com/llms/coverbureau-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coverbureau-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coverbureau-com/mcp/coverbureau-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coverbureau-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/coverbureau-com/hosts/coverbureau-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coverbureau-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coverbureau-com/vendors/coverbureau-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coverbureau-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coverbureau-com/security/coverbureau-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverbureau-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coverbureau.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coverbureau.com/llms.txt
created: '2026-11-04'
description: 'CoverBureau is a pay-per-call compliance checking service for US Certificates of Insurance (ACORD 25), built for AI agents. It runs as a remote MCP server at https://coverbureau.com/mcp (JSON-RPC 2.0 over HTTP) that reads a certificate, judges it against caller-supplied requirements, and returns a cryptographically signed verdict verifiable against its published JWKS signing key. Tools include extract_coi ($0.02/call), validate_coi and check_carrier. There is no signup or API key: unpaid calls return HTTP 402 with an x402 payment challenge settled in USDC on Base mainnet. It checks what a certificate says, not whether it is genuine, and does not make or advise on insurance rates.'
image: https://coverbureau.com/coverbureau-og.png
json_schemas:
- name: check_carrier inputSchema
  property_count: 4
  slug: coverbureau-com-check-carrier-input
- name: extract_coi inputSchema
  property_count: 2
  slug: coverbureau-com-extract-coi-input
- name: validate_coi inputSchema
  property_count: 3
  slug: coverbureau-com-validate-coi-input
layout: provider
mcp_servers:
- description: Official remote MCP server (JSON-RPC 2.0 over HTTP POST) from CoverBureau that reads US ACORD 25 Certificates of Insurance, judges them against caller-supplied requirements, and returns Ed25519-signed
  name: CoverBureau MCP Server
  slug: coverbureau-mcp-server
modified: '2026-11-04'
name: CoverBureau
nav: Providers
network: true
overview: 'CoverBureau is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Certificates of Insurance, Compliance, and MCP.


  CoverBureau''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: CoverBureau Plans Pricing
  plan_count: 3
  slug: coverbureau-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: CoverBureau Rate Limits
  slug: coverbureau-com-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 16.6
      score: 9.2
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 58.0
    catalog_earned_first_party: 12.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoverBureau Authentication
  slug: coverbureau-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoverBureau Domain Security
  slug: coverbureau-com-domain-security
  summary_line: TLSv1.3
slug: coverbureau-com
tags:
- Company
- Insurance
- Certificates of Insurance
- Compliance
- MCP
- AI Agents
- x402
- Payments
website: https://coverbureau.com/
---
