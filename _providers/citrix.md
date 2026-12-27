---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    operation_distinctiveness: mostly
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
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 0
  name: Citrix Agentic Access
  operation_count: 184
  slug: citrix-agentic-access
  summary_line: 184 operations · 97 acting
api_count: 7
apis:
- description: Integrate and customize Citrix Workspace for end users.
  name: Citrix Workspace API
  slug: citrix-workspace-api
- description: Access analytics data for security and performance insights.
  name: Citrix Analytics API
  slug: citrix-analytics-api
- description: OData-based API for querying monitoring data from Citrix Virtual Apps and Desktops deployments, including session, connection, machine, and application usage data for reporting and analytics.
  name: Citrix Monitor Service OData API
  slug: citrix-monitor-service-odata-api
- description: Server-side API for customizing and extending the Citrix StoreFront store services, including endpoint management, authentication, and resource enumeration behaviors.
  name: Citrix StoreFront Store Services API
  slug: citrix-storefront-store-services-api
- description: SDK for building custom authentication methods for Citrix StoreFront, allowing integration with third-party identity providers and custom authentication workflows.
  name: Citrix StoreFront Authentication SDK
  slug: citrix-storefront-authentication-sdk
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage zero trust access policies
  name: Citrix Access Policies API
  phrasing_intents:
  - id: listAccessPolicies
    intent: List zero trust access policies
    question: Which zero trust access policies are configured for my private access?
  - id: createAccessPolicy
    intent: Create a zero trust access policy
    question: How do I create a new zero trust policy for private access?
  phrasing_ops: 2
  slug: citrix-access-policies-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage application domain configurations
  name: Citrix Application Domains API
  phrasing_intents:
  - id: getApplicationDomainCertificate
    intent: Get the certificate for an application domain
    question: Which SSL certificate is attached to a domain of my application?
  - id: associateDomainCertificate
    intent: Associate a certificate with an application domain
    question: How do I bind an SSL certificate to a domain of my application?
  phrasing_ops: 2
  slug: citrix-application-domains-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage published applications
  name: Citrix Applications API
  phrasing_intents:
  - id: listApplications
    intent: List published DaaS applications
    question: Which published applications are available in my DaaS site?
  - id: getApplication
    intent: Get a published DaaS application
    question: What are the details of one published application in DaaS?
  - id: filterApplications
    intent: Search and filter managed applications
    question: How do I search the list of managed applications in Endpoint Management?
  - id: getApplications
    intent: List Secure Private Access apps
    question: Which applications are configured in Secure Private Access?
  - id: createApplication
    intent: Create a Secure Private Access app
    question: How do I add a new application to Secure Private Access?
  - id: getApplicationsByApplicationId
    intent: Get a Secure Private Access app
    question: What are the details of one application in Secure Private Access?
  - id: updateApplication
    intent: Update a Secure Private Access app
    question: How do I change the URL or name of an SPA application?
  - id: deleteApplication
    intent: Delete a Secure Private Access app
    question: How do I remove an application from Secure Private Access?
  phrasing_ops: 8
  slug: citrix-applications-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Login and session management
  name: Citrix Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to the NITRO API and get a session cookie
    question: How do I authenticate to the NITRO API and get a session cookie for later requests?
  - id: getAccessToken
    intent: Get a bearer token for Citrix Cloud APIs
    question: How do I get a bearer token for the Citrix Cloud APIs using client credentials?
  - id: postAuthenticationLogin
    intent: Log in to the API and get an authentication token
    question: How do I log in to the API with administrator credentials and get an authentication token?
  - id: logout
    intent: Log out and invalidate the current token
    question: How do I invalidate my current authentication token?
  - id: getAuthMethods
    intent: List authentication methods for a StoreFront store
    question: Which authentication methods are available for my StoreFront store?
  - id: explicitLogin
    intent: Log in with explicit username and password
    question: How do I log in to StoreFront with a username and password?
  - id: explicitLogout
    intent: Log out of the explicit authentication session
    question: How do I log out of an explicit StoreFront session?
  phrasing_ops: 7
  slug: citrix-authentication-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage application certificates
  name: Citrix Certificates API
  phrasing_intents:
  - id: createCertificate
    intent: Upload an SSL certificate for an application
    question: How do I upload a new SSL certificate to use with an application?
  phrasing_ops: 1
  slug: citrix-certificates-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Content switching virtual servers and policies
  name: Citrix Content Switching API
  phrasing_intents:
  - id: listCsVservers
    intent: List content switching virtual servers
    question: Which content switching virtual servers are configured on my NetScaler?
  phrasing_ops: 1
  slug: citrix-content-switching-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage delivery groups for resource assignment
  name: Citrix Delivery Groups API
  phrasing_intents:
  - id: listDeliveryGroups
    intent: List delivery groups
    question: Which delivery groups exist in my DaaS site?
  - id: createDeliveryGroup
    intent: Create a delivery group
    question: How do I create a new delivery group for users?
  - id: getDeliveryGroup
    intent: Get a delivery group
    question: What are the settings of one delivery group?
  - id: updateDeliveryGroup
    intent: Update a delivery group
    question: How do I rename an existing delivery group?
  - id: deleteDeliveryGroup
    intent: Delete a delivery group
    question: How do I delete a desktop group?
  - id: filterDeliveryGroups
    intent: Search and filter delivery groups
    question: How do I search Delivery Groups in Citrix Cloud?
  phrasing_ops: 6
  slug: citrix-delivery-groups-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Device enrollment and lifecycle management
  name: Citrix Devices API
  phrasing_intents:
  - id: filterDevices
    intent: Search enrolled devices
    question: Which devices are enrolled in Endpoint Management?
  - id: getDevice
    intent: Get a device's details
    question: What is the model and OS of a specific device?
  - id: wipeDevice
    intent: Wipe a device completely
    question: How do I wipe a lost device so its data is gone?
  - id: selectiveWipeDevice
    intent: Remove only corporate data from a device
    question: Can I wipe only the work data off a device without touching personal data?
  phrasing_ops: 4
  slug: citrix-devices-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage hypervisor connections
  name: Citrix Hypervisors API
  phrasing_intents:
  - id: listHypervisors
    intent: List hypervisor connections
    question: Which hypervisors are connected to my DaaS site?
  phrasing_ops: 1
  slug: citrix-hypervisors-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Launch applications and desktops
  name: Citrix Launch API
  phrasing_intents:
  - id: getLaunchStatus
    intent: Check whether a resource is ready to launch
    question: Is a published application or desktop ready to launch yet?
  - id: launchResource
    intent: Get an ICA file to launch a resource
    question: How do I get an ICA file to launch an application or desktop?
  phrasing_ops: 2
  slug: citrix-launch-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Load balancing virtual servers and services
  name: Citrix Load Balancing API
  phrasing_intents:
  - id: listLbVservers
    intent: List load balancing virtual servers
    question: Which load balancing virtual servers are configured on my NetScaler?
  - id: createLbVserver
    intent: Create a load balancing virtual server
    question: How do I add a new load balancing virtual server?
  - id: getLbVserver
    intent: Get a load balancing virtual server
    question: What is configured on one load balancing virtual server?
  - id: updateLbVserver
    intent: Update a load balancing virtual server
    question: How do I change the settings of an existing load balancing virtual server?
  - id: deleteLbVserver
    intent: Delete a load balancing virtual server
    question: How do I remove a load balancing virtual server?
  - id: listServices
    intent: List services bound to virtual servers
    question: Which services are bound to my load balancing virtual servers?
  - id: listServiceGroups
    intent: List service groups
    question: What service groups are defined on my NetScaler?
  - id: getLbVserverStats
    intent: Get load balancing virtual server statistics
    question: How are my load balancing virtual servers performing right now?
  phrasing_ops: 8
  slug: citrix-load-balancing-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage machine catalogs and provisioning
  name: Citrix Machine Catalogs API
  phrasing_intents:
  - id: listMachineCatalogs
    intent: List machine catalogs
    question: Which machine catalogs are configured in my DaaS site?
  - id: createMachineCatalog
    intent: Create a machine catalog
    question: How do I create a catalog for provisioning virtual machines?
  - id: getMachineCatalog
    intent: Get a machine catalog
    question: What are the details of one machine catalog?
  - id: updateMachineCatalog
    intent: Update a machine catalog
    question: Can I rename an existing machine catalog?
  - id: deleteMachineCatalog
    intent: Delete a machine catalog
    question: How do I delete a machine catalog I no longer use?
  phrasing_ops: 5
  slug: citrix-machine-catalogs-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage individual machines in catalogs
  name: Citrix Machines API
  phrasing_intents:
  - id: listMachines
    intent: List machines in a DaaS site
    question: Which machines are registered in my DaaS site?
  - id: getMachine
    intent: Get a machine's details
    question: What are the details of one machine in my DaaS site?
  phrasing_ops: 2
  slug: citrix-machines-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage platform notifications
  name: Citrix Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List platform notifications
    question: What platform notifications does Citrix Cloud have for my customer?
  phrasing_ops: 1
  slug: citrix-notifications-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Device and app policy management
  name: Citrix Policies API
  phrasing_intents:
  - id: deployPolicy
    intent: Deploy a policy to devices
    question: How do I push a device policy out to a list of devices?
  phrasing_ops: 1
  slug: citrix-policies-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage resource locations within a customer
  name: Citrix Resource Locations API
  phrasing_intents:
  - id: listResourceLocations
    intent: List resource locations
    question: Which resource locations are configured for my customer?
  - id: getResourceLocation
    intent: Get a resource location
    question: What are the details of one resource location?
  phrasing_ops: 2
  slug: citrix-resource-locations-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Enumerate available applications and desktops
  name: Citrix Resources API
  phrasing_intents:
  - id: listResources
    intent: List available applications and desktops
    question: Which applications and desktops can I launch from StoreFront?
  phrasing_ops: 1
  slug: citrix-resources-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage service principals for API automation
  name: Citrix Service Principals API
  phrasing_intents:
  - id: listServicePrincipals
    intent: List service principals
    question: Which service principals exist for my customer?
  - id: createServicePrincipal
    intent: Create a service principal
    question: How do I create a service principal for API automation?
  - id: getServicePrincipal
    intent: Get a service principal
    question: What are the details of one service principal?
  - id: deleteServicePrincipal
    intent: Delete a service principal
    question: How do I remove a service principal?
  phrasing_ops: 4
  slug: citrix-service-principals-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: Manage and monitor active sessions
  name: Citrix Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List active sessions in a DaaS site
    question: Which active sessions are running on my DaaS site right now?
  - id: getSession
    intent: Get details of one session
    question: What are the details of a specific active session?
  - id: logoffSession
    intent: Log off an active session
    question: How do I log off a user from their session?
  - id: disconnectSession
    intent: Disconnect an active session without logging off
    question: Can I disconnect a session without logging the user out?
  - id: postSessionsList
    intent: List active HDX sessions for the logged-in user
    question: Which HDX sessions am I currently connected to?
  - id: postSessionsDisconnect
    intent: Disconnect an HDX session without logging off
    question: Can I disconnect my HDX session without logging out?
  - id: postSessionsLogoff
    intent: Log off an HDX session
    question: How do I log out of an HDX session I'm connected to?
  phrasing_ops: 7
  slug: citrix-sessions-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: SSL certificates and configuration
  name: Citrix SSL API
  phrasing_intents:
  - id: listSslCertKeys
    intent: List SSL certificate-key pairs
    question: Which SSL certificate-key pairs are configured on my NetScaler?
  phrasing_ops: 1
  slug: citrix-ssl-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: System configuration and statistics
  name: Citrix System API
  phrasing_intents:
  - id: getSystemStats
    intent: Get system CPU, memory and throughput
    question: How much CPU and memory is my NetScaler using?
  - id: getNsConfig
    intent: Get the current NetScaler configuration
    question: What is the current system configuration of my NetScaler?
  phrasing_ops: 2
  slug: citrix-system-api
