---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Dunn Creative Services Agentic Access
  operation_count: 6
  slug: dcssquared-com-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: Anonymous remote MCP server over Streamable HTTP exposing portfolio catalog, Lean 4 proof index, GPU benchmark, scope estimator and metered audit triage tools.
  name: Dunn Creative Services MCP Server
  slug: mcp-server
- description: A2A JSON-RPC agent endpoint (A2A 1.0 and 0.3) offering portfolio, Lean 4 proof and scope triage skills, described by the agent card at the well-known path.
  name: Dunn Creative Services A2A Agent
  slug: a2a-agent
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The A2a API from Dunn Creative Services, for a2a.
  name: Dunn Creative Services A2a API
  slug: dcssquared-com-a2a-api
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The Catalog API from Dunn Creative Services, for catalog.
  name: Dunn Creative Services Catalog API
  slug: dcssquared-com-catalog-api
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The Health API from Dunn Creative Services, for health.
  name: Dunn Creative Services Health API
  slug: dcssquared-com-health-api
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The Intake API from Dunn Creative Services, for intake.
  name: Dunn Creative Services Intake API
  slug: dcssquared-com-intake-api
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The Mcp API from Dunn Creative Services, for mcp.
  name: Dunn Creative Services MCP API
  slug: dcssquared-com-mcp-api
- baseURL: https://dcssquared.com
  baseurl_source: declared
  description: The X402 API from Dunn Creative Services, for x402.
  name: Dunn Creative Services X402 API
  slug: dcssquared-com-x402-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/dcssquared-com/agentic-access/dcssquared-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dcssquared-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dcssquared-com/plans/dcssquared-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dcssquared-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dcssquared-com/rules/dcssquared-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dcssquared-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/dcssquared-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dcssquared-com/conventions/dcssquared-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dcssquared-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/dcssquared-com/errors/dcssquared-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dcssquared-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dcssquared-com/conformance/dcssquared-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dcssquared-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dcssquared-com/llms/dcssquared-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dcssquared-com-llms.txt
- group: other
  href: https://artifacts.apis.io/dcssquared-com/a2a/dcssquared-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dcssquared-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dcssquared-com/well-known/dcssquared-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dcssquared-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dcssquared-com/hosts/dcssquared-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dcssquared-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dcssquared-com/vendors/dcssquared-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dcssquared-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dcssquared-com/security/dcssquared-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dcssquared-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dcssquared.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dcssquared.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dcssquared.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/staccDOTsol
created: '2026-12-23'
description: 'Dunn Creative Services (DCS^2, dcssquared.com) is a firewalled B2B systems engineering practice offering custom MoE model quantization, Metal/OpenCL GPU kernels, zero-sorry Lean 4 formal verification audits and deterministic security tooling. It exposes a small machine-callable surface on Cloudflare Workers: a public OpenAPI 3.1 contract for its portfolio catalog, scope intake and a pay-per-call x402 v2 audit triage endpoint, plus an anonymous remote MCP server ("Lean 4 MCP") and an A2A agent endpoint, all advertised through llms.txt and well-known discovery manifests.'
layout: provider
mcp_servers:
- description: Remote MCP server at dcssquared.com over streamable HTTP; 5 tools listed.
  name: Dunn Creative Services MCP Server
  slug: com-dcssquared-audit-triage
modified: '2026-12-23'
name: Dunn Creative Services
nav: Providers
network: true
overview: 'Dunn Creative Services publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Catalog API, Health API, and 5 more. Tagged areas include Company, Systems Engineering, Formal Verification, Lean 4, and GPU.


  The Dunn Creative Services catalog on APIs.io includes 1 Spectral governance ruleset.


  Dunn Creative Services'' developer surface includes documentation and 16 more developer resources.'
plans:
- name: Dunn Creative Services Plans Pricing
  plan_count: 3
  slug: dcssquared-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Dunn Creative Services Rate Limits
  slug: dcssquared-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Dunn Creative Services API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: dcssquared-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 11.0
    discoverability: 81.7
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Dunn Creative Services Domain Security
  slug: dcssquared-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: dcssquared-com-scope-and-triage
  slug: dcssquared-com-scope-and-triage
  url: https://artifacts.apis.io/dcssquared-com/skills/dcssquared-com-scope-and-triage.md
slug: dcssquared-com
tags:
- Company
- Systems Engineering
- Formal Verification
- Lean 4
- GPU
- Machine Learning
- MCP
- A2A
- x402
- Audit
website: https://dcssquared.com/
---
