---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Aquant Agentic Access
  operation_count: 13
  slug: aquant-agentic-access
  summary_line: 13 operations · 10 acting
api_count: 2
apis:
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Agent Data API from Aquant — 1 operation(s) for agent data.
  name: Aquant Agent Data API
  phrasing_intents:
  - id: agent_data
    intent: Find agents and their proficiency scores for an observation
    question: Which agents have the highest proficiency scores for a given observation name?
  phrasing_ops: 1
  slug: aquant-agent-data-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Asset Location API from Aquant — 1 operation(s) for asset location.
  name: Aquant Asset Location API
  phrasing_intents:
  - id: asset_location
    intent: Get an asset's location
    question: Where is a given asset right now?
  phrasing_ops: 1
  slug: aquant-asset-location-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Health API from Aquant — 3 operation(s) for health.
  name: Aquant Health API
  phrasing_intents:
  - id: health_check
    intent: Check the service is up
    question: Is the service up and responding?
  - id: liveness_health_live_get
    intent: Check the process is running
    question: Is the process running, regardless of whether it accepts traffic?
  - id: readiness_health_ready_get
    intent: Check readiness before accepting traffic
    question: Is the database and Redis up before the service accepts traffic?
  phrasing_ops: 3
  slug: aquant-health-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Next Symptom API from Aquant — 1 operation(s) for next symptom.
  name: Aquant Next Symptom API
  phrasing_intents:
  - id: next_symptom
    intent: Predict the next symptom for an asset
    question: What symptom is most likely to happen next on an asset?
  phrasing_ops: 1
  slug: aquant-next-symptom-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Observation Existence API from Aquant — 1 operation(s) for observation existence.
  name: Aquant Observation Existence API
  phrasing_intents:
  - id: observation_existence
    intent: Check whether an observation exists
    question: Has a particular observation already been loaded into the data?
  phrasing_ops: 1
  slug: aquant-observation-existence-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Part Catalog Lookup API from Aquant — 1 operation(s) for part catalog lookup.
  name: Aquant Part Catalog Lookup API
  phrasing_intents:
  - id: part_catalog_lookup
    intent: Look up a triage product in the part catalog
    question: What part information is in the catalog for a triage product ID?
  phrasing_ops: 1
  slug: aquant-part-catalog-lookup-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Part Info API from Aquant — 1 operation(s) for part info.
  name: Aquant Part Info API
  phrasing_intents:
  - id: part_info
    intent: Look up detailed part information
    question: How do I get detailed specs for a part from its catalog data?
  phrasing_ops: 1
  slug: aquant-part-info-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Part Sources API from Aquant — 1 operation(s) for part sources.
  name: Aquant Part Sources API
  phrasing_intents:
  - id: part_sources
    intent: Find sources for a part catalog question
    question: Which sources back a question about a part catalog?
  phrasing_ops: 1
  slug: aquant-part-sources-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Preventive Maintenance Check List API from Aquant — 1 operation(s) for preventive maintenance check list.
  name: Aquant Preventive Maintenance Check List API
  phrasing_intents:
  - id: preventive_maintenance_check_list
    intent: Generate a preventive maintenance check list
    question: Can I get a preventive maintenance checklist for a model or asset?
  phrasing_ops: 1
  slug: aquant-preventive-maintenance-check-list-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Summary Report API from Aquant — 1 operation(s) for summary report.
  name: Aquant Summary Report API
  phrasing_intents:
  - id: summary_report
    intent: Summarize a chat history
    question: Can I get a short summary of a long chat conversation?
  phrasing_ops: 1
  slug: aquant-summary-report-api
- baseURL: https://mcp.aquant.ai
  baseurl_source: declared
  description: The Technician Proximity API from Aquant — 1 operation(s) for technician proximity.
  name: Aquant Technician Proximity API
  phrasing_intents:
  - id: technician_proximity
    intent: Find technicians near an asset location
    question: Which technicians are closest to an asset location?
  phrasing_ops: 1
  slug: aquant-technician-proximity-api
