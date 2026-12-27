---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Trellix Agentic Access
  operation_count: 21
  slug: trellix-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 2
apis:
- description: McAfee ePolicy Orchestrator (ePO) REST API for centralized security management, policy enforcement, and reporting across the enterprise.
  name: Trellix ePO API
  slug: trellix-epo-api-2
- description: The Trellix ePO SaaS API provides cloud-based access to ePolicy Orchestrator management capabilities. It enables programmatic control of devices, events, tags, queries, and response actions through th
  name: Trellix ePO SaaS API
  slug: trellix-epo-saas-api
- description: API for accessing threat intelligence, security analytics, and insights from the Trellix threat research platform. Provides investigation of indicators of compromise, campaign tracking, and prioritize
  name: Trellix Insights API
  slug: trellix-insights-api
- description: Endpoint Detection and Response API for advanced threat hunting, investigation, and automated response capabilities. The EDR API supports querying threat data, searching devices, retrieving action his
  name: Trellix EDR API
  slug: trellix-edr-api
- description: Messaging fabric API that enables real-time communication between security tools and data sharing across the security ecosystem. OpenDXL provides client libraries in Python, JavaScript, and Java for i
  name: Trellix Data Exchange Layer (DXL) API
  slug: trellix-data-exchange-layer-dxl-api
- description: REST API for the Trellix Endpoint Security (HX) platform, formerly FireEye HX. Provides programmatic access to endpoint information, acquisitions, alerts, indicators, conditions, and containment opera
  name: Trellix Endpoint Security (HX) API
  slug: trellix-endpoint-security-hx-api
- description: REST API for Trellix Data Loss Prevention Endpoint that enables programmatic management of DLP policies, retrieval and analysis of data loss incidents, and integration with cloud gateways. Supports ap
  name: Trellix Data Loss Prevention (DLP) API
  slug: trellix-data-loss-prevention-dlp-api
- description: RESTful API for Trellix Email Security Cloud (formerly FireEye ETP) providing custom integration capabilities for advanced threat detection in email. Supports APIs for querying advanced threats, email
  name: Trellix Email Security Cloud API
  slug: trellix-email-security-cloud-api
- description: API for the Trellix Helix security operations platform that integrates security controls from Trellix and over 500 third-party sources to create multi-vector threat detections and AI-guided responses.
  name: Trellix Helix API
  slug: trellix-helix-api
- description: REST API for Trellix Intelligent Sandbox (formerly Advanced Threat Defense) that enables automated submission and analysis of files and URLs in a sandboxed environment. Supports file submission, analy
  name: Trellix Intelligent Sandbox API
  slug: trellix-intelligent-sandbox-api
- description: API for Trellix Threat Intelligence Exchange which acts as a reputation broker enabling real-time sharing of threat intelligence from global and local sources across the security ecosystem via the Dat
  name: Trellix Threat Intelligence Exchange (TIE) API
  slug: trellix-threat-intelligence-exchange-tie-api
- description: REST API interface for managing indicators of compromise within the Trellix security platform. Enables uploading, querying, and managing IOCs including file hashes, IP addresses, domains, and email ad
  name: Trellix IOC (Indicators of Compromise) API
  slug: trellix-ioc-indicators-of-compromise-api
- description: API-driven malware detection service that leverages the Trellix Multi-Vector Virtual Execution (MVX) engine and multiple dynamic machine learning, AI, and correlation engines to analyze submitted file
  name: Trellix Detection as a Service API
  slug: trellix-detection-as-a-service-api