- baseURL: https://{customer-id}.xendesktop.net
  baseurl_source: declared
  description: User and group management
  name: Citrix Users API
  phrasing_intents:
  - id: filterUsers
    intent: Search users and groups
    question: How do I find a user or group by name?
  phrasing_ops: 1
  slug: citrix-users-api
- baseURL: https://api.analytics.cloud.com
  baseurl_source: contract
  description: The casvc API from Citrix — 1 operation(s) for casvc.
  name: Citrix Casvc API
  phrasing_intents:
  - id: postCasvcCustomeridMainpath
    intent: Create a CASVC resource for a customer at a path
    question: How do I create a new CASVC resource for a customer at a given path?
  - id: getCasvcCustomeridMainpath
    intent: Read a customer's CASVC resource by path
    question: What does the CASVC service return for a customer at a given path?
  - id: putCasvcCustomeridMainpath
    intent: Replace a customer's CASVC resource at a path
    question: How do I overwrite the CASVC resource at a path for a customer?
  - id: deleteCasvcCustomeridMainpath
    intent: Delete a customer's CASVC resource at a path
    question: How can I remove a customer's CASVC resource at a specific path?
  phrasing_ops: 4
  slug: citrix-casvc-api
- baseURL: https://api.analytics.cloud.com
  baseurl_source: contract
  description: The ctxana API from Citrix — 95 operation(s) for ctxana.
  name: Citrix Ctxana API
  slug: citrix-ctxana-api
