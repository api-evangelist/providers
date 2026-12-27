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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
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
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: Qlik Sense Enterprise Agentic Access
  operation_count: 138
  slug: qlik-sense-enterprise-agentic-access
  summary_line: 138 operations · 65 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: WebSocket protocol API using JSON-RPC for interacting with the Qlik Associative Engine.
  name: Qlik Sense Engine JSON API
  slug: qlik-sense-engine-json-api
- description: High-level JavaScript API for embedding and extending Qlik Sense visualizations and mashups.
  name: Qlik Sense Capabilities
  slug: qlik-sense-capabilities
- baseURL_template: https://{server}/api/odag/v1
  baseurl_source: spec_template
  description: ODAG service metadata
  name: Qlik Sense Enterprise About API
  slug: qlik-sense-enterprise-about-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage user access types and license allocations
  name: Qlik Sense Enterprise Access Type API
  slug: qlik-sense-enterprise-access-type-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage Qlik Sense applications including import, export, copy, publish, and reload
  name: Qlik Sense Enterprise App API
  slug: qlik-sense-enterprise-app-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage application objects such as sheets, stories, and bookmarks
  name: Qlik Sense Enterprise App Object API
  slug: qlik-sense-enterprise-app-object-api
- baseURL_template: https://{server}/api/about/v1
  baseurl_source: spec_template
  description: Retrieve information about installed components
  name: Qlik Sense Enterprise Components API
  slug: qlik-sense-enterprise-components-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage shared and app-specific content libraries
  name: Qlik Sense Enterprise Content Library API
  slug: qlik-sense-enterprise-content-library-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage custom properties for tagging and categorizing entities
  name: Qlik Sense Enterprise Custom Property API
  slug: qlik-sense-enterprise-custom-property-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage data connections used by Qlik Sense applications for loading data from external sources
  name: Qlik Sense Enterprise Data Connection API
  slug: qlik-sense-enterprise-data-connection-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage visualization extensions
  name: Qlik Sense Enterprise Extension API
  slug: qlik-sense-enterprise-extension-api
- baseURL_template: https://{server}/api/about/v1
  baseurl_source: spec_template
  description: Retrieve configured external URL information
  name: Qlik Sense Enterprise External URLs API
  slug: qlik-sense-enterprise-external-urls-api
- baseURL_template: https://{server}:4243/qps
  baseurl_source: spec_template
  description: Health check and service status endpoints
  name: Qlik Sense Enterprise Health API
  slug: qlik-sense-enterprise-health-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage Qlik Sense license information including LEF download and license status
  name: Qlik Sense Enterprise License API
  slug: qlik-sense-enterprise-license-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Audit license rule evaluations and access type assignments
  name: Qlik Sense Enterprise License Audit API
  slug: qlik-sense-enterprise-license-audit-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage license rules that control automatic license assignment
  name: Qlik Sense Enterprise License Rule API
  slug: qlik-sense-enterprise-license-rule-api
- baseURL_template: https://{server}/api/odag/v1
  baseurl_source: spec_template
  description: Manage navigation links that connect selection apps to template apps for on-demand app generation
  name: Qlik Sense Enterprise Links API
  slug: qlik-sense-enterprise-links-api
- baseURL_template: https://{server}:4243/qps
  baseurl_source: spec_template
  description: Engine load balancing decisions for distributing app sessions across Qlik Sense Engine Services
  name: Qlik Sense Enterprise Load Balancing API
  slug: qlik-sense-enterprise-load-balancing-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Subscribe to and manage change notifications
  name: Qlik Sense Enterprise Notification API
  slug: qlik-sense-enterprise-notification-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage and execute reload tasks
  name: Qlik Sense Enterprise Reload Task API
  slug: qlik-sense-enterprise-reload-task-api
- baseURL_template: https://{server}/api/odag/v1
  baseurl_source: spec_template
  description: Manage on-demand app generation requests including submission, status tracking, and app lifecycle operations
  name: Qlik Sense Enterprise Requests API
  slug: qlik-sense-enterprise-requests-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage security rules and access control
  name: Qlik Sense Enterprise Security Rule API
  slug: qlik-sense-enterprise-security-rule-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage server nodes in a multi-node deployment
  name: Qlik Sense Enterprise Server Node API
  slug: qlik-sense-enterprise-server-node-api
