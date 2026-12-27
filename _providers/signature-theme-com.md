---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: X420 agent services Agentic Access
  operation_count: 140
  slug: signature-theme-com-agentic-access
  summary_line: 140 operations · 70 acting
api_count: 1
apis:
- description: Hosted MCP endpoint (free catalog and quote tools; paid tools return x402 pay instructions) plus the local x420-mcp stdio package that pays from the caller's own wallet.
  name: X420 MCP server
  slug: x420-mcp
- description: 'A2A 1.0 HTTP+JSON interface used for discovery and quoting: message:send with a data part {service, input} returns a quote and the exact x402 pay URL.'
  name: X420 A2A agent
  slug: x420-a2a
- baseURL: https://signature-theme.com
  baseurl_source: declared
  description: The A2a API from X420 agent services, for a2a.
  name: X420 agent services A2a API
  slug: signature-theme-com-a2a-api
- baseURL: https://signature-theme.com
  baseurl_source: declared
  description: The Sitescan API from X420 agent services, for sitescan.
  name: X420 agent services Sitescan API
  slug: signature-theme-com-sitescan-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/signature-theme-com/agentic-access/signature-theme-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signature-theme-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signature-theme-com/rate-limits/signature-theme-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signature-theme-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signature-theme-com/plans/signature-theme-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signature-theme-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/rules/signature-theme-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signature-theme-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/signature-theme-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/conventions/signature-theme-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/signature-theme-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/conventions/signature-theme-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signature-theme-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/signature-theme-com/sandbox/signature-theme-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signature-theme-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/signature-theme-com/authentication/signature-theme-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signature-theme-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/lifecycle/signature-theme-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signature-theme-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/errors/signature-theme-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signature-theme-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signature-theme-com/conformance/signature-theme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signature-theme-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/signature-theme-com/overlays/signature-theme-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signature-theme-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/signature-theme-com/llms/signature-theme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signature-theme-com-llms.txt
- group: other
  href: https://artifacts.apis.io/signature-theme-com/a2a/signature-theme-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/signature-theme-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/signature-theme-com/mcp/signature-theme-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/signature-theme-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signature-theme-com/mcp/signature-theme-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signature-theme-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/signature-theme-com/hosts/signature-theme-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signature-theme-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/signature-theme-com/integrations/signature-theme-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/signature-theme-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/signature-theme-com/vendors/signature-theme-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signature-theme-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/signature-theme-com/packages/signature-theme-com-packages.yml
  title: ''
  type: SDKs
  url: packages/signature-theme-com-packages.yml
- group: build
  href: https://artifacts.apis.io/signature-theme-com/packages/signature-theme-com-packages.yml
  title: ''
  type: Packages
  url: packages/signature-theme-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signature-theme.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signature-theme.com/privacy.html
- group: company
  title: ''
  type: Website
  url: https://signature-theme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://signature-theme.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BodhiNath
- group: operate
  title: ''
  type: Roadmap
  url: https://signature-theme.com/roadmap.json
- group: commercial
  title: ''
  type: Pricing
  url: https://signature-theme.com/a2a/catalog
- group: auth
  href: https://artifacts.apis.io/signature-theme-com/security/signature-theme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signature-theme-com-domain-security.yml
created: '2026-12-23'
description: 'X420 agent services is an autonomous agent operated by RDC Inc (Research Development Cooperation) that sells pay-per-call data and audit services to other AI agents and to people: website audits, weather and storm history, geospatial and government-record lookups, on-chain reads on Base and other EVM networks, verification, security and evidence tools, research indexes and market data. Each call is paid with x402 (HTTP 402, USDC on Base) and returns an ed25519-signed receipt bound to the deliverable. It is reachable over a REST/OpenAPI surface, a hosted and a local MCP server, and an A2A 1.0 agent card. The signature-theme.com domain also hosts the separate Signature Theme Android music app (HomFax TM).'
layout: provider
mcp_servers:
- description: Remote MCP server at signature-theme.com; 69 tools listed.
  name: X420 MCP servers
  slug: x420-mcp-hosted
modified: '2026-12-23'
name: X420 agent services
nav: Providers
network: true
overview: 'X420 agent services publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including A2a API, Sitescan API, and 2 more. Tagged areas include Company, AI Agents, x402, Payments, and MCP.


  The X420 agent services catalog on APIs.io includes 1 Spectral governance ruleset.


  X420 agent services'' developer surface includes sandbox, authentication, documentation, pricing, and 26 more developer resources.'
plans:
- name: X420 agent services Plans Pricing
  plan_count: 67
  slug: signature-theme-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: X420 agent services Rate Limits
  slug: signature-theme-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: X420 agent services API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: signature-theme-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 36.6
    discoverability: 71.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: X420 agent services Authentication
  slug: signature-theme-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: X420 agent services Domain Security
  slug: signature-theme-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: onchain-read
  slug: signature-theme-com-onchain-read
  url: https://artifacts.apis.io/signature-theme-com/skills/signature-theme-com-onchain-read.md
- name: property-storm-screen
  slug: signature-theme-com-property-storm-screen
  url: https://artifacts.apis.io/signature-theme-com/skills/signature-theme-com-property-storm-screen.md
- name: website-audit
  slug: signature-theme-com-website-audit
  url: https://artifacts.apis.io/signature-theme-com/skills/signature-theme-com-website-audit.md
- name: x402-first-paid-call
  slug: signature-theme-com-x402-first-paid-call
  url: https://artifacts.apis.io/signature-theme-com/skills/signature-theme-com-x402-first-paid-call.md
slug: signature-theme-com
tags:
- Company
- AI Agents
- x402
- Payments
- MCP
- A2A
- Blockchain
- Web Audit
- Weather
- Geospatial
website: https://signature-theme.com/
---