- baseURL: https://api.analytics.cloud.com
  baseurl_source: contract
  description: The internal API from Citrix — 1 operation(s) for internal.
  name: Citrix Internal API
  phrasing_intents:
  - id: postInternalPath
    intent: Create an internal path
    question: How do I create a new internal path?
  - id: getInternalPath
    intent: Read an internal path
    question: How do I read an internal configuration path?
  - id: putInternalPath
    intent: Write an internal path
    question: How do I write a value to an internal path?
  - id: deleteInternalPath
    intent: Delete an internal path
    question: How do I delete an internal path?
  phrasing_ops: 4
  slug: citrix-internal-api
- baseURL: https://api.analytics.cloud.com
  baseurl_source: contract
  description: The intra API from Citrix — 1 operation(s) for intra.
  name: Citrix Intra API
  phrasing_intents:
  - id: postIntraMainpath
    intent: Submit data to an Intra path
    question: How do I send a new submission to an Intra path?
  - id: getIntraMainpath
    intent: Read content at an Intra path
    question: How do I fetch the content at a path in the Citrix Intra API?
  - id: putIntraMainpath
    intent: Replace content at an Intra path
    question: How do I overwrite what is stored at an Intra path?
  - id: deleteIntraMainpath
    intent: Delete content at an Intra path
    question: How do I remove what lives at an Intra path?
  phrasing_ops: 4
  slug: citrix-intra-api