- description: Interactive API documentation and testing tool for Trellix security products formerly under the FireEye brand. Provides a web-based interface for exploring and testing API endpoints across multiple Tr
  name: Trellix API Explorer
  slug: trellix-api-explorer
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Retrieve the history of response actions executed on managed endpoints through the EDR platform.
  name: Trellix Action History API
  phrasing_intents:
  - id: listActionHistory
    intent: List EDR response actions
    question: Which response actions have been executed on endpoints?
  phrasing_ops: 1
  slug: trellix-action-history-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Query detection counts, severity rankings, and first detection timestamps for systems affected by threats.
  name: Trellix Affected Hosts API
  phrasing_intents:
  - id: listAffectedHosts
    intent: List hosts affected by threats
    question: Which hosts were affected by a particular threat?
  phrasing_ops: 1
  slug: trellix-affected-hosts-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Access discrete detection alerts containing process, user, and host context with trace identifiers and severity scores.
  name: Trellix Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List EDR detection alerts
    question: What detections has EDR raised on my endpoints?
  phrasing_ops: 1
  slug: trellix-alerts-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Retrieve individual detection events with process names, command lines, hash identifiers, and domain information.
  name: Trellix Detections API
  phrasing_intents:
  - id: listDetections
    intent: List detections across endpoints
    question: Which detections have been raised across my managed endpoints?
  phrasing_ops: 1
  slug: trellix-detections-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Manage and query endpoint devices registered in ePO SaaS, including device attributes, agent status, and system information.
  name: Trellix Devices API
  phrasing_intents:
  - id: listDevices
    intent: List managed endpoint devices
    question: Which endpoints are registered and managed in ePO SaaS?
  - id: getDevice
    intent: Get a managed device's details
    question: What hardware and agent status does a specific endpoint have?
  phrasing_ops: 2
  slug: trellix-devices-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: The Epo API from Trellix — 2 operation(s) for epo.
  name: Trellix Epo API
  phrasing_intents:
  - id: listTags
    intent: List tags in ePO SaaS
    question: What tags are configured in my ePO SaaS tenant?
  - id: createTag
    intent: Create a tag
    question: How do I create a tag to group devices?
  - id: getTag
    intent: Get a tag's details
    question: What criteria does a particular tag use for automatic assignment?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 4
  slug: trellix-epo-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Retrieve threat events and security incidents detected across managed endpoints. Events have a 3-day retention period.
  name: Trellix Events API
  phrasing_intents:
  - id: listEvents
    intent: List threat events across endpoints
    question: What malware detections and policy violations have been reported across my endpoints?
  phrasing_ops: 1
  slug: trellix-events-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Manage device groups and organizational hierarchy within the ePO SaaS console.
  name: Trellix Groups API
  phrasing_intents:
  - id: listGroups
    intent: List device groups
    question: What device groups are configured in my ePO SaaS tenant?
  phrasing_ops: 1
  slug: trellix-groups-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Execute and manage saved queries against the ePO SaaS data store for reporting and analysis.
  name: Trellix Queries API
  phrasing_intents:
  - id: listQueries
    intent: List saved queries
    question: Which saved queries are available in ePO SaaS?
  - id: executeQuery
    intent: Run a saved query
    question: How do I run a saved query against the data store?
  phrasing_ops: 2
  slug: trellix-queries-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Execute response actions on endpoints such as killing processes, quarantining files, or isolating hosts.
  name: Trellix Reactions API
  phrasing_intents:
  - id: createReaction
    intent: Run a response reaction on an endpoint
    question: How do I kill a malicious process on a host?
  phrasing_ops: 1
  slug: trellix-reactions-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Trigger automated response actions on managed endpoints, including policy enforcement and remediation tasks.
  name: Trellix Response Actions API
  phrasing_intents:
  - id: createResponseAction
    intent: Trigger a response action on devices
    question: How do I trigger a policy enforcement or scan on several endpoints at once?
  phrasing_ops: 1
  slug: trellix-response-actions-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Execute real-time searches across managed endpoints to hunt for indicators of compromise and suspicious activity.
  name: Trellix Searches API
  phrasing_intents:
  - id: createSearch
    intent: Start a real-time hunt across endpoints
    question: How do I hunt for a file hash across all my endpoints right now?
  - id: listSearches
    intent: List real-time searches
    question: Which real-time hunts are currently running across my endpoints?
  - id: getSearch
    intent: Get a hunt's results
    question: Where do I see the results of a hunt I started?
  phrasing_ops: 3
  slug: trellix-searches-api