- baseURL_template: https://{server}:4243/qps
  baseurl_source: spec_template
  description: Manage user sessions including listing, retrieving, and deleting sessions
  name: Qlik Sense Enterprise Session API
  slug: qlik-sense-enterprise-session-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage streams for organizing and distributing apps
  name: Qlik Sense Enterprise Stream API
  slug: qlik-sense-enterprise-stream-api
- baseURL_template: https://{server}/api/about/v1
  baseurl_source: spec_template
  description: Retrieve system-level information about the Qlik Sense site
  name: Qlik Sense Enterprise System Info API
  slug: qlik-sense-enterprise-system-info-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: The Tag API from Qlik Sense Enterprise — 2 operation(s) for tag.
  name: Qlik Sense Enterprise Tag API
  slug: qlik-sense-enterprise-tag-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Start and stop tasks including reload and external program tasks
  name: Qlik Sense Enterprise Task API
  slug: qlik-sense-enterprise-task-api
- baseURL_template: https://{server}/api/about/v1
  baseurl_source: spec_template
  description: Retrieve third-party software information
  name: Qlik Sense Enterprise Third Party API
  slug: qlik-sense-enterprise-third-party-api
- baseURL_template: https://{server}:4243/qps
  baseurl_source: spec_template
  description: Manage proxy sessions by user identity
  name: Qlik Sense Enterprise User API
  slug: qlik-sense-enterprise-user-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage user directory connectors and synchronization settings
  name: Qlik Sense Enterprise User Directory API
  slug: qlik-sense-enterprise-user-directory-api
- baseURL_template: https://{server}:4242/qrs
  baseurl_source: spec_template
  description: Manage virtual proxy configurations
  name: Qlik Sense Enterprise Virtual Proxy API
  slug: qlik-sense-enterprise-virtual-proxy-api
artifact_total: 145
collections:
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About API
  slug: open-qlik-sense-enterprise-about-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense About Service API
  slug: open-qlik-sense-enterprise-about-service
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Access Type API
  slug: open-qlik-sense-enterprise-access-type-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About App API
  slug: open-qlik-sense-enterprise-app-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About App Object API
  slug: open-qlik-sense-enterprise-app-object-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Components API
  slug: open-qlik-sense-enterprise-components-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Content Library API
  slug: open-qlik-sense-enterprise-content-library-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Custom Property API
  slug: open-qlik-sense-enterprise-custom-property-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Data Connection API
  slug: open-qlik-sense-enterprise-data-connection-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Data Connection API
  slug: open-qlik-sense-enterprise-data-connection
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Extension API
  slug: open-qlik-sense-enterprise-extension-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About External URLs API
  slug: open-qlik-sense-enterprise-external-urls-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Health API
  slug: open-qlik-sense-enterprise-health-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About License API
  slug: open-qlik-sense-enterprise-license-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About License Audit API
  slug: open-qlik-sense-enterprise-license-audit-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About License Rule API
  slug: open-qlik-sense-enterprise-license-rule-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Licenses API
  slug: open-qlik-sense-enterprise-licenses
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Links API
  slug: open-qlik-sense-enterprise-links-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Load Balancing API
  slug: open-qlik-sense-enterprise-load-balancing-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Notification API
  slug: open-qlik-sense-enterprise-notification-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense ODAG Service API
  slug: open-qlik-sense-enterprise-odag-service
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Proxy Service API
  slug: open-qlik-sense-enterprise-proxy-service
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Reload Task API
  slug: open-qlik-sense-enterprise-reload-task-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Repository Service API
  slug: open-qlik-sense-enterprise-repository-service
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Requests API
  slug: open-qlik-sense-enterprise-requests-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Security Rule API
  slug: open-qlik-sense-enterprise-security-rule-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Server Node API
  slug: open-qlik-sense-enterprise-server-node-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Session API
  slug: open-qlik-sense-enterprise-session-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Stream API
  slug: open-qlik-sense-enterprise-stream-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About System Info API
  slug: open-qlik-sense-enterprise-system-info-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Tag API
  slug: open-qlik-sense-enterprise-tag-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Task API
  slug: open-qlik-sense-enterprise-task-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Third Party API
  slug: open-qlik-sense-enterprise-third-party-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About User API
  slug: open-qlik-sense-enterprise-user-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About User Directory API
  slug: open-qlik-sense-enterprise-user-directory-api
