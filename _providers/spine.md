---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: false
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Spine Agentic Access
  operation_count: 3
  slug: spine-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://agents.joinspine.ai
  baseurl_source: declared
  description: The Ask API from Spine, for ask.
  name: Spine Ask API
  slug: spine-ask-api
- baseURL: https://agents.joinspine.ai
  baseurl_source: declared
  description: The Mcp API from Spine, for mcp.
  name: Spine MCP API
  slug: spine-mcp-api
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/spine/integrations/spine-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spine-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/spine/agentic-access/spine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spine-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/spine/plans/spine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spine-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spine/rules/spine-rules.yml
  title: ''
  type: Spectral
  url: rules/spine-rules.yml
- group: design
  href: https://artifacts.apis.io/spine/conventions/spine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spine-conventions.yml
- group: design
  href: https://artifacts.apis.io/spine/conformance/spine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spine-conformance.yml
- group: other
  href: https://artifacts.apis.io/spine/overlays/spine-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spine-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spine/llms/spine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spine-llms.txt
- group: agent
  href: https://artifacts.apis.io/spine/llms/spine-agents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spine-agents-llms.txt
- group: build
  href: https://artifacts.apis.io/spine/mcp/spine-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/spine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spine/mcp/spine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spine-mcp.yml
- group: other
  href: https://artifacts.apis.io/spine/hosts/spine-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spine-hosts.yml
- group: other
  href: https://artifacts.apis.io/spine/vendors/spine-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spine-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.joinspine.ai/platform/onboarding
- group: auth
  href: https://artifacts.apis.io/spine/security/spine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinspine.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.joinspine.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.joinspine.ai/
- group: start
  title: ''
  type: RequestDemo
  url: https://www.joinspine.ai/request-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinspine.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinspine.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinspine/
created: '2026-12-23'
description: Spine (joinspine.ai) is a PEO-replacement platform for startups and growing companies, covering employee benefits, healthcare compliance (ACA, ERISA, COBRA, Form 5500), multi-state payroll tax registration, government notice resolution, payroll runs on existing providers such as Gusto and Rippling, onboarding and offboarding, and employee records and PTO, backed by a 24/7 in-house team plus AI. Spine is a Y Combinator-backed company. It publishes no public API to its HR platform; its only public machine-readable surface is an AI agent Q&A API with an OpenAPI 3.1 contract and MCP endpoint at agents.joinspine.ai.
image: https://www.joinspine.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: 'Remote Streamable HTTP MCP server that answers questions about Spine (joinspine.ai) from the site''s own pages. Server identifies itself as "transact" / "Transact - joinspine.ai" v0.1.0 (a third-party '
  name: Spine MCP Server
  slug: spine-mcp-server
modified: '2026-12-23'
name: Spine
nav: Providers
network: true
overview: 'Spine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ask API and MCP API. Tagged areas include Company, Employee Benefits, PEO, Human Resources, and Compliance.


  The Spine catalog on APIs.io includes 1 Spectral governance ruleset.


  Spine''s developer surface includes getting-started guide, engineering blog, and 20 more developer resources.'
plans:
- name: Spine Plans Pricing
  plan_count: 1
  slug: spine-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Spine Rate Limits
  slug: spine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Spine API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: spine-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spine Authentication
  slug: spine-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Spine Domain Security
  slug: spine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spine
tags:
- Company
- Employee Benefits
- PEO
- Human Resources
- Compliance
- Payroll
- Health Insurance
- Startups
website: https://www.joinspine.ai/
---