arazzos:
- description: Confirm a symptom, predict the next symptom, then look up, detail and source the part.
  name: Diagnose an asset and source the right replacement part
  slug: aquant-diagnose-and-source-part
- description: Resolve an asset location, pull technician proficiency, then rank technicians by proximity.
  name: Locate an asset and rank the nearest qualified technician
  slug: aquant-dispatch-nearest-technician
- description: Health-check the service, generate the PM checklist for an asset, then produce the summary report.
  name: Run a preventive-maintenance visit and file the summary
  slug: aquant-preventive-maintenance-visit
artifact_total: 28
collections:
- collection_type: open
  name: Aquant MCP Server
  slug: open-aquant-mcp-server
- collection_type: open
  name: FastAPI
  slug: open-aquant-voiceai-api
common:
- group: other
  href: https://artifacts.apis.io/aquant/capabilities/aquant-capability-edges.yml
  title: Aquant Business Capability Map
  type: CapabilityMap
  url: capabilities/aquant-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/aquant/rules/aquant-rules.yml
  title: ''
  type: Spectral
  url: rules/aquant-rules.yml
- group: design
  href: https://artifacts.apis.io/aquant/json-ld/aquant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aquant-context.jsonld
- group: design
  href: https://artifacts.apis.io/aquant/vocabulary/aquant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aquant-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/aquant/hosts/aquant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquant-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquant/vendors/aquant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquant-vendors.yml
- group: other
  href: https://artifacts.apis.io/aquant/overlays/aquant-voiceai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aquant-voiceai-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/aquant/security/aquant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aquant-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.aquant.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aquant.ai/platform
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.aquant.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.npmjs.com/package/@aquantinc/acp-web-sdk#quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.aquant.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.aquant.ai/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AquantIO
- group: start
  title: ''
  type: Login
  url: https://login.aquant.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/687529371c5de2d8428c0a4d/688ce744542f10274811b354_Terms%20of%20Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aquant.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.aquant.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://security.aquant.ai/
- group: agent
  href: https://artifacts.apis.io/aquant/mcp/aquant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aquant-mcp.yml
- group: build
  href: https://artifacts.apis.io/aquant/mcp/aquant-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aquant-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/aquant/packages/aquant-packages.yml
  title: ''
  type: Packages
  url: packages/aquant-packages.yml
- group: build
  href: https://artifacts.apis.io/aquant/packages/aquant-packages.yml
  title: ''
  type: SDKs
  url: packages/aquant-packages.yml
- group: agent
  href: https://artifacts.apis.io/aquant/llms/aquant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aquant-llms.txt
- group: agent
  href: https://artifacts.apis.io/aquant/well-known/aquant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aquant-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aquant/authentication/aquant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aquant-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aquant/scopes/aquant-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aquant-scopes.yml
- group: design
  href: https://artifacts.apis.io/aquant/conventions/aquant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aquant-conventions.yml
- group: design
  href: https://artifacts.apis.io/aquant/errors/aquant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aquant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aquant/lifecycle/aquant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aquant-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.aquant.ai/company/whats-new
- group: operate
  href: https://artifacts.apis.io/aquant/changelog/aquant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aquant-changelog.yml
- group: design
  href: https://artifacts.apis.io/aquant/conformance/aquant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aquant-conformance.yml
- group: design
  href: https://artifacts.apis.io/aquant/data-model/aquant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aquant-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aquant/agentic-access/aquant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aquant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aquant/security/aquant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquant-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aquant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aquant/arazzo/_index.yml
  title: Aquant Arazzo workflows
  type: Arazzo
  url: arazzo/_index.yml
- group: design
  href: https://artifacts.apis.io/aquant/arazzo/aquant-diagnose-and-source-part.yml
  title: Diagnose an asset and source the right replacement part
  type: Arazzo
  url: arazzo/aquant-diagnose-and-source-part.yml
- group: design
  href: https://artifacts.apis.io/aquant/arazzo/aquant-dispatch-nearest-technician.yml
  title: Locate an asset and rank the nearest qualified technician
  type: Arazzo
  url: arazzo/aquant-dispatch-nearest-technician.yml
