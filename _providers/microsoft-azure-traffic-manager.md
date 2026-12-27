---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Azure Traffic Manager Agentic Access
  operation_count: 15
  slug: microsoft-azure-traffic-manager-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 2
apis:
- description: 'REST API for managing endpoints within a Traffic Manager profile. Supports adding, updating, and removing Azure, external, and nested endpoints that receive traffic according to the profile''s routing '
  name: Azure Traffic Manager Endpoints REST API
  slug: azure-traffic-manager-endpoints-rest-api
- description: REST API for retrieving Traffic Manager heatmap data, which provides geographic visualization of DNS query volumes and endpoint selection by region. Useful for analyzing traffic distribution and routi
  name: Azure Traffic Manager Heatmap REST API
  slug: azure-traffic-manager-heatmap-rest-api
- description: REST API for managing real user measurements (RUM) keys used by Traffic Manager performance routing. User metrics enable Traffic Manager to make more accurate latency-based routing decisions using tel
  name: Azure Traffic Manager User Metrics REST API
  slug: azure-traffic-manager-user-metrics-rest-api
- description: REST API for retrieving the geographic hierarchy used by Traffic Manager for geographic routing. Returns the supported regions, countries, and subdivisions that can be configured as endpoint geo-mappi
  name: Azure Traffic Manager Geographic Hierarchies REST API
  slug: azure-traffic-manager-geographic-hierarchies-rest-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Providers API from Azure Traffic Manager — 1 operation(s) for providers.
  name: Azure Traffic Manager Providers API
  phrasing_intents:
  - id: Profiles_CheckTrafficManagerRelativeDnsNameAvailability
    intent: Check a Traffic Manager relative DNS name
    question: Is a relative DNS name still available for a Traffic Manager profile?
  phrasing_ops: 1
  slug: microsoft-azure-traffic-manager-providers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Traffic Manager — 3 operation(s) for subscriptions.
  name: Azure Traffic Manager Subscriptions API
  phrasing_intents:
  - id: Profiles_checkTrafficManagerNameAvailabilityV2
    intent: Check if a Traffic Manager name is available
    question: Is a relative DNS name still available for a Traffic Manager profile?
  - id: Endpoints_Get
    intent: Get a Traffic Manager endpoint
    question: What endpoint type and weight does a Traffic Manager endpoint have?
  - id: Endpoints_CreateOrUpdate
    intent: Create or replace a Traffic Manager endpoint
    question: How do I add a new endpoint to a Traffic Manager profile?
  - id: Endpoints_Update
    intent: Update a Traffic Manager endpoint
    question: Can I change the weight or priority of an existing Traffic Manager endpoint?
  - id: Endpoints_Delete
    intent: Delete a Traffic Manager endpoint
    question: How do I remove an endpoint from a Traffic Manager profile?
  - id: HeatMap_Get
    intent: Get a Traffic Manager heatmap
    question: Where are my Traffic Manager users coming from?
  phrasing_ops: 6
  slug: microsoft-azure-traffic-manager-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TrafficManagerGeographicHierarchies API from Azure Traffic Manager — 1 operation(s) for trafficmanagergeographichierarchies.
  name: Azure Traffic Manager Traffic Manager Geographic Hierarchies API
  phrasing_intents:
  - id: GeographicHierarchies_GetDefault
    intent: Get the default geographic hierarchy
    question: What is the default geographic hierarchy used for geographic routing?
  phrasing_ops: 1
  slug: microsoft-azure-traffic-manager-trafficmanagergeographichierarchies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The UserMetricsModels API from Azure Traffic Manager — 1 operation(s) for usermetricsmodels.
  name: Azure Traffic Manager User Metrics Models API
  phrasing_intents:
  - id: TrafficManagerUserMetricsKeys_Get
    intent: Get the Real User Metrics key
    question: Where do I get the subscription-level key for Real User Metrics?
  - id: TrafficManagerUserMetricsKeys_CreateOrUpdate
    intent: Create or rotate the Real User Metrics key
    question: How do I generate a new Real User Metrics key for my subscription?
  - id: TrafficManagerUserMetricsKeys_Delete
    intent: Delete the Real User Metrics key
    question: Can I delete the Real User Metrics key?
  phrasing_ops: 3
  slug: microsoft-azure-traffic-manager-usermetricsmodels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Endpoint operations within a profile
  name: Azure Traffic Manager Endpoints API
  phrasing_intents:
  - id: endpoints_get
    intent: Get a Traffic Manager endpoint
    question: How do I check the status of one endpoint in my Traffic Manager profile?
  - id: endpoints_createOrUpdate
    intent: Add or update a Traffic Manager endpoint
    question: How do I add a new endpoint to my Traffic Manager profile?
  - id: endpoints_delete
    intent: Delete a Traffic Manager endpoint
    question: How do I remove an endpoint from my Traffic Manager profile?
  phrasing_ops: 3
  slug: microsoft-azure-traffic-manager-endpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Default geographic hierarchy
  name: Azure Traffic Manager Geographic Hierarchies API
  phrasing_intents:
  - id: geographicHierarchies_getDefault
    intent: Get the default geographic hierarchy
    question: What is the default geographic hierarchy Traffic Manager uses for routing?
  phrasing_ops: 1
  slug: microsoft-azure-traffic-manager-geographichierarchies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Geographic heatmap analytics
  name: Azure Traffic Manager Heat Map API
  phrasing_intents:
  - id: heatMap_get
    intent: Get heatmap data for a Traffic Manager profile
    question: How do I see the heatmap for a Traffic Manager profile?
  phrasing_ops: 1
  slug: microsoft-azure-traffic-manager-heatmap-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Real User Measurements (RUM) keys
  name: Azure Traffic Manager User Metrics API
  phrasing_intents:
  - id: trafficManagerUserMetricsKeys_get
    intent: Get the user metrics key
    question: Where do I get the user metrics key for Traffic Manager user metrics?
  - id: trafficManagerUserMetricsKeys_createOrUpdate
    intent: Create or update the user metrics key
    question: How do I create the user metrics key for Traffic Manager user metrics?
  - id: trafficManagerUserMetricsKeys_delete
    intent: Delete the user metrics key
    question: How do I delete the user metrics key?
  phrasing_ops: 3
  slug: microsoft-azure-traffic-manager-usermetrics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Traffic Manager profile operations
  name: Azure Traffic Manager Profiles API
  phrasing_intents:
  - id: profiles_listBySubscription
    intent: List Traffic Manager profiles in a subscription
    question: Which Traffic Manager profiles exist across my whole subscription?
  - id: profiles_listByResourceGroup
    intent: List Traffic Manager profiles in a resource group
    question: What Traffic Manager profiles are in one resource group?
  - id: profiles_get
    intent: Get a Traffic Manager profile
    question: How do I look up one Traffic Manager profile by name?
  - id: profiles_createOrUpdate
    intent: Create or update a Traffic Manager profile
    question: How do I create a new DNS load-balancing profile?
  - id: profiles_update
    intent: Update a Traffic Manager profile
    question: Can I change an existing Traffic Manager profile's settings?
  - id: profiles_delete
    intent: Delete a Traffic Manager profile
    question: How do I delete a Traffic Manager profile?
  - id: profiles_checkTrafficManagerNameAvailabilityV2
    intent: Check a Traffic Manager DNS name for availability
    question: Is a relative DNS name still available for a Traffic Manager profile?
  phrasing_ops: 7
  slug: microsoft-azure-traffic-manager-profiles-api
