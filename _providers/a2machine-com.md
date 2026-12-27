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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: A2 Machine Agentic Access
  operation_count: 4
  slug: a2machine-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agent.a2machine.com
  baseurl_source: declared
  description: The Machines API from A2 Machine, for machines.
  name: A2 Machine Machines API
  slug: a2machine-com-machines-api
- baseURL: https://agent.a2machine.com
  baseurl_source: declared
  description: The Rfq API from A2 Machine, for rfq.
  name: A2 Machine Rfq API
  slug: a2machine-com-rfq-api
- baseURL: https://agent.a2machine.com
  baseurl_source: declared
  description: The Sourcing Now API from A2 Machine, for sourcing now.
  name: A2 Machine Sourcing Now API
  slug: a2machine-com-sourcing-now-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/a2machine-com/agentic-access/a2machine-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/a2machine-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/a2machine-com/plans/a2machine-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a2machine-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/a2machine-com/rules/a2machine-com-rules.yml
  title: ''
  type: Spectral
  url: rules/a2machine-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/a2machine-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a2machine-com/conventions/a2machine-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/a2machine-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2machine-com/conventions/a2machine-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2machine-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/a2machine-com/authentication/a2machine-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2machine-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/a2machine-com/errors/a2machine-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2machine-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a2machine-com/conformance/a2machine-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2machine-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a2machine-com/llms/a2machine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2machine-com-llms.txt
- group: other
  href: https://artifacts.apis.io/a2machine-com/a2a/a2machine-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a2machine-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/a2machine-com/mcp/a2machine-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/a2machine-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a2machine-com/mcp/a2machine-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a2machine-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/a2machine-com/hosts/a2machine-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2machine-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/a2machine-com/integrations/a2machine-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/a2machine-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a2machine-com/vendors/a2machine-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2machine-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/a2machine-com/security/a2machine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2machine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2machine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://a2machine.com/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://a2machine.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a2machine.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a2machine.com/terms
- group: operate
  title: ''
  type: Support
  url: https://a2machine.com/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/doggystylexxx/a2machine-a2a
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://a2machine.com/privacy
created: '2026-12-23'
description: A2 Machine is a B2B industrial machinery sourcing service operated by Spartacus Machinery Sp. z o.o. (Gorzów Wielkopolski, Poland) that combines an AI agent network scanning open and off-market channels with human engineering verification. It runs a public multi-protocol stock agent -- A2A v1.0 JSON-RPC, a remote MCP server, an OpenAPI 3.1 REST API and a Poppy 1.0 manifest -- giving deterministic read-only search over the live WeSellMachines.com used-machinery snapshot, active buyer demand, and buyer RFQ intake into human review.
image: https://a2machine.com/assets/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP (Streamable HTTP) server operated by A2 Machine (Spartacus Machinery Sp. z o.o.) exposing deterministic read-only search over the live WeSellMachines.com public used-machinery snapshot plus
  name: A2 Machine MCP server
  slug: a2-machine-mcp-server
modified: '2026-12-23'
name: A2 Machine
nav: Providers
network: true
overview: 'A2 Machine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Machines API, Rfq API, and Sourcing Now API. Tagged areas include Company, Industrial Machinery, Procurement, Sourcing, and A2A.


  The A2 Machine catalog on APIs.io includes 1 Spectral governance ruleset.


  A2 Machine''s developer surface includes authentication, documentation, pricing, support, and 21 more developer resources.'
plans:
- name: A2 Machine Plans Pricing
  plan_count: 3
  slug: a2machine-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: A2 Machine Rate Limits
  slug: a2machine-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: A2 Machine API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: a2machine-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: A2 Machine Authentication
  slug: a2machine-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: A2 Machine Domain Security
  slug: a2machine-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: search-machinery-stock
  slug: a2machine-com-search-machinery-stock
  url: https://artifacts.apis.io/a2machine-com/skills/a2machine-com-search-machinery-stock.md
- name: submit-buyer-rfq
  slug: a2machine-com-submit-buyer-rfq
  url: https://artifacts.apis.io/a2machine-com/skills/a2machine-com-submit-buyer-rfq.md
slug: a2machine-com
tags:
- Company
- Industrial Machinery
- Procurement
- Sourcing
- A2A
- MCP
- Marketplace
- Manufacturing
website: https://a2machine.com/
---
