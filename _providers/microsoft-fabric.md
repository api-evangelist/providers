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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 504
  human_in_the_loop: 54
  name: Microsoft Fabric Agentic Access
  operation_count: 804
  slug: microsoft-fabric-agentic-access
  summary_line: 804 operations · 504 acting · 54 human-in-the-loop
api_count: 1
apis:
- description: 'Microsoft Fabric provides SQL connectivity to lakehouses and data warehouses through TDS endpoints. Developers can query Fabric data using standard SQL tools, JDBC/ODBC drivers, and client libraries, '
  name: Microsoft Fabric SQL Connection
  slug: sql-connection-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FabricCapacities API from Microsoft Fabric — 8 operation(s) for fabriccapacities.
  name: Microsoft Fabric Fabric Capacities API
  slug: microsoft-fabric-fabriccapacities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Microsoft Fabric — 1 operation(s) for operations.
  name: Microsoft Fabric Operations API
  slug: microsoft-fabric-operations-api
artifact_total: 31
collections:
- collection_type: open
  name: Microsoft Fabric REST API (Core) Capacities API
  slug: open-microsoft-fabric-capacities-api
- collection_type: open
  name: Microsoft Fabric REST API (Core) Capacities Connections API
  slug: open-microsoft-fabric-connections-api
- collection_type: open
  name: Microsoft Fabric REST API (Core) Capacities Items API
  slug: open-microsoft-fabric-items-api
- collection_type: open
  name: Microsoft Fabric REST API (Core) Capacities Workspaces API
  slug: open-microsoft-fabric-workspaces-api
- collection_type: open
  name: Microsoft Fabric REST API (Core)
  slug: open-microsoft-fabric
common:
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/capabilities/microsoft-fabric-capability-edges.yml
  title: Microsoft Fabric Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-fabric-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/overlays/microsoft-fabric-connections-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-fabric-connections-api-certification-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/microsoft-fabric/changelog/microsoft-fabric-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-fabric-changelog.yml
- group: start
  href: https://artifacts.apis.io/microsoft-fabric/sandbox/microsoft-fabric-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-fabric-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/security/microsoft-fabric-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-fabric-trust-center.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/rules/microsoft-fabric-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-fabric-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/json-ld/microsoft-fabric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-fabric-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/vocabulary/microsoft-fabric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-fabric-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-fabric/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/data-model/microsoft-fabric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-fabric-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-fabric/cli/microsoft-fabric-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-fabric-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/conventions/microsoft-fabric-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-fabric-conventions.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/scopes/microsoft-fabric-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-fabric-scopes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/lifecycle/microsoft-fabric-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-fabric-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/errors/microsoft-fabric-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-fabric-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-fabric/conformance/microsoft-fabric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-fabric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-fabric/llms/microsoft-fabric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-fabric-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-fabric/mcp/microsoft-fabric-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-fabric-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-fabric/mcp/microsoft-fabric-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-fabric-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/well-known/microsoft-fabric-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-fabric-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-fabric/well-known/microsoft-fabric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-fabric-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/hosts/microsoft-fabric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-fabric-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-fabric/integrations/microsoft-fabric-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-fabric-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/vendors/microsoft-fabric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-fabric-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-fabric/packages/microsoft-fabric-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-fabric-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-fabric/packages/microsoft-fabric-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-fabric-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: commercial
  href: https://artifacts.apis.io/microsoft-fabric/plans/microsoft-fabric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-fabric-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-fabric/rate-limits/microsoft-fabric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-fabric-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-fabric/finops/microsoft-fabric-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-fabric-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-fabric/agentic-access/microsoft-fabric-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-fabric-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/security/microsoft-fabric-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-fabric-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/security/microsoft-fabric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-fabric-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-fabric/authentication/microsoft-fabric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-fabric-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoftfabric
- group: start
  title: ''
  type: Portal
  url: https://app.fabric.microsoft.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-fabric
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/fabric/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/fabric/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/fabric/security/permission-model
- group: company
  title: ''
  type: Blog
  url: https://blog.fabric.microsoft.com/
