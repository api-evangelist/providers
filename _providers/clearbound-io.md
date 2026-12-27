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
  trial: false
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Clearbound Agentic Access
  operation_count: 3
  slug: clearbound-io-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server at https://clearbound.io/mcp exposing the check_wildfire_compliance tool, which looks up California Zone 0 and AB 38 parcel-level wildfire complian
  name: Clearbound MCP Server
  slug: clearbound-mcp
- baseURL: https://clearbound.io
  baseurl_source: declared
  description: Parcel compliance lookup
  name: Clearbound Check API
  slug: clearbound-io-check-api
- baseURL: https://clearbound.io
  baseurl_source: declared
  description: Model Context Protocol (Streamable HTTP)
  name: Clearbound MCP API
  slug: clearbound-io-mcp-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/clearbound-io/agentic-access/clearbound-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearbound-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clearbound-io/rate-limits/clearbound-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearbound-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearbound-io/plans/clearbound-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearbound-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/rules/clearbound-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clearbound-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/json-ld/clearbound-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearbound-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearbound-io/vocabulary/clearbound-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearbound-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clearbound-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/data-model/clearbound-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearbound-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/conventions/clearbound-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearbound-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/lifecycle/clearbound-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearbound-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/errors/clearbound-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearbound-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/errors/clearbound-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearbound-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearbound-io/conformance/clearbound-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearbound-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearbound-io/llms/clearbound-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearbound-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clearbound-io/mcp/clearbound-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clearbound-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clearbound-io/mcp/clearbound-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clearbound-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/clearbound-io/hosts/clearbound-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clearbound-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clearbound-io/integrations/clearbound-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clearbound-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clearbound-io/vendors/clearbound-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clearbound-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clearbound-io/authentication/clearbound-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearbound-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clearbound-io/security/clearbound-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearbound-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearbound.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clearbound.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clearbound.io/llms-full.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearbound.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://clearbound.io/#pricing
created: '2026-12-24'
description: Clearbound is a California wildfire compliance lookup service. It geocodes a California street address, assessor parcel number or latitude/longitude, intersects it with CAL FIRE Fire Hazard Severity Zone maps, and reports the county, responsibility area (SRA/LRA), hazard zone, whether AB 38 defensible-space disclosure and the Board of Forestry Zone 0 ember-resistant rules likely apply, phased Zone 0 deadlines, and the local AB 38 agency with a verified/pending routing status. It serves real estate agents, escrow/NHD teams, insurance underwriters and AI agents through a free web check, a JSON API and a Streamable HTTP MCP server, with full packet fields unlocked by a Clearbound Pro API key.
image: https://clearbound.io/favicon.svg
json_schemas:
- name: FreeComplianceVerdict
  property_count: 13
  slug: clearbound-io-free-compliance-verdict
- name: FullComplianceVerdict
  property_count: 10
  slug: clearbound-io-full-compliance-verdict
jsonld:
- class_count: 3
  name: Clearbound Io Context
  property_count: 14
  slug: clearbound-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at clearbound.io over streamable HTTP requiring an API key; 1 tool listed.
  name: Clearbound MCP Server
  slug: clearbound-mcp-server
modified: '2026-12-24'
name: Clearbound
nav: Providers
network: true
overview: 'Clearbound publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Check API, MCP API, and 1 more. Tagged areas include Wildfire, Compliance, Real Estate, Insurance, and Geospatial.


  The Clearbound catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearbound''s developer surface includes authentication, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Clearbound Plans Pricing
  plan_count: 3
  slug: clearbound-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Clearbound Rate Limits
  slug: clearbound-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Clearbound API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: clearbound-io-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 16.6
      score: 14.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Insurance
    regime_id: insurance
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clearbound Authentication
  slug: clearbound-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Clearbound Domain Security
  slug: clearbound-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: check-wildfire-compliance
  slug: clearbound-io-check-wildfire-compliance
  url: https://artifacts.apis.io/clearbound-io/skills/clearbound-io-check-wildfire-compliance.md
slug: clearbound-io
tags:
- Wildfire
- Compliance
- Real Estate
- Insurance
- Geospatial
- California
- Property Data
- MCP
website: https://clearbound.io/
---
