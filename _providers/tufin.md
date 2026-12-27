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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Tufin Agentic Access
  operation_count: 23
  slug: tufin-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 2
apis:
- description: API for application-centric security policy management and micro-segmentation. SecureApp enables teams to manage security policies at the application level, define connectivity requirements, and autom
  name: Tufin SecureApp API
  slug: tufin-secureapp-api
- description: GraphQL API for the Tufin Orchestration Suite providing flexible querying capabilities for security policy data, network topology, and compliance information. Uses OAuth2 authentication and supports c
  name: Tufin SecureTrack GraphQL API
  slug: tufin-securetrack-graphql-api
- description: REST API for Tufin SecureCloud, the cloud-native security policy management platform. Provides endpoints for managing cloud accounts, applications, assets, Kubernetes clusters, and security policies a
  name: Tufin SecureCloud API
  slug: tufin-securecloud-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Policy compliance and risk analysis
  name: Tufin Compliance API
  phrasing_intents:
  - id: getRiskAnalysis
    intent: Get risk analysis findings
    question: What policy violations and cleanup tasks does risk analysis find?
  phrasing_ops: 1
  slug: tufin-compliance-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Manage network devices and firewalls
  name: Tufin Devices API
  phrasing_intents:
  - id: getDevices
    intent: List managed network devices
    question: Which firewalls and routers are managed by SecureTrack?
  - id: getDeviceById
    intent: Get a managed device
    question: What are the details of one specific firewall?
  - id: updateDevice
    intent: Update an offline device's configuration
    question: How do I change the model or IP of a device I manage offline?
  - id: getDeviceRevisions
    intent: List a device's policy revisions
    question: What policy revisions exist for a device?
  - id: getRulesByDevice
    intent: List a device's firewall rules
    question: What firewall rules are configured on a device?
  - id: getRuleByDeviceAndId
    intent: Get one firewall rule
    question: What does a specific rule on a device say?
  - id: addOfflineDevice
    intent: Add an offline device to management
    question: How do I add a firewall I manage offline to SecureTrack?
  phrasing_ops: 7
  slug: tufin-devices-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Network objects, services, and address groups
  name: Tufin Objects API
  phrasing_intents:
  - id: getNetworkObjects
    intent: Search network objects
    question: How do I find a host, range or group by name in SecureTrack?
  - id: getServices
    intent: Search service objects
    question: Which service objects use a particular port?
  phrasing_ops: 2
  slug: tufin-objects-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Device policy revisions and change history
  name: Tufin Revisions API
  phrasing_intents:
  - id: getDeviceRevisions
    intent: List a device's policy revisions
    question: What policy revisions have been applied to a firewall device?
  phrasing_ops: 1
  slug: tufin-revisions-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Query and manage firewall rules and policies
  name: Tufin Rules API
  phrasing_intents:
  - id: getRulesByDevice
    intent: List firewall rules on a device
    question: What firewall rules are configured on a particular firewall device?
  - id: getRuleByDeviceAndId
    intent: Get one firewall rule
    question: How do I look up a single firewall rule by its ID on a device?
  phrasing_ops: 2
  slug: tufin-rules-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Workflow tasks and approvals
  name: Tufin Tasks API
  phrasing_intents:
  - id: getTicketTasks
    intent: List workflow tasks on a ticket
    question: What tasks are in progress on a given access request ticket?
  - id: getTaskById
    intent: Get one workflow task on a ticket
    question: What is the status of a specific task on a ticket?
  - id: updateTask
    intent: Approve, reject or comment on a ticket task
    question: How do I approve or reject a step in an access request workflow?
  phrasing_ops: 3
  slug: tufin-tasks-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Create and manage security change tickets
  name: Tufin Tickets API
  phrasing_intents:
  - id: getTickets
    intent: List security change tickets
    question: Which firewall access requests are still open in SecureChange?
  - id: createTicket
    intent: Submit a security change ticket
    question: How do I request a new firewall rule change through SecureChange?
  - id: getTicketById
    intent: Get a security change ticket
    question: What are the details of one change ticket?
  - id: updateTicket
    intent: Update a security change ticket
    question: Can I change the subject or workflow of an existing ticket?
  - id: getTicketTasks
    intent: List tasks on a change ticket
    question: What approval steps are still outstanding on a ticket?
  phrasing_ops: 5
  slug: tufin-tickets-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Network topology analysis and path queries
  name: Tufin Topology API
  phrasing_intents:
  - id: getTopologyPath
    intent: Check whether traffic is allowed between endpoints
    question: Is traffic from my web server allowed to reach the database?
  - id: getTopologyPathImage
    intent: Export a path visualization as a PNG
    question: Can I get a PNG image of the path between two endpoints?
  - id: getTopologyMap
    intent: Get the full network topology map
    question: What does my entire network topology look like?
  phrasing_ops: 3
  slug: tufin-topology-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: User and group management
  name: Tufin Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in SecureChange
    question: Which users are defined in SecureChange?
  phrasing_ops: 1
  slug: tufin-users-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Workflow template definitions
  name: Tufin Workflow Definitions API
  phrasing_intents:
  - id: getWorkflowDefinitions
    intent: List SecureChange workflow templates
    question: Which workflow templates are configured in SecureChange?
  phrasing_ops: 1
  slug: tufin-workflow-definitions-api