artifact_total: 136
collections:
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies API
  slug: postman-citrix-access-policies-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Application Domains API
  slug: postman-citrix-application-domains-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Applications API
  slug: postman-citrix-applications-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Authentication API
  slug: postman-citrix-authentication-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Certificates API
  slug: postman-citrix-certificates-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Content Switching API
  slug: postman-citrix-content-switching-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Delivery Groups API
  slug: postman-citrix-delivery-groups-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Devices API
  slug: postman-citrix-devices-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Hypervisors API
  slug: postman-citrix-hypervisors-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Launch API
  slug: postman-citrix-launch-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Load Balancing API
  slug: postman-citrix-load-balancing-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Machine Catalogs API
  slug: postman-citrix-machine-catalogs-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Machines API
  slug: postman-citrix-machines-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Notifications API
  slug: postman-citrix-notifications-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies API
  slug: postman-citrix-policies-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Resource Locations API
  slug: postman-citrix-resource-locations-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Resources API
  slug: postman-citrix-resources-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Service Principals API
  slug: postman-citrix-service-principals-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Sessions API
  slug: postman-citrix-sessions-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies SSL API
  slug: postman-citrix-ssl-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies System API
  slug: postman-citrix-system-api
- collection_type: postman
  name: Citrix ADC (NetScaler) NITRO Access Policies Users API
  slug: postman-citrix-users-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies API
  slug: open-citrix-access-policies-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO API
  slug: open-citrix-adc-nitro
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Application Domains API
  slug: open-citrix-application-domains-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Applications API
  slug: open-citrix-applications-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Authentication API
  slug: open-citrix-authentication-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Certificates API
  slug: open-citrix-certificates-api