- group: design
  href: https://artifacts.apis.io/aquant/arazzo/aquant-preventive-maintenance-visit.yml
  title: Run a preventive-maintenance visit and file the summary
  type: Arazzo
  url: arazzo/aquant-preventive-maintenance-visit.yml
- group: other
  href: https://artifacts.apis.io/aquant/overlays/aquant-mcp-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aquant-mcp-server-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/aquant/json-schema/aquant-mcp-server-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/aquant-mcp-server-schemas.json
- group: build
  href: https://artifacts.apis.io/aquant/examples/aquant-mcp-server-examples.yml
  title: ''
  type: Examples
  url: examples/aquant-mcp-server-examples.yml
- group: commercial
  href: https://artifacts.apis.io/aquant/terms/aquant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aquant/privacy/aquant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aquant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aquant/eligibility/aquant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aquant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aquant/data-license/aquant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aquant-data-license.yml
created: '2026-07-31'
description: 'Aquant is an agentic AI platform built for organizations that manufacture, sell, and service complex equipment. It turns a company''s own service content — manuals, service histories, parts and warranty data, case notes — and the tacit expertise in its technicians'' heads into role-specific AI agents for field technicians, call centers, customer self-service, and service leaders. The platform ships a library of prebuilt agents (Troubleshooting, Knowledge, Parts, IoT, Voice AI, Vision AI, Preventive Maintenance) plus an Agent Studio for building custom agents, and delivers them across web, mobile, voice, offline, and API channels into CRM, FSM, and support-portal workflows. Aquant exposes two public machine-readable surfaces: an MCP server at mcp.aquant.ai that publishes eleven service-intelligence tools over both JSON-RPC Streamable HTTP and REST, and the Aquant Conversation Platform (ACP) voice/chat API at voiceai-api.aquant.ai fronted by a first-party browser SDK.'
image: https://cdn.prod.website-files.com/687529371c5de2d8428c0a4d/6877cd3487c351b4d9032d3b_logo-aquant-light.svg
json_schemas:
- name: Aquant Mcp Server Schemas
  property_count: 0
  slug: aquant-mcp-server-schemas
jsonld:
- class_count: 37
  name: Aquant Context
  property_count: 62
  slug: aquant-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aquant.ai over HTTP; 11 tools listed.
  name: Aquant MCP Server (Authenticated)
  slug: aquant-mcp-server-authenticated
modified: '2026-07-31'
name: Aquant
nav: Providers
network: true
overview: 'Aquant publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent Data API, Asset Location API, Health API, and 8 more. Tagged areas include Company, Artificial Intelligence, Agents, Field Service Management, and Service Management.


  The Aquant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aquant''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 42 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Aquant API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: aquant-rules
scopes:
- name: Aquant Scopes
  scope_count: 7
  slug: aquant-scopes
  summary_line: 7 scopes · authorizationCode/implicit/deviceCode/password/refreshToken
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 12.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 39
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 19.7
    contract_quality: 62.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aquant/aquant-2026-08-07T161534.png
security:
- kind: authentication
  name: Aquant Authentication
  slug: aquant-authentication
  summary_line: apiKey/http/openIdConnect · 4 schemes
- kind: domain-security
  name: Aquant Domain Security
  slug: aquant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aquant Trust Center
  slug: aquant-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: aquant-diagnose-and-source-part
  slug: aquant-diagnose-and-source-part
  url: https://artifacts.apis.io/aquant/skills/aquant-diagnose-and-source-part.md
- name: aquant-dispatch-nearest-technician
  slug: aquant-dispatch-nearest-technician
  url: https://artifacts.apis.io/aquant/skills/aquant-dispatch-nearest-technician.md
- name: aquant-preventive-maintenance-visit
  slug: aquant-preventive-maintenance-visit
  url: https://artifacts.apis.io/aquant/skills/aquant-preventive-maintenance-visit.md
slug: aquant
tags:
- Company
- Artificial Intelligence
- Agents
- Field Service Management
- Service Management
- Manufacturing
- Medical Devices
- Industrial Equipment
- Knowledge Management
- Voice AI
- MCP
- Predictive Maintenance
website: https://www.aquant.ai/
---