- baseURL: https://{tos_host}/securetrack/api
  baseurl_source: declared
  description: Security zones and zone-to-zone matrix
  name: Tufin Zones API
  phrasing_intents:
  - id: getZones
    intent: List security zones
    question: What security zones are defined across my managed devices?
  phrasing_ops: 1
  slug: tufin-zones-api
artifact_total: 71
collections:
- collection_type: postman
  name: Tufin SecureChange REST Compliance API
  slug: postman-tufin-compliance-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Devices API
  slug: postman-tufin-devices-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Objects API
  slug: postman-tufin-objects-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Revisions API
  slug: postman-tufin-revisions-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Rules API
  slug: postman-tufin-rules-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Tasks API
  slug: postman-tufin-tasks-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Tickets API
  slug: postman-tufin-tickets-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Topology API
  slug: postman-tufin-topology-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Users API
  slug: postman-tufin-users-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Workflow Definitions API
  slug: postman-tufin-workflow-definitions-api
- collection_type: postman
  name: Tufin SecureChange REST Compliance Zones API
  slug: postman-tufin-zones-api
- collection_type: open
  name: Tufin SecureChange REST Compliance API
  slug: open-tufin-compliance-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Devices API
  slug: open-tufin-devices-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Objects API
  slug: open-tufin-objects-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Revisions API
  slug: open-tufin-revisions-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Rules API
  slug: open-tufin-rules-api
- collection_type: open
  name: Tufin SecureChange REST API
  slug: open-tufin-securechange
- collection_type: open
  name: Tufin SecureTrack REST API
  slug: open-tufin-securetrack
- collection_type: open
  name: Tufin SecureChange REST Compliance Tasks API
  slug: open-tufin-tasks-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Tickets API
  slug: open-tufin-tickets-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Topology API
  slug: open-tufin-topology-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Users API
  slug: open-tufin-users-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Workflow Definitions API
  slug: open-tufin-workflow-definitions-api
- collection_type: open
  name: Tufin SecureChange REST Compliance Zones API
  slug: open-tufin-zones-api
common:
- group: commercial
  href: https://artifacts.apis.io/tufin/plans/tufin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tufin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tufin/rate-limits/tufin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tufin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tufin/finops/tufin-finops.yml
  title: ''
  type: FinOps
  url: finops/tufin-finops.yml
- group: other
  href: https://artifacts.apis.io/tufin/capabilities/tufin-capability-edges.yml
  title: Tufin Business Capability Map
  type: CapabilityMap
  url: capabilities/tufin-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tufin/overview
- group: agent
  href: https://artifacts.apis.io/tufin/agentic-access/tufin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tufin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tufin/security/tufin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tufin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tufin/authentication/tufin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tufin-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tufin-technologies
- group: start
  title: ''
  type: Portal
  url: https://forum.tufin.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tufin.com/support
- group: docs
  title: ''
  type: Documentation
  url: https://forum.tufin.com/support/kc
- group: company
  title: ''
  type: Blog
  url: https://www.tufin.com/blog
- group: start
  title: ''
  type: Login
  url: https://portal.tufin.io/
- group: operate
  title: ''
  type: Contact
  url: https://www.tufin.com/company/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tufin.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tufin.com/terms-of-use
- group: company
  title: ''
  type: Website
  url: https://www.tufin.com
- group: start
  title: ''
  type: GettingStarted
  url: https://forum.tufin.com/support/kc/latest/Content/Suite/RESTAPI/4423.htm
- group: operate
  title: ''
  type: Community
  url: https://community.tufin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tufin
- group: build
  title: ''
  type: SDKs
  url: https://gitlab.com/tufinps/pytos2-ce
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Tufin/pytos
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/Tufin/postman
- group: start
  title: ''
  type: Signup
  url: https://www.tufin.com/demo
- group: learn
  title: ''
  type: Videos
  url: https://www.tufin.com/resources/type/videos
- group: other
  title: ''
  type: Developers
  url: https://www.tufin.com/developers
- group: docs
  href: https://artifacts.apis.io/tufin/openapi/_original/tufin-securetrack-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tufin-securetrack-openapi.yml
