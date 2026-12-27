---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: EXSPEEDITE Agentic Access
  operation_count: 34
  slug: exspeedite-com-agentic-access
  summary_line: 34 operations · 3 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP Model Context Protocol server (com.exspeedite/freight-tools) exposing deterministic, read-only freight tools: FMCSA carrier lookup, X12 EDI decoding, fuel surcharge, detention, '
  name: EXSPEEDITE Freight & TMS Intelligence MCP Server
  slug: exspeedite-freight-mcp-server
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The A2a API from EXSPEEDITE, for a2a.
  name: EXSPEEDITE A2a API
  slug: exspeedite-com-a2a-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Agent Tools.json API from EXSPEEDITE, for agent tools.json.
  name: EXSPEEDITE Agent Tools.json API
  slug: exspeedite-com-agent-tools-json-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Agentic Discovery API from EXSPEEDITE, for agentic discovery.
  name: EXSPEEDITE Agentic Discovery API
  slug: exspeedite-com-agentic-discovery-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Ask API from EXSPEEDITE, for ask.
  name: EXSPEEDITE Ask API
  slug: exspeedite-com-ask-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Carrier Lookup API from EXSPEEDITE, for carrier lookup.
  name: EXSPEEDITE Carrier Lookup API
  slug: exspeedite-com-carrier-lookup-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Data API from EXSPEEDITE, for data.
  name: EXSPEEDITE Data API
  slug: exspeedite-com-data-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Entity Profile.json API from EXSPEEDITE, for entity profile.json.
  name: EXSPEEDITE Entity Profile.json API
  slug: exspeedite-com-entity-profile-json-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Knowledge Graph.jsonld API from EXSPEEDITE, for knowledge graph.jsonld.
  name: EXSPEEDITE Knowledge Graph.jsonld API
  slug: exspeedite-com-knowledge-graph-jsonld-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Llms API from EXSPEEDITE, for llms.
  name: EXSPEEDITE Llms API
  slug: exspeedite-com-llms-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Lookup Carrier API from EXSPEEDITE, for lookup carrier.
  name: EXSPEEDITE Lookup Carrier API
  slug: exspeedite-com-lookup-carrier-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Mcp API from EXSPEEDITE, for mcp.
  name: EXSPEEDITE MCP API
  slug: exspeedite-com-mcp-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The Open Freight AI Datasets API from EXSPEEDITE, for open freight ai datasets.
  name: EXSPEEDITE Open Freight AI Datasets API
  slug: exspeedite-com-open-freight-ai-datasets-api
- baseURL: https://exspeedite.com
  baseurl_source: declared
  description: The .well Known API from EXSPEEDITE, for .well known.
  name: EXSPEEDITE .well Known API
  slug: exspeedite-com-well-known-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/exspeedite-com/agentic-access/exspeedite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exspeedite-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/rules/exspeedite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exspeedite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/json-ld/exspeedite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exspeedite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/exspeedite-com/vocabulary/exspeedite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exspeedite-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exspeedite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/data-model/exspeedite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exspeedite-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/components/exspeedite-com-components.yml
  title: ''
  type: Components
  url: components/exspeedite-com-components.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/conventions/exspeedite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exspeedite-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://exspeedite.com/status
- group: design
  href: https://artifacts.apis.io/exspeedite-com/lifecycle/exspeedite-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exspeedite-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/errors/exspeedite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exspeedite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exspeedite-com/conformance/exspeedite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exspeedite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exspeedite-com/llms/exspeedite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exspeedite-com-llms.txt
- group: other
  href: https://artifacts.apis.io/exspeedite-com/a2a/exspeedite-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exspeedite-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/exspeedite-com/mcp/exspeedite-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/exspeedite-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exspeedite-com/mcp/exspeedite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exspeedite-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exspeedite-com/well-known/exspeedite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exspeedite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exspeedite-com/hosts/exspeedite-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exspeedite-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/exspeedite-com/integrations/exspeedite-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exspeedite-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exspeedite-com/vendors/exspeedite-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exspeedite-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/exspeedite-com/packages/exspeedite-com-packages.yml
  title: ''
  type: SDKs
  url: packages/exspeedite-com-packages.yml
- group: build
  href: https://artifacts.apis.io/exspeedite-com/packages/exspeedite-com-packages.yml
  title: ''
  type: Packages
  url: packages/exspeedite-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://exspeedite.com/