- group: operate
  title: ''
  type: Community
  url: https://community.fabric.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fabric.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-fabric/terms/microsoft-fabric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-fabric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/privacy/microsoft-fabric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-fabric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/compliance/microsoft-fabric-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-fabric-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-fabric/eligibility/microsoft-fabric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-fabric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-fabric/ai-preferences/microsoft-fabric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-fabric-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/skills-for-fabric
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontiertour27-BRK390-building-ai-applications-with-microsoft-databases-and-fabric
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontier-fabric-governance-rvas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/fabric-org-app-template
created: '2024-01-01'
description: Microsoft Fabric is a unified analytics platform that brings together data engineering, data science, real-time analytics, and business intelligence. It provides REST APIs for managing workspaces, lakehouses, warehouses, data pipelines, notebooks, and other Fabric items.
finops:
- has_sources: true
  method: derived
  name: Microsoft Fabric Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-fabric-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-fabric.png
json_schemas:
- name: CheckNameAvailabilityResponse
  property_count: 3
  slug: microsoft-fabric-check-name-availability-response
- name: FabricCapacityListResult
  property_count: 2
  slug: microsoft-fabric-fabric-capacity-list-result
- name: FabricCapacity
  property_count: 4
  slug: microsoft-fabric-fabric-capacity
- name: FabricCapacityUpdate
  property_count: 3
  slug: microsoft-fabric-fabric-capacity-update
- name: GenericList
  property_count: 1
  slug: microsoft-fabric-generic-list
- name: GenericObject
  property_count: 0
  slug: microsoft-fabric-generic-object
- name: OperationListResult
  property_count: 2
  slug: microsoft-fabric-operation-list-result
- name: RpSkuEnumerationForExistingResourceResult
  property_count: 2
  slug: microsoft-fabric-rp-sku-enumeration-for-existing-resource-result
- name: RpSkuEnumerationForNewResourceResult
  property_count: 2
  slug: microsoft-fabric-rp-sku-enumeration-for-new-resource-result
jsonld:
- class_count: 1
  name: Microsoft Fabric Context
  property_count: 1
  slug: microsoft-fabric-context
layout: provider
mcp_servers:
- description: 'Microsoft publishes a first-party Fabric MCP server (open source, in github.com/microsoft/mcp) that runs locally over stdio, distributed via npm (@microsoft/fabric-mcp), NuGet (Microsoft.Fabric.Mcp), '
  name: Microsoft Fabric MCP Server
  slug: microsoft-fabric-mcp-server
modified: '2026-05-19'
name: Microsoft Fabric
nav: Providers
network: true
overview: 'Microsoft Fabric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Fabric Capacities API, Operations API, and 1 more. Tagged areas include Data Analytics, Data Engineering, Data Platform, Lakehouse, and Microsoft.


  The Microsoft Fabric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Fabric''s developer surface includes changelog, sandbox, CLI, authentication, developer portal, documentation, getting-started guide, and 54 more developer resources.'
plans:
- name: Microsoft Fabric Plans Pricing
  plan_count: 0
  slug: microsoft-fabric-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Microsoft Fabric Rate Limits
  slug: microsoft-fabric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Microsoft Fabric API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: microsoft-fabric-rules
scopes:
- name: Microsoft Fabric Scopes
  scope_count: 83
  slug: microsoft-fabric-scopes
  summary_line: 83 scopes
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.65
  coverage:
    artifact_dirs: 45
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 64.3
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-fabric/microsoft-fabric-2026-06-20T185503.png
security:
- kind: authentication
  name: Microsoft Fabric Authentication
  slug: microsoft-fabric-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Microsoft Fabric Domain Security
  slug: microsoft-fabric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Fabric Vulnerability Disclosure
  slug: microsoft-fabric-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Fabric Trust Center
  slug: microsoft-fabric-trust-center
  summary_line: HIPAA BAA, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27001, ISO/IEC 27701
skill_count: 2
skills:
- name: create-and-run-fabric-item
  slug: microsoft-fabric-create-and-run-item
  url: https://artifacts.apis.io/microsoft-fabric/skills/microsoft-fabric-create-and-run-item.md
- name: recover-deleted-fabric-item
  slug: microsoft-fabric-recover-deleted-item
  url: https://artifacts.apis.io/microsoft-fabric/skills/microsoft-fabric-recover-deleted-item.md
slug: microsoft-fabric
tags:
- Data Analytics
- Data Engineering
- Data Platform
- Lakehouse
- Microsoft
website: https://www.microsoft.com/en-us/microsoft-fabric
---