- collection_type: open
  name: Qlik Sense Enterprise Qlik Sense Service About Virtual Proxy API
  slug: open-qlik-sense-enterprise-virtual-proxy-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/qlik-sense-enterprise/overview
- group: commercial
  href: https://artifacts.apis.io/qlik-sense-enterprise/plans/qlik-sense-enterprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlik-sense-enterprise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qlik-sense-enterprise/rate-limits/qlik-sense-enterprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qlik-sense-enterprise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qlik-sense-enterprise/finops/qlik-sense-enterprise-finops.yml
  title: ''
  type: FinOps
  url: finops/qlik-sense-enterprise-finops.yml
- group: other
  href: https://artifacts.apis.io/qlik-sense-enterprise/capabilities/qlik-sense-enterprise-capability-edges.yml
  title: Qlik Sense Enterprise Business Capability Map
  type: CapabilityMap
  url: capabilities/qlik-sense-enterprise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qlik-sense-enterprise/agentic-access/qlik-sense-enterprise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qlik-sense-enterprise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qlik-sense-enterprise/security/qlik-sense-enterprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlik-sense-enterprise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qlik-sense-enterprise/authentication/qlik-sense-enterprise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qlik-sense-enterprise-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qlik
- group: start
  title: ''
  type: Portal
  url: https://qlik.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://help.qlik.com/en-US/sense-developer/November2025/Content/Sense_Helpsites/APIs-and-SDKs.htm
- group: auth
  title: ''
  type: Authentication
  url: https://qlik.dev/toolkits/qlik-api/authentication/
- group: company
  title: ''
  type: Blog
  url: https://www.qlik.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qlikcloud.com/
- group: operate
  title: ''
  type: Support
  url: https://community.qlik.com/t5/Support/ct-p/qlikSupport
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qlik.com/us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qlik.com/us/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qlik-oss
- group: operate
  title: ''
  type: Community
  url: https://community.qlik.com/
- group: company
  title: ''
  type: Website
  url: https://www.qlik.com/
- group: start
  title: ''
  type: Login
  url: https://qlikid.qlik.com/
- group: start
  title: ''
  type: Signup
  url: https://register.myqlik.qlik.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.qlik.com/us/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/qlik-oss/qlik-mcp-registry
- group: commercial
  href: https://artifacts.apis.io/qlik-sense-enterprise/terms/qlik-sense-enterprise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qlik-sense-enterprise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qlik-sense-enterprise/eligibility/qlik-sense-enterprise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qlik-sense-enterprise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qlik-sense-enterprise/ai-preferences/qlik-sense-enterprise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qlik-sense-enterprise-ai-preferences.yml
created: '2024-01-01'
description: Collection of APIs for Qlik Sense Enterprise, a modern analytics platform for business intelligence and data visualization.
finops:
- has_sources: true
  method: generated
  name: Qlik Sense Enterprise Finops
  primary_unit: ''
  service_category: Analytics
  slug: qlik-sense-enterprise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qlik-sense-enterprise.png
json_schemas:
- name: AboutInfo
  property_count: 6
  slug: qlik-sense-enterprise-aboutinfo
- name: AccessTypeAllocation
  property_count: 8
  slug: qlik-sense-enterprise-accesstypeallocation
- name: AccessTypeAllocationCreate
  property_count: 1
  slug: qlik-sense-enterprise-accesstypeallocationcreate
- name: AccessTypeInfo
  property_count: 7
  slug: qlik-sense-enterprise-accesstypeinfo
- name: AccessTypeOverview
  property_count: 4
  slug: qlik-sense-enterprise-accesstypeoverview
- name: AccessTypeSummary
  property_count: 5
  slug: qlik-sense-enterprise-accesstypesummary
- name: Qlik Sense Application
  property_count: 21
  slug: qlik-sense-enterprise-app
