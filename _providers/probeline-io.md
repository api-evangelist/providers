---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ProbeLine Agentic Access
  operation_count: 10
  slug: probeline-io-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, stateless) exposing the ProbeLine dental reference as tools: implant search and specs, implant identification and compatibility, ICD-10-CM lookup'
  name: ProbeLine MCP Server
  slug: probeline-mcp-server
- baseURL: https://probeline.io
  baseurl_source: declared
  description: The Icd10 API from ProbeLine, for icd10.
  name: ProbeLine Icd10 API
  slug: probeline-io-icd10-api
- baseURL: https://probeline.io
  baseurl_source: declared
  description: The Implants API from ProbeLine, for implants.
  name: ProbeLine Implants API
  slug: probeline-io-implants-api
- baseURL: https://probeline.io
  baseurl_source: declared
  description: The Perio API from ProbeLine, for perio.
  name: ProbeLine Perio API
  slug: probeline-io-perio-api
- baseURL: https://probeline.io
  baseurl_source: declared
  description: The Reference API from ProbeLine, for reference.
  name: ProbeLine Reference API
  slug: probeline-io-reference-api
- baseURL: https://probeline.io
  baseurl_source: declared
  description: The Version API from ProbeLine, for version.
  name: ProbeLine Version API
  slug: probeline-io-version-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/probeline-io/agentic-access/probeline-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/probeline-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/probeline-io/plans/probeline-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/probeline-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/rules/probeline-io-rules.yml
  title: ''
  type: Spectral
  url: rules/probeline-io-rules.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/json-ld/probeline-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/probeline-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/probeline-io/vocabulary/probeline-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/probeline-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/probeline-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/data-model/probeline-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/probeline-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/conventions/probeline-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/probeline-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/probeline-io/authentication/probeline-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/probeline-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/lifecycle/probeline-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/probeline-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/errors/probeline-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/probeline-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/probeline-io/conformance/probeline-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/probeline-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/probeline-io/overlays/probeline-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/probeline-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/probeline-io/llms/probeline-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probeline-io-llms.txt
- group: build
  href: https://artifacts.apis.io/probeline-io/mcp/probeline-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/probeline-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/probeline-io/mcp/probeline-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/probeline-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/probeline-io/hosts/probeline-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/probeline-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://probeline.io/
- group: docs
  title: ''
  type: Documentation
  url: https://probeline.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://probeline.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://probeline.io/info
- group: auth
  href: https://artifacts.apis.io/probeline-io/security/probeline-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probeline-io-domain-security.yml
created: '2026-12-25'
description: ProbeLine is a pay-per-call dental reference API built for AI agents. It provides periodontal diagnosis from a de-identified six-point chart (2017 AAP/EFP stage, extent and grade), Lang & Tonetti periodontal risk assessment, ICD-10-CM lookup for periodontal and implant conditions, peri-implant status under the 2017 World Workshop case definitions, and a sourced dental implant database covering connections, platforms, abutment screw torque, identification and component compatibility. Calls are paid in USDC on Base via x402, with no account or API key, over REST and a remote MCP server.
image: https://probeline.io/icon.png
json_schemas:
- name: DiagnoseRequest
  property_count: 7
  slug: probeline-io-diagnose-request
jsonld:
- class_count: 1
  name: Probeline Io Context
  property_count: 7
  slug: probeline-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at probeline.io over streamable HTTP; 9 tools listed.
  name: ProbeLine MCP server
  slug: probeline
modified: '2026-12-25'
name: ProbeLine
nav: Providers
network: true
overview: 'ProbeLine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Icd10 API, Implants API, Perio API, and 3 more. Tagged areas include Company, Dental, Healthcare, Clinical Decision Support, and ICD-10-CM.


  The ProbeLine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProbeLine''s developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: ProbeLine Plans Pricing
  plan_count: 9
  slug: probeline-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: ProbeLine Rate Limits
  slug: probeline-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ProbeLine API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: probeline-io-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProbeLine Authentication
  slug: probeline-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ProbeLine Domain Security
  slug: probeline-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: probeline-io-implant-component-compatibility
  slug: probeline-io-implant-component-compatibility
  url: https://artifacts.apis.io/probeline-io/skills/probeline-io-implant-component-compatibility.md
- name: probeline-io-peri-implant-workup
  slug: probeline-io-peri-implant-workup
  url: https://artifacts.apis.io/probeline-io/skills/probeline-io-peri-implant-workup.md
- name: probeline-io-periodontal-risk-and-coding
  slug: probeline-io-periodontal-risk-and-coding
  url: https://artifacts.apis.io/probeline-io/skills/probeline-io-periodontal-risk-and-coding.md
slug: probeline-io
tags:
- Company
- Dental
- Healthcare
- Clinical Decision Support
- ICD-10-CM
- x402
- MCP
- Agent-Native
- Medical Devices
website: https://probeline.io/
---