- baseURL: https://api.manage.trellix.com
  baseurl_source: declared
  description: Query aggregated threat intelligence including threat names, severity rankings, SHA256 hashes, and MITRE ATT&CK mappings.
  name: Trellix Threats API
  phrasing_intents:
  - id: listThreats
    intent: List detected threats
    question: Which threats have been detected across my endpoints?
  - id: getThreat
    intent: Get a threat's details
    question: What alerts and hosts are associated with a detected threat?
  phrasing_ops: 2
  slug: trellix-threats-api
artifact_total: 97
collections:
- collection_type: postman
  name: Trellix EDR Action History API
  slug: postman-trellix-action-history-api
- collection_type: postman
  name: Trellix EDR Action History Affected Hosts API
  slug: postman-trellix-affected-hosts-api
- collection_type: postman
  name: Trellix EDR Action History Alerts API
  slug: postman-trellix-alerts-api
- collection_type: postman
  name: Trellix EDR Action History Detections API
  slug: postman-trellix-detections-api
- collection_type: postman
  name: Trellix EDR Action History Devices API
  slug: postman-trellix-devices-api
- collection_type: postman
  name: Trellix EDR Action History Epo API
  slug: postman-trellix-epo-api
- collection_type: postman
  name: Trellix EDR Action History Events API
  slug: postman-trellix-events-api
- collection_type: postman
  name: Trellix EDR Action History Groups API
  slug: postman-trellix-groups-api
- collection_type: postman
  name: Trellix EDR Action History Queries API
  slug: postman-trellix-queries-api
- collection_type: postman
  name: Trellix EDR Action History Reactions API
  slug: postman-trellix-reactions-api
- collection_type: postman
  name: Trellix EDR Action History Response Actions API
  slug: postman-trellix-response-actions-api
- collection_type: postman
  name: Trellix EDR Action History Searches API
  slug: postman-trellix-searches-api
- collection_type: postman
  name: Trellix EDR Action History Threats API
  slug: postman-trellix-threats-api
- collection_type: open
  name: Trellix EDR Action History API
  slug: open-trellix-action-history-api
- collection_type: open
  name: Trellix EDR Action History Affected Hosts API
  slug: open-trellix-affected-hosts-api
- collection_type: open
  name: Trellix EDR Action History Alerts API
  slug: open-trellix-alerts-api
- collection_type: open
  name: Trellix EDR Action History Detections API
  slug: open-trellix-detections-api
- collection_type: open
  name: Trellix EDR Action History Devices API
  slug: open-trellix-devices-api
- collection_type: open
  name: Trellix EDR API
  slug: open-trellix-edr
- collection_type: open
  name: Trellix EDR Action History Epo API
  slug: open-trellix-epo-api
- collection_type: open
  name: Trellix ePO SaaS API
  slug: open-trellix-epo-saas
- collection_type: open
  name: Trellix EDR Action History Events API
  slug: open-trellix-events-api
- collection_type: open
  name: Trellix EDR Action History Groups API
  slug: open-trellix-groups-api
- collection_type: open
  name: Trellix EDR Action History Queries API
  slug: open-trellix-queries-api
- collection_type: open
  name: Trellix EDR Action History Reactions API
  slug: open-trellix-reactions-api
- collection_type: open
  name: Trellix EDR Action History Response Actions API
  slug: open-trellix-response-actions-api
- collection_type: open
  name: Trellix EDR Action History Searches API
  slug: open-trellix-searches-api
- collection_type: open
  name: Trellix EDR Action History Threats API
  slug: open-trellix-threats-api
common:
- group: operate
  href: https://artifacts.apis.io/trellix/changelog/trellix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trellix-changelog.yml
- group: design
  href: https://artifacts.apis.io/trellix/rules/trellix-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trellix-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trellix/rules/trellix-rules.yml
  title: ''
  type: Spectral
  url: rules/trellix-rules.yml
- group: design
  href: https://artifacts.apis.io/trellix/rules/trellix-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trellix-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/trellix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trellix/data-model/trellix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trellix-data-model.yml