artifact_total: 43
collections:
- collection_type: postman
  name: Azure Traffic Manager REST Endpoints API
  slug: postman-microsoft-azure-traffic-manager-endpoints-api
- collection_type: postman
  name: Azure Traffic Manager REST Endpoints GeographicHierarchies API
  slug: postman-microsoft-azure-traffic-manager-geographichierarchies-api
- collection_type: postman
  name: Azure Traffic Manager REST Endpoints HeatMap API
  slug: postman-microsoft-azure-traffic-manager-heatmap-api
- collection_type: postman
  name: Azure Traffic Manager REST Endpoints Profiles API
  slug: postman-microsoft-azure-traffic-manager-profiles-api
- collection_type: postman
  name: Azure Traffic Manager REST Endpoints UserMetrics API
  slug: postman-microsoft-azure-traffic-manager-usermetrics-api
- collection_type: open
  name: Azure Traffic Manager REST Endpoints API
  slug: open-microsoft-azure-traffic-manager-endpoints-api
- collection_type: open
  name: Azure Traffic Manager REST Endpoints GeographicHierarchies API
  slug: open-microsoft-azure-traffic-manager-geographichierarchies-api
- collection_type: open
  name: Azure Traffic Manager REST Endpoints HeatMap API
  slug: open-microsoft-azure-traffic-manager-heatmap-api
