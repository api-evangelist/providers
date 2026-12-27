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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Metered gateway API providing plain HTTP, A2A JSON-RPC and MCP endpoints.
  name: A2A Paid Gateway API
  slug: a2a-paid-gateway-api
- baseURL: https://a2a.intelliliving.kr
  baseurl_source: declared
  description: Metered gateway in front of the IntelliCore engines. Get a free 25-credit trial key at POST /api/onboard/trial, then call skills over plain HTTP, A2A JSON-RPC or MCP. Paid credits come from prepaid pa
  name: A2A Paid Gateway Api API
  slug: a2a-paid-gateway-api-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/intelliliving-kr/well-known/intelliliving-kr-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intelliliving-kr-www-security.txt
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/rules/intelliliving-kr-rules.yml
  title: ''
  type: Spectral
  url: rules/intelliliving-kr-rules.yml
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/json-ld/intelliliving-kr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intelliliving-kr-context.jsonld
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/vocabulary/intelliliving-kr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intelliliving-kr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intelliliving-kr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/data-model/intelliliving-kr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intelliliving-kr-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.intelliliving.kr/security.html
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/errors/intelliliving-kr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intelliliving-kr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intelliliving-kr/conformance/intelliliving-kr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intelliliving-kr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intelliliving-kr/llms/intelliliving-kr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intelliliving-kr-llms.txt
- group: agent
  href: https://artifacts.apis.io/intelliliving-kr/mcp/intelliliving-kr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intelliliving-kr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/intelliliving-kr/well-known/intelliliving-kr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intelliliving-kr-well-known.yml
- group: other
  href: https://artifacts.apis.io/intelliliving-kr/hosts/intelliliving-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelliliving-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/intelliliving-kr/vendors/intelliliving-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intelliliving-kr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intelliliving.kr/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intelliliving.kr/privacy.html
- group: auth
  href: https://artifacts.apis.io/intelliliving-kr/security/intelliliving-kr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intelliliving-kr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intelliliving-kr/security/intelliliving-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelliliving-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2a.intelliliving.kr
- group: docs
  title: ''
  type: Documentation
  url: https://a2a.intelliliving.kr/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://a2a.intelliliving.kr/openapi.json
- group: other
  title: ''
  type: AgentCard
  url: https://a2a.intelliliving.kr/.well-known/agent-card.json
- group: agent
  title: ''
  type: MCP
  url: https://a2a.intelliliving.kr/mcp.json
created: '2026-12-07'
description: A2A Paid Gateway (IntelliCore) provides a metered, agent‑to‑agent gateway that fronts the IntelliCore AI engines. It offers three access surfaces—plain HTTP, A2A JSON‑RPC, and the Model Context Protocol (MCP)—all secured with a single API key. Users can obtain a free trial key delivering 25 credits for seven days, after which prepaid credit packs are required. The service is designed for developers building AI‑driven applications, with usage billed per skill call and no direct card charges at the gateway level.
json_schemas:
- name: IssuedKey
  property_count: 9
  slug: intelliliving-kr-issued-key
jsonld:
- class_count: 1
  name: Intelliliving Kr Context
  property_count: 9
  slug: intelliliving-kr-context
layout: provider
mcp_servers:
- description: Remote MCP server at a2a.intelliliving.kr.
  name: A2A Paid Gateway (IntelliCore) MCP Server
  slug: intelliliving-kr-mcp-yml
modified: '2026-12-07'
name: A2A Paid Gateway (IntelliCore)
nav: Providers
network: true
overview: 'A2A Paid Gateway (IntelliCore) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including A2A Paid Gateway Api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Gateways, Metered, and Agents.


  The A2A Paid Gateway (IntelliCore) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A2A Paid Gateway (IntelliCore)''s developer surface includes documentation, API reference, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: A2A Paid Gateway (IntelliCore) API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: intelliliving-kr-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 49.7
    developer_ergonomics: 22.6
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intelliliving-kr/intelliliving-kr-2026-12-08T220916.png
security:
- kind: domain-security
  name: A2A Paid Gateway (IntelliCore) Domain Security
  slug: intelliliving-kr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: A2A Paid Gateway (IntelliCore) Vulnerability Disclosure
  slug: intelliliving-kr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: intelliliving-kr
tags:
- Company
- Artificial Intelligence
- Gateways
- Metered
- Agents
website: https://a2a.intelliliving.kr
---
