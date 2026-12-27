---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Raptor Maps Agentic Access
  operation_count: 101
  slug: raptor-maps-agentic-access
  summary_line: 101 operations · 25 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.raptormaps.com/v2
  baseurl_source: declared
  description: The Anomalies API from Raptor Maps, for anomalies.
  name: Raptor Maps Anomalies API
  slug: raptor-maps-anomalies-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Control Centers API from Raptor Maps, for control centers.
  name: Raptor Maps Control Centers API
  slug: raptor-maps-control-centers-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Cyber Assets API from Raptor Maps, for cyber assets.
  name: Raptor Maps Cyber Assets API
  slug: raptor-maps-cyber-assets-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Cyber Systems API from Raptor Maps, for cyber systems.
  name: Raptor Maps Cyber Systems API
  slug: raptor-maps-cyber-systems-api
- baseURL: https://api.raptormaps.com/v2
  baseurl_source: declared
  description: The Data Upload API from Raptor Maps, for data upload.
  name: Raptor Maps Data Upload API
  slug: raptor-maps-data-upload-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Facilities API from Raptor Maps, for facilities.
  name: Raptor Maps Facilities API
  slug: raptor-maps-facilities-api
- baseURL: https://api.raptormaps.com/v2
  baseurl_source: declared
  description: The File Exports API from Raptor Maps, for file exports.
  name: Raptor Maps File Exports API
  slug: raptor-maps-file-exports-api
- baseURL: https://app-legacy.raptormaps.com
  baseurl_source: declared
  description: The Ingestor API from Raptor Maps, for ingestor.
  name: Raptor Maps Ingestor API
  slug: raptor-maps-ingestor-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: Inspection level resources
  name: Raptor Maps Inspections API
  slug: raptor-maps-inspections-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Oauth API from Raptor Maps, for oauth.
  name: Raptor Maps OAuth API
  slug: raptor-maps-oauth-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Physical Areas API from Raptor Maps, for physical areas.
  name: Raptor Maps Physical Areas API
  slug: raptor-maps-physical-areas-api
- baseURL: https://app-legacy.raptormaps.com
  baseurl_source: declared
  description: The Solar Farms API from Raptor Maps, for solar farms.
  name: Raptor Maps Solar Farms API
  slug: raptor-maps-solar-farms-api
- baseURL: https://app-legacy.raptormaps.com
  baseurl_source: declared
  description: The Solar Inspections API from Raptor Maps, for solar inspections.
  name: Raptor Maps Solar Inspections API
  slug: raptor-maps-solar-inspections-api
- baseURL: https://app-legacy.raptormaps.com
  baseurl_source: declared
  description: The Upload Session API from Raptor Maps, for upload session.
  name: Raptor Maps Upload Session API
  slug: raptor-maps-upload-session-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Work Order Tasks API from Raptor Maps, for work order tasks.
  name: Raptor Maps Work Order Tasks API
  slug: raptor-maps-work-order-tasks-api
- baseURL: https://api.raptormaps.com
  baseurl_source: declared
  description: The Work Orders API from Raptor Maps, for work orders.
  name: Raptor Maps Work Orders API
  slug: raptor-maps-work-orders-api
artifact_total: 42
common:
- group: build
  href: https://artifacts.apis.io/raptor-maps/mcp/raptor-maps-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/raptor-maps-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/raptor-maps/mcp/raptor-maps-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raptor-maps-mcp.yml
- group: agent
  href: https://artifacts.apis.io/raptor-maps/agentic-access/raptor-maps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raptor-maps-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/rules/raptor-maps-rules.yml
  title: ''
  type: Spectral
  url: rules/raptor-maps-rules.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/json-ld/raptor-maps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raptor-maps-context.jsonld
- group: design
  href: https://artifacts.apis.io/raptor-maps/vocabulary/raptor-maps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raptor-maps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/raptor-maps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/data-model/raptor-maps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raptor-maps-data-model.yml
- group: operate
  href: https://artifacts.apis.io/raptor-maps/changelog/raptor-maps-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/raptor-maps-changelog.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/conventions/raptor-maps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/raptor-maps-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://raptormaps.com/security
- group: auth
  href: https://artifacts.apis.io/raptor-maps/security/raptor-maps-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raptor-maps-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/raptor-maps/lifecycle/raptor-maps-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/raptor-maps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/lifecycle/raptor-maps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/raptor-maps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/errors/raptor-maps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raptor-maps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raptor-maps/conformance/raptor-maps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raptor-maps-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raptor-maps/llms/raptor-maps-raptor-comply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raptor-maps-raptor-comply-llms.txt
- group: agent
  href: https://artifacts.apis.io/raptor-maps/llms/raptor-maps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raptor-maps-llms.txt
- group: other
  href: https://artifacts.apis.io/raptor-maps/a2a/raptor-maps-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/raptor-maps-a2a.yml
- group: agent
  href: https://artifacts.apis.io/raptor-maps/well-known/raptor-maps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raptor-maps-well-known.yml
- group: other
  href: https://artifacts.apis.io/raptor-maps/hosts/raptor-maps-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raptor-maps-hosts.yml
