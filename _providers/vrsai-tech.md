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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 2
  name: vrsai Agentic Access
  operation_count: 12
  slug: vrsai-tech-agentic-access
  summary_line: 12 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The decision-optimization API from vrsai, for decision-optimization.
  name: vrsai Decision Optimization API
  slug: vrsai-tech-decision-optimization-api
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The invoice-matching API from vrsai, for invoice-matching.
  name: vrsai Invoice Matching API
  slug: vrsai-tech-invoice-matching-api
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The package-security API from vrsai, for package-security.
  name: vrsai Package Security API
  slug: vrsai-tech-package-security-api
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The payout-preflight API from vrsai, for payout-preflight.
  name: vrsai Payout Preflight API
  slug: vrsai-tech-payout-preflight-api
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The sql API from vrsai, for sql.
  name: vrsai Sql API
  slug: vrsai-tech-sql-api
- baseURL: https://api.vrsai.tech
  baseurl_source: declared
  description: The Open API API from vrsai, for open api.
  name: vrsai Open API
  slug: vrsai-tech-open-api-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/vrsai-tech/capabilities/vrsai-tech-capability-edges.yml
  title: vrsai Business Capability Map
  type: CapabilityMap
  url: capabilities/vrsai-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vrsai-tech/agentic-access/vrsai-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vrsai-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vrsai-tech/rules/vrsai-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/vrsai-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/vrsai-tech/json-ld/vrsai-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vrsai-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/vrsai-tech/vocabulary/vrsai-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vrsai-tech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vrsai-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vrsai-tech/data-model/vrsai-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vrsai-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/vrsai-tech/errors/vrsai-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vrsai-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vrsai-tech/conformance/vrsai-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vrsai-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vrsai-tech/llms/vrsai-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vrsai-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/vrsai-tech/mcp/vrsai-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vrsai-tech-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vrsai-tech/well-known/vrsai-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vrsai-tech-security.txt
- group: agent
  href: https://artifacts.apis.io/vrsai-tech/well-known/vrsai-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vrsai-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/vrsai-tech/hosts/vrsai-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vrsai-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/vrsai-tech/vendors/vrsai-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vrsai-tech-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://vrsai.tech/trust
- group: auth
  title: ''
  type: Security
  url: https://vrsai.tech/security
- group: auth
  href: https://artifacts.apis.io/vrsai-tech/security/vrsai-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vrsai-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vrsai-tech/security/vrsai-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vrsai-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vrsai.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://vrsai.tech/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vrsai.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vrsai.tech/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://vrsai.tech/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://vrsai.tech/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vrsai.tech/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vrsai.tech/legal/privacy
created: '2026-11-28'
description: Vrsai provides machine commerce infrastructure enabling autonomous systems to discover, evaluate, pay, execute, and verify capabilities via HTTPS and MCP. Their platform offers durable capability addresses, explicit contracts, and verifiable outcomes, supporting settlement on Solana and USDC. The company focuses on machine‑native APIs, open standards, and transparent commercial evidence for developers and enterprises.
image: https://vrsai.tech/opengraph-image?0ca0742c5c415831
jsonld:
- class_count: 3
  name: Vrsai Tech Context
  property_count: 6
  slug: vrsai-tech-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vrsai.tech.
  name: vrsai MCP Server
  slug: vrsai-tech-mcp-yml
modified: '2026-11-28'
name: vrsai
nav: Providers
network: true
overview: 'vrsai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Decision Optimization API, Invoice Matching API, Package Security API, and 3 more. Tagged areas include Machine Commerce, Infrastructure, Autonomous Systems, and Payments.


  The vrsai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  vrsai''s developer surface includes documentation, API reference, getting-started guide, support, and 23 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: vrsai API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: vrsai-tech-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 43.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: vrsai Domain Security
  slug: vrsai-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: vrsai Vulnerability Disclosure
  slug: vrsai-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getting-started
  slug: vrsai-tech-getting-started
  url: https://artifacts.apis.io/vrsai-tech/skills/vrsai-tech-getting-started.md
slug: vrsai-tech
tags:
- Machine Commerce
- Infrastructure
- Autonomous Systems
- Payments
website: https://vrsai.tech/
---