- group: design
  href: https://artifacts.apis.io/trellix/errors/trellix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trellix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trellix/conformance/trellix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trellix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trellix/llms/trellix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trellix-llms.txt
- group: auth
  href: https://artifacts.apis.io/trellix/well-known/trellix-feapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trellix-feapi-security.txt
- group: auth
  href: https://artifacts.apis.io/trellix/well-known/trellix-etp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trellix-etp-security.txt
- group: agent
  href: https://artifacts.apis.io/trellix/well-known/trellix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trellix-well-known.yml
- group: other
  href: https://artifacts.apis.io/trellix/hosts/trellix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trellix-hosts.yml
- group: build
  href: https://artifacts.apis.io/trellix/integrations/trellix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trellix-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trellix/vendors/trellix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trellix-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/trellix/plans/trellix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trellix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trellix/rate-limits/trellix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trellix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trellix/finops/trellix-finops.yml
  title: ''
  type: FinOps
  url: finops/trellix-finops.yml
- group: other
  href: https://artifacts.apis.io/trellix/capabilities/trellix-capability-edges.yml
  title: Trellix Business Capability Map
  type: CapabilityMap
  url: capabilities/trellix-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trellix-enterprise/EDR-Integration-Scripts/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/trellix/overview
- group: agent
  href: https://artifacts.apis.io/trellix/agentic-access/trellix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trellix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trellix/security/trellix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trellix/authentication/trellix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trellix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trellixsecurity
- group: start
  title: ''
  type: Portal
  url: https://www.trellix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.manage.trellix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trellix.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.manage.trellix.com/mvision/docs/umam
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.manage.trellix.com/mvision/docs/uma
- group: operate
  title: ''
  type: Support
  url: https://www.trellix.com/support/
- group: start
  title: ''
  type: Login
  url: https://sso.trellix.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.manage.trellix.com/
- group: operate
  title: ''
  type: Community
  url: https://communitym.trellix.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trellix.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trellix.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trellix.com/en-us/about/legal/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trellix.com/en-us/about/legal/terms-of-use.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trellix-enterprise
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opendxl
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trellix-opensource
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/advanced-threat-research
- group: company
  title: ''
  type: Website
  url: https://www.trellix.com/
- group: other
  title: ''
  type: Knowledge Base
  url: https://kcm.trellix.com/
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/bmarandel/trellix-api-gateway/documentation/d3e3gan/trellix-api-gateway
- group: docs
  href: https://artifacts.apis.io/trellix/openapi/_original/trellix-edr-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/trellix-edr-openapi.yml
- group: docs
  href: https://artifacts.apis.io/trellix/openapi/_original/trellix-epo-saas-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/trellix-epo-saas-openapi.yml
- group: docs
  href: https://artifacts.apis.io/trellix/json-schema/trellix-threat-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trellix-threat-schema.json
- group: docs
  href: https://artifacts.apis.io/trellix/json-schema/trellix-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trellix-device-schema.json
- group: design
  href: https://artifacts.apis.io/trellix/json-structure/trellix-threat-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/trellix-threat-structure.json
- group: design
  href: https://artifacts.apis.io/trellix/json-ld/trellix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trellix-context.jsonld
- group: design
  href: https://artifacts.apis.io/trellix/rules/trellix-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/trellix-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trellix/vocabulary/trellix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trellix-vocabulary.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages are SPA JavaScript apps with no accessible OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://developer.manage.trellix.com
  reason: js-rendered-docs
  state: unreadable
created: '2024'
description: Trellix is a leading cybersecurity company offering a comprehensive, open, and native extended detection and response (XDR) platform. It delivers advanced threat detection, investigation, and response capabilities across endpoints, networks, data, and cloud environments, enabling organizations to protect their digital assets, detect sophisticated attacks, and automate remediation at scale.
examples:
- key_count: 2
  name: Trellix List Threats Example
  slug: trellix-list-threats-example