- collection_type: open
  name: Citrix Cloud API
  slug: open-citrix-cloud
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Content Switching API
  slug: open-citrix-content-switching-api
- collection_type: open
  name: Citrix DaaS REST API
  slug: open-citrix-daas
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Delivery Groups API
  slug: open-citrix-delivery-groups-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Devices API
  slug: open-citrix-devices-api
- collection_type: open
  name: Citrix Endpoint Management REST API
  slug: open-citrix-endpoint-management
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Hypervisors API
  slug: open-citrix-hypervisors-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Launch API
  slug: open-citrix-launch-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Load Balancing API
  slug: open-citrix-load-balancing-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Machine Catalogs API
  slug: open-citrix-machine-catalogs-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Machines API
  slug: open-citrix-machines-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Notifications API
  slug: open-citrix-notifications-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies API
  slug: open-citrix-policies-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Resource Locations API
  slug: open-citrix-resource-locations-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Resources API
  slug: open-citrix-resources-api
- collection_type: open
  name: Citrix Secure Private Access API
  slug: open-citrix-secure-private-access
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Service Principals API
  slug: open-citrix-service-principals-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Sessions API
  slug: open-citrix-sessions-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies SSL API
  slug: open-citrix-ssl-api
- collection_type: open
  name: Citrix StoreFront Web API
  slug: open-citrix-storefront-web
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies System API
  slug: open-citrix-system-api
- collection_type: open
  name: Citrix ADC (NetScaler) NITRO Access Policies Users API
  slug: open-citrix-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/citrix/plans/citrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citrix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citrix/rate-limits/citrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citrix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citrix/finops/citrix-finops.yml
  title: ''
  type: FinOps
  url: finops/citrix-finops.yml
- group: other
  href: https://artifacts.apis.io/citrix/capabilities/citrix-capability-edges.yml
  title: Citrix Business Capability Map
  type: CapabilityMap
  url: capabilities/citrix-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/citrix/overview
- group: agent
  href: https://artifacts.apis.io/citrix/agentic-access/citrix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citrix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/citrix/security/citrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citrix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/citrix/authentication/citrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citrix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citrix
- group: start
  title: ''
  type: Portal
  url: https://developer-docs.citrix.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-docs.citrix.com/en-us/citrix-cloud/citrix-cloud-api-overview/get-started-with-citrix-cloud-apis.html
- group: auth
  title: ''
  type: Authentication
  url: https://developer-docs.citrix.com/en-us/citrix-cloud/citrix-cloud-api-overview/get-started-with-citrix-cloud-apis.html
- group: company
  title: ''
  type: Blog
  url: https://www.citrix.com/blogs/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.com/
- group: operate
  title: ''
  type: Support
  url: https://support.citrix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.cloud.com/citrix-developer-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citrix.com/about/legal/privacy/plain.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citrix
- group: operate
  title: ''
  type: Community
  url: https://discussions.citrix.com/