- name: AppCondensed
  property_count: 10
  slug: qlik-sense-enterprise-appcondensed
- name: ChangeNotification
  property_count: 5
  slug: qlik-sense-enterprise-changenotification
- name: Component
  property_count: 7
  slug: qlik-sense-enterprise-component
- name: ContentLibraryCondensed
  property_count: 3
  slug: qlik-sense-enterprise-contentlibrarycondensed
- name: CustomProperty
  property_count: 11
  slug: qlik-sense-enterprise-customproperty
- name: CustomPropertyCondensed
  property_count: 4
  slug: qlik-sense-enterprise-custompropertycondensed
- name: CustomPropertyValue
  property_count: 3
  slug: qlik-sense-enterprise-custompropertyvalue
- name: Qlik Sense Data Connection
  property_count: 17
  slug: qlik-sense-enterprise-data-connection
- name: DataConnection
  property_count: 17
  slug: qlik-sense-enterprise-dataconnection
- name: DataConnectionCondensed
  property_count: 5
  slug: qlik-sense-enterprise-dataconnectioncondensed
- name: DataConnectionCreate
  property_count: 7
  slug: qlik-sense-enterprise-dataconnectioncreate
- name: EndpointDescription
  property_count: 3
  slug: qlik-sense-enterprise-endpointdescription
- name: EngineServicePriority
  property_count: 5
  slug: qlik-sense-enterprise-engineservicepriority
- name: EntityCount
  property_count: 1
  slug: qlik-sense-enterprise-entitycount
- name: Error
  property_count: 1
  slug: qlik-sense-enterprise-error
- name: ExportResult
  property_count: 3
  slug: qlik-sense-enterprise-exportresult
- name: Extension
  property_count: 10
  slug: qlik-sense-enterprise-extension
- name: ExtensionCondensed
  property_count: 3
  slug: qlik-sense-enterprise-extensioncondensed
- name: ExternalUrls
  property_count: 4
  slug: qlik-sense-enterprise-externalurls
- name: License
  property_count: 16
  slug: qlik-sense-enterprise-license
- name: LicenseAuditRequest
  property_count: 3
  slug: qlik-sense-enterprise-licenseauditrequest
- name: LicenseAuditResult
  property_count: 2
  slug: qlik-sense-enterprise-licenseauditresult
- name: LicenseRule
  property_count: 13
  slug: qlik-sense-enterprise-licenserule
- name: LicenseSet
  property_count: 5
  slug: qlik-sense-enterprise-licenseset
- name: LoadBalancingRequest
  property_count: 3
  slug: qlik-sense-enterprise-loadbalancingrequest
- name: LoadBalancingResult
  property_count: 1
  slug: qlik-sense-enterprise-loadbalancingresult
- name: LoginAccessAllocation
  property_count: 6
  slug: qlik-sense-enterprise-loginaccessallocation
- name: NotificationSubscription
  property_count: 4
  slug: qlik-sense-enterprise-notificationsubscription
- name: OdagAbout
  property_count: 2
  slug: qlik-sense-enterprise-odagabout
- name: OdagBinding
  property_count: 3
  slug: qlik-sense-enterprise-odagbinding
- name: OdagLink
  property_count: 9
  slug: qlik-sense-enterprise-odaglink
- name: OdagLinkCreate
  property_count: 4
  slug: qlik-sense-enterprise-odaglinkcreate
- name: OdagLinkProperties
  property_count: 5
  slug: qlik-sense-enterprise-odaglinkproperties
- name: OdagLinkUpdate
  property_count: 2
  slug: qlik-sense-enterprise-odaglinkupdate
- name: OdagRequest
  property_count: 12
  slug: qlik-sense-enterprise-odagrequest
- name: OdagRequestCreate
  property_count: 1
  slug: qlik-sense-enterprise-odagrequestcreate
- name: OdagRequestUpdate
  property_count: 1
  slug: qlik-sense-enterprise-odagrequestupdate
- name: ProxyAbout
  property_count: 2
  slug: qlik-sense-enterprise-proxyabout
- name: Qlik Sense Reload Task
  property_count: 16
  slug: qlik-sense-enterprise-reload-task