finops:
- has_sources: true
  method: generated
  name: Trellix Finops
  primary_unit: ''
  service_category: Cybersecurity
  slug: trellix-finops
  template: false
image: https://www.trellix.com/favicon.ico
json_schemas:
- name: ActionHistoryEntry
  property_count: 7
  slug: trellix-action-history-entry
- name: ActionHistoryEntry
  property_count: 7
  slug: trellix-actionhistoryentry
- name: AffectedHost
  property_count: 8
  slug: trellix-affected-host
- name: AffectedHost
  property_count: 8
  slug: trellix-affectedhost
- name: Alert
  property_count: 12
  slug: trellix-alert
- name: Detection
  property_count: 10
  slug: trellix-detection
- name: Trellix Device
  property_count: 11
  slug: trellix-device
- name: Event
  property_count: 3
  slug: trellix-event
- name: Group
  property_count: 5
  slug: trellix-group
- name: PaginationMeta
  property_count: 3
  slug: trellix-pagination-meta
- name: PaginationMeta
  property_count: 3
  slug: trellix-paginationmeta
- name: Query
  property_count: 5
  slug: trellix-query
- name: ReactionCreate
  property_count: 3
  slug: trellix-reaction-create
- name: Reaction
  property_count: 5
  slug: trellix-reaction
- name: ReactionCreate
  property_count: 3
  slug: trellix-reactioncreate
- name: ResponseActionCreate
  property_count: 3
  slug: trellix-response-action-create
- name: ResponseAction
  property_count: 5
  slug: trellix-response-action
- name: ResponseAction
  property_count: 5
  slug: trellix-responseaction
- name: ResponseActionCreate
  property_count: 3
  slug: trellix-responseactioncreate
- name: SearchCreate
  property_count: 2
  slug: trellix-search-create
- name: Search
  property_count: 7
  slug: trellix-search
- name: SearchCreate
  property_count: 2
  slug: trellix-searchcreate
- name: TagCreate
  property_count: 3
  slug: trellix-tag-create
- name: Tag
  property_count: 4
  slug: trellix-tag
- name: TagCreate
  property_count: 3
  slug: trellix-tagcreate
- name: Trellix Threat
  property_count: 11
  slug: trellix-threat
json_structures:
- name: Trellix Structure
  property_count: 0
  slug: trellix-structure
- name: Trellix Threat Structure
  property_count: 0
  slug: trellix-threat-structure
jsonld:
- class_count: 22
  name: Trellix Context
  property_count: 8
  slug: trellix-context
layout: provider
modified: '2026-05-19'
name: Trellix
nav: Providers
network: true
overview: 'Trellix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Action History API, Affected Hosts API, Alerts API, and 24 more. Tagged areas include Cloud Security, Cybersecurity, Endpoint Security, Threat Detection, and Threat Intelligence.


  The Trellix catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Trellix''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, support, signup flow, and 46 more developer resources.'
plans:
- name: Trellix Plans Pricing
  plan_count: 1
  slug: trellix-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Trellix Rate Limits
  slug: trellix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trellix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trellix-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Trellix API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 4
  slug: trellix-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Trellix API Rules
  rule_count: 17
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 12
  slug: trellix-spectral-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.19
  coverage:
    artifact_dirs: 37
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trellix/trellix-2026-06-20T195650.png
security:
- kind: authentication
  name: Trellix Authentication
  slug: trellix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trellix Domain Security
  slug: trellix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: trellix-manage-tags
  slug: trellix-manage-tags
  url: https://artifacts.apis.io/trellix/skills/trellix-manage-tags.md
- name: trellix-queries-run
  slug: trellix-queries-run
  url: https://artifacts.apis.io/trellix/skills/trellix-queries-run.md
- name: trellix-search-create-get-list
  slug: trellix-search-create-get-list
  url: https://artifacts.apis.io/trellix/skills/trellix-search-create-get-list.md
slug: trellix
tags:
- Cloud Security
- Cybersecurity
- Endpoint Security
- Threat Detection
- Threat Intelligence
- XDR
website: https://www.trellix.com/
---
