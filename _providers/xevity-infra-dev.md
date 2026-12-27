---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote stateless Streamable HTTP MCP server (protocol 2026-07-28) exposing the company_intelligence_dossier tool, which validates one public company URL and returns the Stripe-hosted paid-execution ga
  name: XEVITY Company Intelligence MCP
  slug: company-intelligence-mcp
- description: Universal Commerce Protocol (2026-08-25) binding of the Company Intelligence Dossier over MCP, described by a provider-published OpenRPC document and JSON Schemas; reaches the same EUR 49 Stripe check
  name: XEVITY Company Intelligence UCP MCP Service
  slug: company-intelligence-ucp
- description: A2A 1.0 HTTP+JSON task endpoint for the XEVITY Company Intelligence Agent, advertised by its agent card, delegating to the EUR 49 paid-execution gate.
  name: XEVITY Company Intelligence Agent (A2A)
  slug: company-intelligence-a2a
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/xevity-infra-dev/plans/xevity-infra-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xevity-infra-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xevity-infra-dev/conventions/xevity-infra-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xevity-infra-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xevity-infra-dev/authentication/xevity-infra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xevity-infra-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/xevity-infra-dev/conformance/xevity-infra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xevity-infra-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xevity-infra-dev/llms/xevity-infra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xevity-infra-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/xevity-infra-dev/a2a/xevity-infra-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xevity-infra-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xevity-infra-dev/mcp/xevity-infra-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xevity-infra-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xevity-infra-dev/well-known/xevity-infra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xevity-infra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/xevity-infra-dev/hosts/xevity-infra-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xevity-infra-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/xevity-infra-dev/integrations/xevity-infra-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xevity-infra-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xevity-infra-dev/vendors/xevity-infra-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xevity-infra-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xevity-infra-dev/security/xevity-infra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xevity-infra-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xevity-infra.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://xevity-infra.dev/company-dossier/
- group: commercial
  title: ''
  type: Pricing
  url: https://xevity-infra.dev/company-dossier/
created: '2026-12-24'
description: 'XEVITY sells an evidence-bound public-web Company Intelligence Dossier: given one public company website URL, it scans the reachable public pages and emails a source-linked dossier (business and contact signals, positioning keywords, evidence score, decision brief and explicit limitations) for a one-time EUR 49 fee via Stripe-hosted checkout. The service is agent-native: it publishes the XEVITY Company Intelligence Agent as an A2A 1.0 agent card, a remote stateless Streamable HTTP MCP server, a UCP 2026-08-25 business profile with an OpenRPC-described MCP binding, an llms.txt and a capability manifest. Discovery and schema inspection are free and unauthenticated; analysis starts only after provider-verified payment.'
json_schemas:
- name: XEVITY Company Intelligence Dossier
  property_count: 2
  slug: xevity-infra-dev-company-intelligence-dossier-request
- name: XEVITY Company Intelligence Dossier payment-gate response
  property_count: 8
  slug: xevity-infra-dev-company-intelligence-dossier-response
- name: UCP capability negotiation error
  property_count: 2
  slug: xevity-infra-dev-ucp-error
layout: provider
mcp_servers:
- description: Remote MCP server at xevity-infra.dev over streamable HTTP; 1 tool listed.
  name: XEVITY Company Intelligence MCP
  slug: xevity-company-intelligence-mcp
modified: '2026-12-24'
name: XEVITY
nav: Providers
network: true
overview: 'XEVITY is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Company Intelligence, Competitive Intelligence, Market Research, and MCP.


  XEVITY''s developer surface includes authentication, documentation, pricing, and 12 more developer resources.'
plans:
- name: XEVITY Plans Pricing
  plan_count: 1
  slug: xevity-infra-dev-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: XEVITY Rate Limits
  slug: xevity-infra-dev-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 22.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.0
    catalog_earned_first_party: 8.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: XEVITY Authentication
  slug: xevity-infra-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: XEVITY Domain Security
  slug: xevity-infra-dev-domain-security
  summary_line: TLSv1.3
slug: xevity-infra-dev
tags:
- Company
- Company Intelligence
- Competitive Intelligence
- Market Research
- MCP
- A2A
- Agents
- Sales Intelligence
website: https://xevity-infra.dev/
---