- collection_type: open
  name: Azure Traffic Manager REST Endpoints Profiles API
  slug: open-microsoft-azure-traffic-manager-profiles-api
- collection_type: open
  name: Azure Traffic Manager REST Endpoints UserMetrics API
  slug: open-microsoft-azure-traffic-manager-usermetrics-api
- collection_type: open
  name: Azure Traffic Manager REST API
  slug: open-microsoft-azure-traffic-manager
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/errors/microsoft-azure-traffic-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-traffic-manager-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/well-known/microsoft-azure-traffic-manager-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-traffic-manager-www-security.txt
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/rules/microsoft-azure-traffic-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-traffic-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/json-ld/microsoft-azure-traffic-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-traffic-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/vocabulary/microsoft-azure-traffic-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-traffic-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/data-model/microsoft-azure-traffic-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-traffic-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/cli/microsoft-azure-traffic-manager-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-traffic-manager-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/conventions/microsoft-azure-traffic-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-traffic-manager-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/lifecycle/microsoft-azure-traffic-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-traffic-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/conformance/microsoft-azure-traffic-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-traffic-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/llms/microsoft-azure-traffic-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-traffic-manager-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/mcp/microsoft-azure-traffic-manager-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-traffic-manager-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/mcp/microsoft-azure-traffic-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-traffic-manager-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/well-known/microsoft-azure-traffic-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-traffic-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/hosts/microsoft-azure-traffic-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-traffic-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/vendors/microsoft-azure-traffic-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-traffic-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/packages/microsoft-azure-traffic-manager-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-traffic-manager-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/rate-limits/microsoft-azure-traffic-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-traffic-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/finops/microsoft-azure-traffic-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-traffic-manager-finops.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/plans/microsoft-azure-traffic-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-traffic-manager-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/capabilities/microsoft-azure-traffic-manager-capability-edges.yml
  title: Azure Traffic Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-traffic-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-traffic-manager/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/agentic-access/microsoft-azure-traffic-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-traffic-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/security/microsoft-azure-traffic-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-traffic-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/authentication/microsoft-azure-traffic-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-traffic-manager-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-traffic-manager/scopes/microsoft-azure-traffic-manager-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-traffic-manager-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/traffic-manager
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/traffic-manager/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/traffic-manager/quickstart-create-traffic-manager-profile
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/authentication-scenarios
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/traffic-manager/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://azure.microsoft.com/en-us/support/legal/sla/traffic-manager/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: build
  title: ''
  type: SDKs
  url: https://azure.microsoft.com/en-us/downloads/
- group: build
  title: ''
  type: SDK - Python
  url: https://pypi.org/project/azure-mgmt-trafficmanager/
- group: build
  title: ''
  type: SDK - .NET
  url: https://www.nuget.org/packages/Azure.ResourceManager.TrafficManager
- group: build
  title: ''
  type: SDK - JavaScript
  url: https://www.npmjs.com/package/@azure/arm-trafficmanager
- group: build
  title: ''
  type: SDK - Java
  url: https://learn.microsoft.com/en-us/java/api/overview/azure/resourcemanager-trafficmanager-readme
- group: build
  title: ''
  type: CLI Tools
  url: https://learn.microsoft.com/en-us/cli/azure/network/traffic-manager