- name: ReloadTask
  property_count: 16
  slug: qlik-sense-enterprise-reloadtask
- name: ReloadTaskCondensed
  property_count: 5
  slug: qlik-sense-enterprise-reloadtaskcondensed
- name: Qlik Sense Security Rule
  property_count: 16
  slug: qlik-sense-enterprise-security-rule
- name: SecurityRule
  property_count: 16
  slug: qlik-sense-enterprise-securityrule
- name: SecurityRuleCondensed
  property_count: 3
  slug: qlik-sense-enterprise-securityrulecondensed
- name: ServerNodeConfiguration
  property_count: 17
  slug: qlik-sense-enterprise-servernodeconfiguration
- name: ServerNodeConfigurationCondensed
  property_count: 5
  slug: qlik-sense-enterprise-servernodeconfigurationcondensed
- name: Qlik Sense Proxy Session
  property_count: 7
  slug: qlik-sense-enterprise-session
- name: SessionAttribute
  property_count: 2
  slug: qlik-sense-enterprise-sessionattribute
- name: Qlik Sense Stream
  property_count: 10
  slug: qlik-sense-enterprise-stream
- name: StreamCondensed
  property_count: 3
  slug: qlik-sense-enterprise-streamcondensed
- name: SystemInfo
  property_count: 8
  slug: qlik-sense-enterprise-systeminfo
- name: Tag
  property_count: 7
  slug: qlik-sense-enterprise-tag
- name: TagCondensed
  property_count: 3
  slug: qlik-sense-enterprise-tagcondensed
- name: ThirdPartySoftware
  property_count: 4
  slug: qlik-sense-enterprise-thirdpartysoftware
- name: Qlik Sense User
  property_count: 16
  slug: qlik-sense-enterprise-user
- name: UserCondensed
  property_count: 5
  slug: qlik-sense-enterprise-usercondensed
- name: UserDirectory
  property_count: 12
  slug: qlik-sense-enterprise-userdirectory
- name: UserDirectoryCondensed
  property_count: 5
  slug: qlik-sense-enterprise-userdirectorycondensed
- name: VirtualProxyConfig
  property_count: 26
  slug: qlik-sense-enterprise-virtualproxyconfig
- name: VirtualProxyConfigCondensed
  property_count: 4
  slug: qlik-sense-enterprise-virtualproxyconfigcondensed
json_structures:
- name: Qlik Sense Enterprise Structure
  property_count: 0
  slug: qlik-sense-enterprise-structure
jsonld:
- class_count: 0
  name: Qlik Sense Enterprise Context
  property_count: 12
  slug: qlik-sense-enterprise-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Qlik Sense Enterprise
nav: Providers
network: true
overview: 'Qlik Sense Enterprise publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including About API, Access Type API, App API, and 29 more. Tagged areas include Analytics, Business Intelligence, Data Visualization, Enterprise, and REST API.


  The Qlik Sense Enterprise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qlik Sense Enterprise''s developer surface includes authentication, developer portal, documentation, engineering blog, support, signup flow, and 21 more developer resources.'
plans:
- name: Qlik Sense Enterprise Plans Pricing
  plan_count: 1
  slug: qlik-sense-enterprise-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Qlik Sense Enterprise Rate Limits
  slug: qlik-sense-enterprise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Qlik Sense Enterprise — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: qlik-sense-enterprise-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 64.9
    developer_ergonomics: 38.4
    discoverability: 60.0
    operational_transparency: 16.7
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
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
    score: 11.1
screenshot: https://apis.io/screenshots/qlik-sense-enterprise/qlik-sense-enterprise-2026-06-20T192341.png
security:
- kind: authentication
  name: Qlik Sense Enterprise Authentication
  slug: qlik-sense-enterprise-authentication
  summary_line: apiKey/http/mutualTLS · 3 schemes
- kind: domain-security
  name: Qlik Sense Enterprise Domain Security
  slug: qlik-sense-enterprise-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qlik-sense-enterprise
tags:
- Analytics
- Business Intelligence
- Data Visualization
- Enterprise
- REST API
website: https://www.qlik.com/
---
