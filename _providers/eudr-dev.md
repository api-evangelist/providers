---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: eudr.dev Agentic Access
  operation_count: 19
  slug: eudr-dev-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://eudr.dev
  baseurl_source: declared
  description: A2A v1.0 JSON-RPC + task FSM.
  name: eudr.dev A2a API
  slug: eudr-dev-a2a-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Stateless, semantic /v1/* surface for AI agents.
  name: eudr.dev Agent API
  slug: eudr-dev-agent-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Agent-card, OpenAPI, MCP, ai-plugin, tools catalog.
  name: eudr.dev Discovery API
  slug: eudr-dev-discovery-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  description: Engineer-facing /api/* aliases.
  name: eudr.dev Engineer API
  slug: eudr-dev-engineer-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Liveness + readiness probes.
  name: eudr.dev Ops API
  slug: eudr-dev-ops-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  description: The public API from eudr.dev — 1 operation(s) for public.
  name: eudr.dev Public API
  slug: eudr-dev-public-api
- baseURL: https://eudr.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Country tiers + commodity HS prefixes (cacheable).
  name: eudr.dev Reference API
  slug: eudr-dev-reference-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/eudr-dev/capabilities/eudr-dev-capability-edges.yml
  title: eudr.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/eudr-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eudr-dev/agentic-access/eudr-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eudr-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eudr-dev/rules/eudr-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/eudr-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/eudr-dev/json-ld/eudr-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eudr-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/eudr-dev/vocabulary/eudr-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eudr-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eudr-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eudr-dev/data-model/eudr-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eudr-dev-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://eudr.dev/security
- group: auth
  href: https://artifacts.apis.io/eudr-dev/authentication/eudr-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eudr-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eudr-dev/scopes/eudr-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eudr-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/eudr-dev/errors/eudr-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eudr-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eudr-dev/conformance/eudr-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eudr-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eudr-dev/llms/eudr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eudr-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/eudr-dev/a2a/eudr-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eudr-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/eudr-dev/mcp/eudr-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eudr-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eudr-dev/mcp/eudr-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eudr-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eudr-dev/well-known/eudr-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eudr-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/eudr-dev/well-known/eudr-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eudr-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/eudr-dev/hosts/eudr-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eudr-dev-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://eudr.dev/security
- group: auth
  href: https://artifacts.apis.io/eudr-dev/security/eudr-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eudr-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eudr-dev/security/eudr-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eudr-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eudr-dev/security/eudr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eudr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eudr.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://eudr.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://eudr.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://eudr.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://eudr.dev/support
- group: commercial
  title: ''
  type: Pricing
  url: https://eudr.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eudr.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eudr.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vortx-AI
- group: commercial
  href: https://artifacts.apis.io/eudr-dev/terms/eudr-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eudr-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eudr-dev/privacy/eudr-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eudr-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eudr-dev/eligibility/eudr-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eudr-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eudr-dev/ai-preferences/eudr-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eudr-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eudr-dev/data-license/eudr-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eudr-dev-data-license.yml
created: '2026-11-07'
description: eudr.dev provides an AI‑powered platform for due‑diligence under the EU Deforestation Regulation (Regulation (EU) 2023/1115). It lets operators and traders verify forest‑loss status of agricultural plots via satellite evidence, generate Annex II statements, and manage compliance workflows. The service offers free credits, a pricing tier, and tools for assessing commodities, geolocation, and documentation. Operated by Vortx AI Private Limited, it is independent of the European Commission.
image: https://eudr.dev/console/assets/vortx-logo-36.gif
json_schemas:
- name: DDSGenerateBody
  property_count: 5
  slug: eudr-dev-ddsgenerate-body
- name: SignedReceipt
  property_count: 6
  slug: eudr-dev-signed-receipt
- name: SpatialVerifyBody
  property_count: 7
  slug: eudr-dev-spatial-verify-body
- name: SpatialVerifyResponse
  property_count: 17
  slug: eudr-dev-spatial-verify-response
jsonld:
- class_count: 6
  name: Eudr Dev Context
  property_count: 40
  slug: eudr-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at eudr.dev.
  name: eudr.dev MCP Server
  slug: eudr-dev-mcp-yml
modified: '2026-11-07'
name: eudr.dev
nav: Providers
network: true
overview: 'eudr.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including A2a API, Agent API, Discovery API, and 4 more. Tagged areas include EU Deforestation, Compliance, Agriculture, Artificial Intelligence, and Environmental.


  The eudr.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eudr.dev''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 31 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: eudr.dev API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 1
  slug: eudr-dev-rules
scopes:
- name: eudr.dev Scopes
  scope_count: 2
  slug: eudr-dev-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.42
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 14.3
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: eudr.dev Authentication
  slug: eudr-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: eudr.dev Domain Security
  slug: eudr-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: eudr.dev Vulnerability Disclosure
  slug: eudr-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: eudr.dev Trust Center
  slug: eudr-dev-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: spatial-verify
  slug: eudr-dev-spatial-verify
  url: https://artifacts.apis.io/eudr-dev/skills/eudr-dev-spatial-verify.md
slug: eudr-dev
tags:
- EU Deforestation
- Compliance
- Agriculture
- Artificial Intelligence
- Environmental
website: https://eudr.dev/
---