- group: operate
  title: ''
  type: ChangeLog
  url: https://azure.microsoft.com/en-us/updates/?product=traffic-manager
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: docs
  title: ''
  type: OpenAPISource
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/trafficmanager
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-traffic-manager
- group: operate
  title: ''
  type: Community
  url: https://learn.microsoft.com/en-us/answers/tags/175/azure-traffic-manager
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-FAQs
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/modules/distribute-load-with-traffic-manager/
- group: build
  title: Azure Resource Manager MCP Server
  type: SourceCode
  url: https://github.com/Azure/Azure-Resource-Manager-MCP
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
created: '2026-03-13'
description: Azure Traffic Manager is a DNS-based traffic load balancer that enables you to distribute traffic optimally to services across global Azure regions, while providing high availability and responsiveness. It supports configurable routing methods including priority, weighted, performance, geographic, multivalue, and subnet routing.
finops:
- has_sources: true
  method: derived
  name: Azure Traffic Manager Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-traffic-manager-finops
  template: true
image: https://azure.microsoft.com/svghandler/traffic-manager/
json_schemas:
- name: CheckTrafficManagerRelativeDnsNameAvailabilityParameters
  property_count: 2
  slug: microsoft-azure-traffic-manager-check-traffic-manager-relative-dns-name-availability-parameters
- name: DeleteOperationResult
  property_count: 1
  slug: microsoft-azure-traffic-manager-delete-operation-result
- name: Endpoint
  property_count: 4
  slug: microsoft-azure-traffic-manager-endpoint
- name: HeatMapModel
  property_count: 4
  slug: microsoft-azure-traffic-manager-heat-map-model
- name: ProfileListResult
  property_count: 1
  slug: microsoft-azure-traffic-manager-profile-list-result
- name: Profile
  property_count: 6
  slug: microsoft-azure-traffic-manager-profile
- name: TrafficManagerGeographicHierarchy
  property_count: 4
  slug: microsoft-azure-traffic-manager-traffic-manager-geographic-hierarchy
- name: TrafficManagerNameAvailability
  property_count: 5
  slug: microsoft-azure-traffic-manager-traffic-manager-name-availability
- name: UserMetricsModel
  property_count: 4
  slug: microsoft-azure-traffic-manager-user-metrics-model
jsonld:
- class_count: 5
  name: Microsoft Azure Traffic Manager Context
  property_count: 16
  slug: microsoft-azure-traffic-manager-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.management.azure.com requiring OAuth; 17 tools listed.
  name: Azure Resource Manager MCP Server
  slug: azure-resource-manager-mcp-server
modified: '2026-05-19'
name: Azure Traffic Manager
nav: Providers
network: true
overview: 'Azure Traffic Manager publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Providers API, Subscriptions API, Traffic Manager Geographic Hierarchies API, and 10 more. Tagged areas include DNS Load Balancing, Failover, Global Routing, Networking, and Traffic Distribution.


  The Azure Traffic Manager catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Traffic Manager''s developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, and 49 more developer resources.'
plans:
- name: Azure Traffic Manager Plans Pricing
  plan_count: 7
  slug: microsoft-azure-traffic-manager-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Azure Traffic Manager Rate Limits
  slug: microsoft-azure-traffic-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Azure Traffic Manager API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: microsoft-azure-traffic-manager-rules
scopes:
- name: Azure Traffic Manager Scopes
  scope_count: 1
  slug: microsoft-azure-traffic-manager-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.49
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 73.3
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-traffic-manager/microsoft-azure-traffic-manager-2026-06-20T185440.png
security:
- kind: authentication
  name: Azure Traffic Manager Authentication
  slug: microsoft-azure-traffic-manager-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Traffic Manager Domain Security
  slug: microsoft-azure-traffic-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microsoft-azure-traffic-manager
tags:
- DNS Load Balancing
- Failover
- Global Routing
- Networking
- Traffic Distribution
- Traffic Manager
website: https://azure.microsoft.com/en-us/products/traffic-manager
---
