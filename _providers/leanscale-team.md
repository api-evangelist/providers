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
  dimensions:
    agent_card: false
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
    error_semantics: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LeanScale Agentic Access
  operation_count: 4
  slug: leanscale-team-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://mcp.leanscale.team
  baseurl_source: declared
  description: Key issuance.
  name: LeanScale Access API
  slug: leanscale-team-access-api
- baseURL: https://mcp.leanscale.team
  baseurl_source: declared
  description: Model Context Protocol endpoint (JSON-RPC 2.0 over Streamable HTTP).
  name: LeanScale MCP API
  slug: leanscale-team-mcp-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/leanscale-team/capabilities/leanscale-team-capability-edges.yml
  title: LeanScale Business Capability Map
  type: CapabilityMap
  url: capabilities/leanscale-team-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leanscale-team/agentic-access/leanscale-team-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leanscale-team-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leanscale-team/rules/leanscale-team-rules.yml
  title: ''
  type: Spectral
  url: rules/leanscale-team-rules.yml
- group: design
  href: https://artifacts.apis.io/leanscale-team/json-ld/leanscale-team-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leanscale-team-context.jsonld
- group: design
  href: https://artifacts.apis.io/leanscale-team/vocabulary/leanscale-team-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leanscale-team-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leanscale-team/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leanscale-team/data-model/leanscale-team-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leanscale-team-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.leanscale.team/
- group: auth
  href: https://artifacts.apis.io/leanscale-team/authentication/leanscale-team-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leanscale-team-authentication.yml
- group: design
  href: https://artifacts.apis.io/leanscale-team/errors/leanscale-team-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leanscale-team-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leanscale-team/conformance/leanscale-team-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leanscale-team-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leanscale-team/llms/leanscale-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leanscale-team-llms.txt
- group: agent
  href: https://artifacts.apis.io/leanscale-team/mcp/leanscale-team-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leanscale-team-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leanscale-team/well-known/leanscale-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leanscale-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/leanscale-team/hosts/leanscale-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leanscale-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/leanscale-team/vendors/leanscale-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leanscale-team-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leanscale.team/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leanscale.team/knowledge/topics/pricing-packaging/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.leanscale.team/knowledge/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.leanscale.team/knowledge/playbooks/onboarding-playbook/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leanscale.team/
- group: docs
  title: ''
  type: APIReference
  url: https://www.leanscale.team/llms.txt
- group: auth
  href: https://artifacts.apis.io/leanscale-team/security/leanscale-team-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leanscale-team-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leanscale-team/security/leanscale-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leanscale-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leanscale.team/
created: '2026-11-15'
description: LeanScale is an AI‑native go‑to‑market (GTM) agency that provides embedded RevOps and GTM Ops pods for venture‑backed B2B SaaS companies. Operating on a 90‑day rolling subscription, they embed operators inside CRM systems such as Salesforce and HubSpot to manage lead routing, revenue forecasting, marketing attribution, CPQ, and financial operations. Their services aim to accelerate growth and optimize revenue operations for high‑growth tech firms.
image: https://www.leanscale.team/_site/_astro/og.Clv3atmM.jpg
json_schemas:
- name: AccessRequest
  property_count: 6
  slug: leanscale-team-access-request
- name: AccessResponse
  property_count: 5
  slug: leanscale-team-access-response
- name: JsonRpcRequest
  property_count: 4
  slug: leanscale-team-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: leanscale-team-json-rpc-response
- name: McpServerMetadata
  property_count: 8
  slug: leanscale-team-mcp-server-metadata
jsonld:
- class_count: 8
  name: Leanscale Team Context
  property_count: 36
  slug: leanscale-team-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leanscale.team requiring an API key.
  name: LeanScale MCP Server
  slug: leanscale-team-mcp-yml
modified: '2026-11-15'
name: LeanScale
nav: Providers
network: true
overview: 'LeanScale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Access API and MCP API. Tagged areas include Go-To-Market, Revenue Operations, Software-as-a-Service, AI-native, and Consulting.


  The LeanScale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeanScale''s developer surface includes authentication, pricing, changelog, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: LeanScale API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: leanscale-team-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 44.3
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
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leanscale-team/leanscale-team-2026-12-08T224206.png
security:
- kind: authentication
  name: LeanScale Authentication
  slug: leanscale-team-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LeanScale Domain Security
  slug: leanscale-team-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: LeanScale Trust Center
  slug: leanscale-team-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: leanscale-team-mcp-session
  slug: leanscale-team-mcp-session
  url: https://artifacts.apis.io/leanscale-team/skills/leanscale-team-mcp-session.md
slug: leanscale-team
tags:
- Go-To-Market
- Revenue Operations
- Software-as-a-Service
- AI-native
- Consulting
website: https://leanscale.team/
---