- group: docs
  href: https://artifacts.apis.io/tufin/openapi/_original/tufin-securechange-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tufin-securechange-openapi.yml
- group: design
  href: https://artifacts.apis.io/tufin/vocabulary/tufin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tufin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tufin/json-ld/tufin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tufin-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tufin/json-schema/tufin-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tufin-device-schema.json
- group: docs
  href: https://artifacts.apis.io/tufin/json-schema/tufin-ticket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tufin-ticket-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://www.tufin.com/partners
- group: other
  href: https://artifacts.apis.io/tufin/privacy/tufin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tufin-privacy-policy.yml
created: '2025'
description: Tufin provides security policy orchestration solutions for managing network security policies across hybrid cloud environments, including firewalls, SDN, and cloud security controls. The Tufin Orchestration Suite (TOS) includes SecureTrack for network topology and policy analysis, SecureChange for automated policy change workflows, SecureApp for application-centric policy management, and SecureCloud for cloud-native security posture management. Tufin offers comprehensive REST APIs and GraphQL APIs for integrating with ITSM, SIEM, and other security tools.
examples:
- key_count: 2
  name: Tufin Createticket Example
  slug: tufin-createTicket-example
- key_count: 2
  name: Tufin Getdevices Example
  slug: tufin-getDevices-example
- key_count: 2
  name: Tufin Getrulesbydevice Example
  slug: tufin-getRulesByDevice-example
- key_count: 2
  name: Tufin Gettopologypath Example
  slug: tufin-getTopologyPath-example
finops:
- has_sources: true
  method: derived
  name: Tufin Finops
  primary_unit: ''
  service_category: ''
  slug: tufin-finops
  template: true
graphqls:
- description: GraphQL API for the Tufin Orchestration Suite providing flexible querying capabilities for security policy data, network topology, and compliance information. Uses OAuth2 authentication and supports c
  name: Tufin GraphQL API
  slug: tufin-graphql
image: https://www.tufin.com/themes/custom/tufin/logo.svg
json_schemas:
- name: Tufin SecureTrack Device
  property_count: 9
  slug: tufin-device
- name: DeviceInput
  property_count: 4
  slug: tufin-deviceinput
- name: NetworkObject
  property_count: 5
  slug: tufin-networkobject
- name: Revision
  property_count: 4
  slug: tufin-revision
- name: RiskFinding
  property_count: 5
  slug: tufin-riskfinding
- name: Rule
  property_count: 9
  slug: tufin-rule
- name: Service
  property_count: 4
  slug: tufin-service
- name: Task
  property_count: 7
  slug: tufin-task
- name: TaskUpdate
  property_count: 3
  slug: tufin-taskupdate
- name: Tufin SecureChange Ticket
  property_count: 10
  slug: tufin-ticket
- name: TicketInput
  property_count: 6
  slug: tufin-ticketinput
- name: TopologyMap
  property_count: 2
  slug: tufin-topologymap
- name: TopologyPath
  property_count: 3
  slug: tufin-topologypath
- name: User
  property_count: 6
  slug: tufin-user
- name: WorkflowDefinition
  property_count: 5
  slug: tufin-workflowdefinition
- name: Zone
  property_count: 4
  slug: tufin-zone
json_structures:
- name: Tufin Device Structure
  property_count: 0
  slug: tufin-device-structure
- name: Tufin Structure
  property_count: 0
  slug: tufin-structure
- name: Tufin Ticket Structure
  property_count: 0
  slug: tufin-ticket-structure
jsonld:
- class_count: 0
  name: Tufin Context
  property_count: 6
  slug: tufin-context
layout: provider
modified: '2026-05-19'
name: Tufin
nav: Providers
network: true
overview: 'Tufin publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Compliance API, Devices API, Objects API, and 11 more. Tagged areas include Cloud Security, Compliance, Firewall Management, Network Security, and Network Topology.


  The Tufin catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tufin''s developer surface includes authentication, developer portal, support, documentation, engineering blog, getting-started guide, signup flow, and 28 more developer resources.'
plans:
- name: Tufin Plans Pricing
  plan_count: 3
  slug: tufin-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Tufin Rate Limits
  slug: tufin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tufin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tufin-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Tufin — securetrack rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 8
  slug: tufin-securetrack-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.09
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.0
    catalog_earned_first_party: 12.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 27.3
    contract_quality: 56.4
    developer_ergonomics: 67.4
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tufin/tufin-2026-06-20T195822.png
security:
- kind: authentication
  name: Tufin Authentication
  slug: tufin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tufin Domain Security
  slug: tufin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tufin
tags:
- Cloud Security
- Compliance
- Firewall Management
- Network Security
- Network Topology
- Policy Orchestration
- Risk Management
- Security Policy Management
- Zero Trust
website: https://www.tufin.com
---
