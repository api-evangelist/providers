---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: CN Evidence Agentic Access
  operation_count: 79
  slug: cnevidence-com-agentic-access
  summary_line: 79 operations · 73 acting
api_count: 1
apis:
- description: Remote MCP endpoint advertised by CN Evidence exposing the same Chinese company data tools; the host root identifies itself as service "CN Evidence MCP" version 2.0.0.
  name: CN Evidence MCP Server
  slug: mcp-server
- baseURL: https://api.cnevidence.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Free API from CN Evidence — 9 operation(s) for free.
  name: CN Evidence Free API
  slug: cnevidence-com-free-api
- baseURL: https://api.cnevidence.com
  baseurl_source: declared
  description: The X402 API from CN Evidence — 70 operation(s) for x402.
  name: CN Evidence X402 API
  slug: cnevidence-com-x402-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/cnevidence-com/capabilities/cnevidence-com-capability-edges.yml
  title: CN Evidence Business Capability Map
  type: CapabilityMap
  url: capabilities/cnevidence-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cnevidence-com/agentic-access/cnevidence-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cnevidence-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cnevidence-com/rate-limits/cnevidence-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnevidence-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnevidence-com/plans/cnevidence-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnevidence-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/rules/cnevidence-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cnevidence-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/cnevidence-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/conventions/cnevidence-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cnevidence-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/conventions/cnevidence-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cnevidence-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/cnevidence-com/sandbox/cnevidence-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cnevidence-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cnevidence-com/authentication/cnevidence-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnevidence-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/lifecycle/cnevidence-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cnevidence-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/errors/cnevidence-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cnevidence-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cnevidence-com/conformance/cnevidence-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cnevidence-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cnevidence-com/overlays/cnevidence-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cnevidence-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cnevidence-com/mcp/cnevidence-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cnevidence-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cnevidence-com/mcp/cnevidence-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnevidence-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cnevidence-com/hosts/cnevidence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnevidence-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cnevidence-com/integrations/cnevidence-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cnevidence-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cnevidence-com/vendors/cnevidence-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnevidence-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cnevidence-com/packages/cnevidence-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cnevidence-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cnevidence-com/packages/cnevidence-com-packages.yml
  title: ''
  type: Packages
  url: packages/cnevidence-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/cnevidence-com/security/cnevidence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnevidence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnevidence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yangchunhong3000.github.io/cn-evidence-public-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://yangchunhong3000.github.io/cn-evidence-public-docs/buyer-guide.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.cnevidence.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://yangchunhong3000.github.io/cn-evidence-public-docs/products.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/yangchunhong3000/cn-evidence-public-docs
created: '2026-11-04'
description: 'CN Evidence (cnevidence.com, 中国企业数据与筛查报告) sells Chinese company data and limited-scope supplier screening reports, paid per call over HTTP x402 v2 in USDC on Base. Its Supplier Information API at api.cnevidence.com publishes an OpenAPI contract and a live tool catalog covering 64 individual company data tools (registration, shareholders, personnel, risk, IP, legal, tax, customs, certificates and more) plus legacy Basic/Full report packages, and it also advertises a remote MCP endpoint at mcp.cnevidence.com/mcp. The provider says plainly that empty results do not prove there is no risk and that it does not guarantee full coverage. Contact: contact@cnevidence.com.'
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cnevidence.com; 71 tools listed.
  name: CN Evidence MCP Server
  slug: cn-evidence
modified: '2026-11-04'
name: CN Evidence
nav: Providers
network: true
overview: 'CN Evidence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Free API, X402 API, and 1 more. Tagged areas include Company, China, Company Data, Due Diligence, and Supplier Screening.


  The CN Evidence catalog on APIs.io includes 1 Spectral governance ruleset.


  CN Evidence''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 22 more developer resources.'
plans:
- name: CN Evidence Plans Pricing
  plan_count: 7
  slug: cnevidence-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: CN Evidence Rate Limits
  slug: cnevidence-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: CN Evidence API Rules
  rule_count: 35
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 5
  slug: cnevidence-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 46.7
    developer_ergonomics: 55.2
    discoverability: 65.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CN Evidence Authentication
  slug: cnevidence-com-authentication
  summary_line: x402-payment · 3 schemes
- kind: domain-security
  name: CN Evidence Domain Security
  slug: cnevidence-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: company-profile-lookup
  slug: cnevidence-com-company-profile-lookup
  url: https://artifacts.apis.io/cnevidence-com/skills/cnevidence-com-company-profile-lookup.md
- name: legacy-supplier-evidence
  slug: cnevidence-com-legacy-supplier-evidence
  url: https://artifacts.apis.io/cnevidence-com/skills/cnevidence-com-legacy-supplier-evidence.md
- name: risk-screening
  slug: cnevidence-com-risk-screening
  url: https://artifacts.apis.io/cnevidence-com/skills/cnevidence-com-risk-screening.md
slug: cnevidence-com
tags:
- Company
- China
- Company Data
- Due Diligence
- Supplier Screening
- KYB
- x402
- Payments
- MCP
- Business Information
website: https://cnevidence.com/
---