- group: build
  href: https://artifacts.apis.io/raptor-maps/integrations/raptor-maps-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/raptor-maps-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/raptor-maps/vendors/raptor-maps-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raptor-maps-vendors.yml
- group: auth
  href: https://artifacts.apis.io/raptor-maps/authentication/raptor-maps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raptor-maps-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://raptormaps.com/
- group: auth
  href: https://artifacts.apis.io/raptor-maps/security/raptor-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raptor-maps-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.raptormaps.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.raptormaps.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.raptormaps.com/reference/reference-getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.raptormaps.com/reference/api-changelog
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/raptormaps/workspace/public-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RaptorMaps
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/RaptorMaps/raptormaps-api-examples
- group: operate
  title: ''
  type: Support
  url: https://raptormaps.com/contact-support
- group: start
  title: ''
  type: Login
  url: https://app.raptormaps.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raptormaps.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raptormaps.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://raptormaps.com/security
- group: docs
  title: Raptor Comply Documentation
  type: Documentation
  url: https://docs.raptorcomply.com/introduction
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.raptormaps.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://raptormaps.com/privacy-policy
created: '2026-12-23'
description: 'Raptor Maps builds solar asset-management software: a platform that combines drone and satellite inspection data, digital twins of solar farms, anomaly detection and work-order tooling to lower risks, costs and losses for solar owners and operators. Its customer API exposes solar farms, inspections, anomalies, farm objects, work orders and upload sessions, and its Raptor Comply product offers a separate REST API for NERC CIP compliance data such as facilities, control centers, cyber systems and cyber assets.'
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: CreateIngestorUploadSessionRequest
  property_count: 3
  slug: raptor-maps-create-ingestor-upload-session-request
- name: DefectResponse
  property_count: 38
  slug: raptor-maps-defect-response
- name: Farm
  property_count: 21
  slug: raptor-maps-farm
- name: FarmUpdateObject
  property_count: 7
  slug: raptor-maps-farm-update-object
- name: InspectionDefectFindingsResponse
  property_count: 7
  slug: raptor-maps-inspection-defect-findings-response
- name: Inspection
  property_count: 46
  slug: raptor-maps-inspection
- name: SolarDefect
  property_count: 32
  slug: raptor-maps-solar-defect
- name: SolarFarm
  property_count: 17
  slug: raptor-maps-solar-farm
- name: SolarInspection
  property_count: 19
  slug: raptor-maps-solar-inspection
- name: WorkOrderTaskFileDetail
  property_count: 15
  slug: raptor-maps-work-order-task-file-detail
- name: WorkOrderTask
  property_count: 16
  slug: raptor-maps-work-order-task
- name: WorkOrderTaskSummary
  property_count: 13
  slug: raptor-maps-work-order-task-summary
jsonld:
- class_count: 60
  name: Raptor Maps Context
  property_count: 223
  slug: raptor-maps-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.raptorcomply.com; 40 tools listed.
  name: Raptor Maps MCP Server
  slug: raptor-maps-mcp-yml
modified: '2026-12-23'
name: Raptor Maps
nav: Providers
network: true
overview: 'Raptor Maps publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Anomalies API, Control Centers API, Cyber Assets API, and 13 more. Tagged areas include Company, Solar, Renewable Energy, Asset Management, and Drones.


  The Raptor Maps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Raptor Maps'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Raptor Maps Plans Pricing
  plan_count: 0
  slug: raptor-maps-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Raptor Maps Rate Limits
  slug: raptor-maps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Raptor Maps API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 13
  slug: raptor-maps-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 13.2
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.53
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 77.3
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.3
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Raptor Maps Authentication
  slug: raptor-maps-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Raptor Maps Domain Security
  slug: raptor-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Raptor Maps Trust Center
  slug: raptor-maps-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: raptor-maps-create-and-view-work-order
  slug: raptor-maps-create-and-view-work-order
  url: https://artifacts.apis.io/raptor-maps/skills/raptor-maps-create-and-view-work-order.md
- name: raptor-maps-create-work-order-task-with-files
  slug: raptor-maps-create-work-order-task-with-files
  url: https://artifacts.apis.io/raptor-maps/skills/raptor-maps-create-work-order-task-with-files.md
- name: raptor-maps-sync-cmdb-cyber-assets
  slug: raptor-maps-sync-cmdb-cyber-assets
  url: https://artifacts.apis.io/raptor-maps/skills/raptor-maps-sync-cmdb-cyber-assets.md
- name: raptor-maps-triage-inspection-anomalies
  slug: raptor-maps-triage-inspection-anomalies
  url: https://artifacts.apis.io/raptor-maps/skills/raptor-maps-triage-inspection-anomalies.md
- name: raptor-maps-upload-session
  slug: raptor-maps-upload-session
  url: https://artifacts.apis.io/raptor-maps/skills/raptor-maps-upload-session.md
slug: raptor-maps
tags:
- Company
- Solar
- Renewable Energy
- Asset Management
- Drones
- Geospatial
- Inspection
- NERC CIP
- Compliance
website: https://raptormaps.com/
---