- group: build
  title: ''
  type: SDKs
  url: https://docs.citrix.com/en-us/citrix-cloud/sdk-api.html
- group: company
  title: ''
  type: Website
  url: https://www.citrix.com
- group: start
  title: ''
  type: Login
  url: https://accounts.cloud.com/
- group: design
  href: https://artifacts.apis.io/citrix/json-ld/citrix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citrix-context.jsonld
- group: docs
  href: https://artifacts.apis.io/citrix/json-schema/citrix-machine-catalog-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/citrix-machine-catalog-schema.json
- group: docs
  href: https://artifacts.apis.io/citrix/json-schema/citrix-session-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/citrix-session-schema.json
- group: design
  href: https://artifacts.apis.io/citrix/rules/citrix-rules.yml
  title: ''
  type: Spectral
  url: rules/citrix-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.citrix.com/partners/
created: '2024-01-01'
description: Citrix is a global software company providing virtualization, networking, workspace, and digital experience products that allow organizations to deliver applications and desktops securely from data centers and clouds to any device. Citrix exposes its programmable surface through the Citrix Cloud platform and developer.citrix.com / developer-docs.citrix.com, with REST APIs spanning Virtual Apps and Desktops, DaaS, Workspace, Citrix Cloud, ADC (NetScaler) NITRO, Endpoint Management, Secure Private Access, and Analytics. Authentication uses OAuth 2.0 bearer tokens issued through Citrix Cloud customer-id-scoped credentials.
finops:
- has_sources: true
  method: generated
  name: Citrix Finops
  primary_unit: ''
  service_category: End-User Computing
  slug: citrix-finops
  template: false
image: https://www.citrix.com/content/dam/citrix/en_us/images/logos/citrix-logo.png
json_schemas:
- name: AccessPolicy
  property_count: 7
  slug: citrix-accesspolicy
- name: Application
  property_count: 7
  slug: citrix-application
- name: ApplicationCollection
  property_count: 1
  slug: citrix-applicationcollection
- name: ApplicationFilterRequest
  property_count: 2
  slug: citrix-applicationfilterrequest
- name: Certificate
  property_count: 5
  slug: citrix-certificate
- name: CreateAccessPolicyRequest
  property_count: 4
  slug: citrix-createaccesspolicyrequest
- name: CreateApplicationRequest
  property_count: 4
  slug: citrix-createapplicationrequest
- name: CreateCertificateRequest
  property_count: 3
  slug: citrix-createcertificaterequest
- name: CreateDeliveryGroupRequest
  property_count: 3
  slug: citrix-createdeliverygrouprequest
- name: CreateMachineCatalogRequest
  property_count: 5
  slug: citrix-createmachinecatalogrequest
- name: CreateServicePrincipalRequest
  property_count: 1
  slug: citrix-createserviceprincipalrequest
- name: CsVserver
  property_count: 5
  slug: citrix-csvserver
- name: DeliveryGroup
  property_count: 7
  slug: citrix-deliverygroup
- name: DeliveryGroupCollection
  property_count: 1
  slug: citrix-deliverygroupcollection
- name: DeliveryGroupFilterRequest
  property_count: 2
  slug: citrix-deliverygroupfilterrequest
- name: Device
  property_count: 10
  slug: citrix-device
- name: DeviceFilterRequest
  property_count: 4
  slug: citrix-devicefilterrequest
- name: Hypervisor
  property_count: 4
  slug: citrix-hypervisor
- name: HypervisorCollection
  property_count: 1
  slug: citrix-hypervisorcollection
- name: LaunchStatus
  property_count: 2
  slug: citrix-launchstatus
- name: LbVserver
  property_count: 7
  slug: citrix-lbvserver
- name: LbVserverStats
  property_count: 8
  slug: citrix-lbvserverstats
- name: Citrix Machine Catalog
  property_count: 8
  slug: citrix-machine-catalog
- name: Machine
  property_count: 7
  slug: citrix-machine
