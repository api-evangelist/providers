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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Mortgage Calculator USA Agentic Access
  operation_count: 34
  slug: usmortgagecalc-com-agentic-access
  summary_line: 34 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.usmortgagecalc.com
  baseurl_source: declared
  description: Mortgage calculations. Stateless and idempotent.
  name: Mortgage Calculator USA Calculations API
  slug: usmortgagecalc-com-calculations-api
- baseURL: https://www.usmortgagecalc.com
  baseurl_source: declared
  description: Service metadata.
  name: Mortgage Calculator USA Meta API
  slug: usmortgagecalc-com-meta-api
- baseURL: https://www.usmortgagecalc.com
  baseurl_source: declared
  description: 'Reference data: states, assumptions, publisher.'
  name: Mortgage Calculator USA Reference API
  slug: usmortgagecalc-com-reference-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/usmortgagecalc-com/capabilities/usmortgagecalc-com-capability-edges.yml
  title: Mortgage Calculator USA Business Capability Map
  type: CapabilityMap
  url: capabilities/usmortgagecalc-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usmortgagecalc-com/agentic-access/usmortgagecalc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usmortgagecalc-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usmortgagecalc-com/rules/usmortgagecalc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usmortgagecalc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usmortgagecalc-com/vocabulary/usmortgagecalc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usmortgagecalc-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usmortgagecalc-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/security/usmortgagecalc-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usmortgagecalc-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/usmortgagecalc-com/errors/usmortgagecalc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usmortgagecalc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usmortgagecalc-com/conformance/usmortgagecalc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usmortgagecalc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usmortgagecalc-com/llms/usmortgagecalc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usmortgagecalc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usmortgagecalc-com/a2a/usmortgagecalc-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usmortgagecalc-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/usmortgagecalc-com/mcp/usmortgagecalc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usmortgagecalc-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/well-known/usmortgagecalc-com-usmortgagecalc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usmortgagecalc-com-usmortgagecalc-security.txt
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/well-known/usmortgagecalc-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usmortgagecalc-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usmortgagecalc-com/well-known/usmortgagecalc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usmortgagecalc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usmortgagecalc-com/hosts/usmortgagecalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usmortgagecalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usmortgagecalc-com/vendors/usmortgagecalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usmortgagecalc-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usmortgagecalc.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.usmortgagecalc.com/status
- group: build
  title: ''
  type: SDKs
  url: https://github.com/chetanmane/usmortgagecalc-api/tree/main/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usmortgagecalc.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.usmortgagecalc.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/chetanmane/usmortgagecalc-api/tree/main/docs
- group: company
  title: ''
  type: Blog
  url: https://www.usmortgagecalc.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.usmortgagecalc.com/developers
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/security/usmortgagecalc-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usmortgagecalc-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usmortgagecalc-com/security/usmortgagecalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usmortgagecalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usmortgagecalc.com/
created: '2026-11-27'
description: Mortgage Calculator USA provides a suite of online mortgage calculation tools covering principal, interest, property taxes, insurance, mortgage insurance, and HOA fees across all 50 US states. The platform offers a free REST API and MCP server with OpenAPI documentation, enabling developers to embed accurate payment, tax, and insurance estimations into applications. It also supplies datasets, methodology explanations, and a developer portal with SDKs, examples, and rate‑limit information.
image: https://www.usmortgagecalc.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.usmortgagecalc.com.
  name: Mortgage Calculator USA MCP Server
  slug: usmortgagecalc-com-mcp-yml
modified: '2026-11-27'
name: Mortgage Calculator USA
nav: Providers
network: true
overview: 'Mortgage Calculator USA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calculations API, Meta API, and Reference API. Tagged areas include Company, Mortgage, Calculator, and Finance.


  The Mortgage Calculator USA catalog on APIs.io includes 1 Spectral governance ruleset.


  Mortgage Calculator USA''s developer surface includes documentation, engineering blog, API reference, and 24 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Mortgage Calculator USA API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: usmortgagecalc-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 50.2
    developer_ergonomics: 27.3
    discoverability: 78.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Mortgage Calculator USA Domain Security
  slug: usmortgagecalc-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Mortgage Calculator USA Vulnerability Disclosure
  slug: usmortgagecalc-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: usmortgagecalc-com-calculate-mortgage-with-amortization
  slug: usmortgagecalc-com-calculate-mortgage-with-amortization
  url: https://artifacts.apis.io/usmortgagecalc-com/skills/usmortgagecalc-com-calculate-mortgage-with-amortization.md
slug: usmortgagecalc-com
tags:
- Company
- Mortgage
- Calculator
- Finance
website: https://usmortgagecalc.com/
---