- group: auth
  href: https://artifacts.apis.io/exspeedite-com/security/exspeedite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exspeedite-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://exspeedite.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://exspeedite.com/transportation-api-library
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stjmelliott
- group: build
  title: ''
  type: Postman
  url: https://exspeedite.com/data/exspeedite-freight-postman-collection.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exspeedite.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exspeedite.com/terms
- group: company
  title: ''
  type: Blog
  url: https://exspeedite.com/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://exspeedite.com/demo
- group: build
  title: ''
  type: Integrations
  url: https://exspeedite.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://exspeedite.com/contact
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://exspeedite.com/security
created: '2026-12-23'
description: 'EXSPEEDITE TMS is freight transportation management software from Exspeedite LLC (a Strong Tower Consulting, LLC company founded by Scott Elliott in Minnesota in 2008) for motor carriers, freight brokers, intermodal drayage operators and private fleets, covering dispatch, rating, CheckPoint app-less GPS tracking, the Pipeline shipper portal, native ANSI X12 EDI, settlements and billing with QuickBooks and Sage Intacct sync. It publishes a keyless, read-only public surface: an OpenAPI 3.1 contract, a remote Streamable HTTP MCP server, an A2A agent card, Agent Skills, FMCSA carrier lookup and CC-BY-4.0 freight datasets.'
image: https://exspeedite.com/assets/img/og/og-dispatch.jpg
json_schemas:
- name: CarrierOnboardingFraudRiskArgs
  property_count: 11
  slug: exspeedite-com-carrier-onboarding-fraud-risk-args
- name: FreightMarginDetentionAuditArgs
  property_count: 12
  slug: exspeedite-com-freight-margin-detention-audit-args
- name: ScaleTicketUnitRatingArgs
  property_count: 10
  slug: exspeedite-com-scale-ticket-unit-rating-args
- name: TmsVoiceTierPolicyArgs
  property_count: 9
  slug: exspeedite-com-tms-voice-tier-policy-args
jsonld:
- class_count: 4
  name: Exspeedite Com Context
  property_count: 42
  slug: exspeedite-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at exspeedite.com; 24 tools listed.
  name: EXSPEEDITE MCP Server
  slug: com-exspeedite-freight-tools
modified: '2026-12-23'
name: EXSPEEDITE
nav: Providers
network: true
overview: 'EXSPEEDITE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including A2a API, Agent Tools.json API, Agentic Discovery API, and 11 more. Tagged areas include Company, Transportation Management System, Freight, Logistics, and Trucking.


  The EXSPEEDITE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EXSPEEDITE''s developer surface includes documentation, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: EXSPEEDITE Plans Pricing
  plan_count: 0
  slug: exspeedite-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: EXSPEEDITE Rate Limits
  slug: exspeedite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: EXSPEEDITE API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: exspeedite-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 66.5
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: EXSPEEDITE Domain Security
  slug: exspeedite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: carrier-fraud-shield-compliance
  slug: exspeedite-com-carrier-fraud-shield-compliance
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-carrier-fraud-shield-compliance.md
- name: exspeedite-tms-evaluator
  slug: exspeedite-com-exspeedite-tms-evaluator
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-exspeedite-tms-evaluator.md
- name: freight-edi-x12-and-margin-audit
  slug: exspeedite-com-freight-edi-x12-and-margin-audit
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-freight-edi-x12-and-margin-audit.md
- name: freight-scale-ticket-unit-rating
  slug: exspeedite-com-freight-scale-ticket-unit-rating
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-freight-scale-ticket-unit-rating.md
- name: intermodal-drayage-lfd-street-turn
  slug: exspeedite-com-intermodal-drayage-lfd-street-turn
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-intermodal-drayage-lfd-street-turn.md
- name: reefer-cold-chain-and-spot-quote-ai
  slug: exspeedite-com-reefer-cold-chain-and-spot-quote-ai
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-reefer-cold-chain-and-spot-quote-ai.md
- name: tms-voice-os-governance-audit
  slug: exspeedite-com-tms-voice-os-governance-audit
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-tms-voice-os-governance-audit.md
- name: us-canada-cross-border-ifta-fx
  slug: exspeedite-com-us-canada-cross-border-ifta-fx
  url: https://artifacts.apis.io/exspeedite-com/skills/exspeedite-com-us-canada-cross-border-ifta-fx.md
slug: exspeedite-com
tags:
- Company
- Transportation Management System
- Freight
- Logistics
- Trucking
- EDI
- MCP
- A2A
- Open Data
website: https://exspeedite.com/
---