- name: MachineCatalog
  property_count: 8
  slug: citrix-machinecatalog
- name: MachineCatalogCollection
  property_count: 1
  slug: citrix-machinecatalogcollection
- name: MachineCollection
  property_count: 1
  slug: citrix-machinecollection
- name: Notification
  property_count: 5
  slug: citrix-notification
- name: NsConfig
  property_count: 4
  slug: citrix-nsconfig
- name: Resource
  property_count: 6
  slug: citrix-resource
- name: ResourceLocation
  property_count: 5
  slug: citrix-resourcelocation
- name: ResourcesResponse
  property_count: 1
  slug: citrix-resourcesresponse
- name: Service
  property_count: 5
  slug: citrix-service
- name: ServiceGroup
  property_count: 3
  slug: citrix-servicegroup
- name: ServicePrincipal
  property_count: 5
  slug: citrix-serviceprincipal
- name: Citrix Session
  property_count: 7
  slug: citrix-session
- name: SessionCollection
  property_count: 1
  slug: citrix-sessioncollection
- name: SslCertKey
  property_count: 5
  slug: citrix-sslcertkey
- name: SystemStats
  property_count: 6
  slug: citrix-systemstats
- name: TokenResponse
  property_count: 3
  slug: citrix-tokenresponse
- name: UpdateApplicationRequest
  property_count: 4
  slug: citrix-updateapplicationrequest
- name: UpdateDeliveryGroupRequest
  property_count: 3
  slug: citrix-updatedeliverygrouprequest
- name: UpdateMachineCatalogRequest
  property_count: 2
  slug: citrix-updatemachinecatalogrequest
- name: User
  property_count: 5
  slug: citrix-user
- name: UserFilterRequest
  property_count: 3
  slug: citrix-userfilterrequest
json_structures:
- name: Citrix Structure
  property_count: 0
  slug: citrix-structure
jsonld:
- class_count: 0
  name: Citrix Context
  property_count: 8
  slug: citrix-context
layout: provider
modified: '2026-05-19'
name: Citrix
nav: Providers
network: true
overview: 'Citrix publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Access Policies API, Application Domains API, Applications API, and 28 more. Tagged areas include Application Delivery, Desktop as a Service, Networking, Virtualization, and Workspace.


  The Citrix catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Citrix''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, support, and 22 more developer resources.'
plans:
- name: Citrix Plans Pricing
  plan_count: 3
  slug: citrix-plans-pricing
press:
- date: ''
  title: Citrix Introduces NetScaler AI Gateway to Bring Enterprise ...
  url: https://www.businesswire.com/news/home/20260409250389/en/Citrix-Introduces-NetScaler-AI-Gateway-to-Bring-Enterprise-Governance-to-AI-Application-Delivery
- date: ''
  title: Top Citrix Systems Alternatives 2026 — Best Cloud Computing ...
  url: https://www.startuphub.ai/startups/citrix-systems/alternatives
- date: ''
  title: 'Work 2035: Citrix Research Reveals a More Intelligent Future'
  url: https://aithority.com/the-future/work-2035-citrix-research-reveals-a-more-intelligent-future/
- date: ''
  title: 'Citrix Workspace Secure Access: Latest News'
  url: https://thesiliconreview.com/citrix
- date: ''
  title: Citrix Systems Archives - Software Strategies Blog
  url: http://softwarestrategiesblog.com/tag/citrix-systems/
random_paper: 19
rate_limits:
- limit_count: 3
  name: Citrix Rate Limits
  slug: citrix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Citrix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: citrix-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Citrix API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: citrix-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 61.0
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 15.4
      total: 26
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/citrix/citrix-2026-06-20T174413.png
security:
- kind: authentication
  name: Citrix Authentication
  slug: citrix-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Citrix Domain Security
  slug: citrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citrix
tags:
- Application Delivery
- Desktop as a Service
- Networking
- Virtualization
- Workspace
- Fortune 1000
website: https://www.citrix.com
---
