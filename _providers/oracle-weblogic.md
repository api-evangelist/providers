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
    cli: quarter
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2219
  human_in_the_loop: 113
  name: Oracle WebLogic Server Agentic Access
  operation_count: 5743
  slug: oracle-weblogic-agentic-access
  summary_line: 5743 operations · 2219 acting · 113 human-in-the-loop
api_count: 24
apis:
- description: Python-based scripting interface for automating WebLogic Server administration tasks.
  name: WebLogic WLST (WebLogic Scripting Tool) API
  slug: weblogic-wlst-weblogic-scripting-tool-api
- description: Java Management Extensions API for programmatic management and monitoring of WebLogic Server.
  name: WebLogic JMX API
  slug: weblogic-jmx-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Deploy, configure, and manage application deployments
  name: Oracle WebLogic Server Application Deployment API
  slug: oracle-weblogic-application-deployment-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Deploy, configure, and manage enterprise application deployments (EAR, WAR files)
  name: Oracle WebLogic Server Application Deployments API
  slug: oracle-weblogic-application-deployments-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Monitor application deployment status and health
  name: Oracle WebLogic Server Application Runtime API
  slug: oracle-weblogic-application-runtime-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage WebLogic Server clusters and dynamic servers
  name: Oracle WebLogic Server Clusters API
  slug: oracle-weblogic-clusters-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage JDBC system resources and data sources
  name: Oracle WebLogic Server Data Sources API
  slug: oracle-weblogic-data-sources-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Configure deployment targets and settings
  name: Oracle WebLogic Server Deployment Configuration API
  slug: oracle-weblogic-deployment-configuration-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Start, stop, and manage deployed application lifecycle
  name: Oracle WebLogic Server Deployment Lifecycle API
  slug: oracle-weblogic-deployment-lifecycle-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: View domain-level configuration
  name: Oracle WebLogic Server Domain Configuration API
  slug: oracle-weblogic-domain-configuration-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Domain-wide runtime monitoring available from the admin server
  name: Oracle WebLogic Server Domain Runtime API
  slug: oracle-weblogic-domain-runtime-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage edit sessions for deployment changes
  name: Oracle WebLogic Server Edit Session API
  slug: oracle-weblogic-edit-session-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Monitor JDBC data source runtime statistics
  name: Oracle WebLogic Server JDBC Runtime API
  slug: oracle-weblogic-jdbc-runtime-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage JMS servers, system resources, queues, and connection factories
  name: Oracle WebLogic Server JMS API
  slug: oracle-weblogic-jms-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Monitor JMS server and destination runtime statistics
  name: Oracle WebLogic Server JMS Runtime API
  slug: oracle-weblogic-jms-runtime-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Deploy and manage shared library deployments
  name: Oracle WebLogic Server Library Deployments API
  slug: oracle-weblogic-library-deployments-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage machines and Node Manager configuration
  name: Oracle WebLogic Server Machines API
  slug: oracle-weblogic-machines-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Structured queries against runtime trees
  name: Oracle WebLogic Server Runtime Search API
  slug: oracle-weblogic-runtime-search-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Query and search across configuration trees
  name: Oracle WebLogic Server Search API
  slug: oracle-weblogic-search-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage security realms, authentication providers, and users
  name: Oracle WebLogic Server Security API
  slug: oracle-weblogic-security-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Server lifecycle operations (start, stop, suspend, resume)
  name: Oracle WebLogic Server Lifecycle API
  slug: oracle-weblogic-server-lifecycle-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Individual server runtime monitoring
  name: Oracle WebLogic Server Runtime API
  slug: oracle-weblogic-server-runtime-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage server templates for dynamic server creation
  name: Oracle WebLogic Server Templates API
  slug: oracle-weblogic-server-templates-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Manage WebLogic Server instances
  name: Oracle WebLogic Server Servers API
  slug: oracle-weblogic-servers-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Monitor asynchronous task status
  name: Oracle WebLogic Server Tasks API
  slug: oracle-weblogic-tasks-api
- baseURL: http://localhost:7001/management/weblogic/latest
  baseurl_source: declared
  description: Monitor thread pool utilization
  name: Oracle WebLogic Server Thread Pool Runtime API
  slug: oracle-weblogic-thread-pool-runtime-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Application deployment monitoring
  name: Oracle WebLogic Server Applications API
  slug: oracle-weblogic-applications-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Runtime deployment operations using the domain runtime deployment manager
  name: Oracle WebLogic Server Deployment Operations API
  slug: oracle-weblogic-deployment-operations-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: WebLogic Diagnostic Framework (WLDF) resources
  name: Oracle WebLogic Server Diagnostics API
  slug: oracle-weblogic-diagnostics-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Configuration editing operations. An edit session must be started before making changes to the domain configuration. Changes are staged and then activated.
  name: Oracle WebLogic Server Edit API
  slug: oracle-weblogic-edit-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Server and subsystem health checks
  name: Oracle WebLogic Server Health API
  slug: oracle-weblogic-health-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Server lifecycle management operations including starting, stopping, suspending, and resuming servers.
  name: Oracle WebLogic Server Lifecycle API
  slug: oracle-weblogic-lifecycle-api
- baseURL: https://localhost:5556
  baseurl_source: declared
  description: Upload application archives to the administration server
  name: Oracle WebLogic Server Upload API
  slug: oracle-weblogic-upload-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Adjudicator Operations
  name: Oracle WebLogic Server Adjudicator API
  slug: oracle-weblogic-adjudicator-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Allow List Operations
  name: Oracle WebLogic Server Allow List API
  slug: oracle-weblogic-allow-list-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Deployments scoped App Deployment Actions
  name: Oracle WebLogic Server App Deployment/App Deployments/Actions API
  slug: oracle-weblogic-app-deployment-app-deployments-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Deployments scoped App Deployment Operations
  name: Oracle WebLogic Server App Deployment/App Deployments API
  slug: oracle-weblogic-app-deployment-app-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Internal App Deployments scoped App Deployment Actions
  name: Oracle WebLogic Server App Deployment/Internal App Deployments/Actions API
  slug: oracle-weblogic-app-deployment-internal-app-deployments-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Internal App Deployments scoped App Deployment Operations
  name: Oracle WebLogic Server App Deployment/Internal App Deployments API
  slug: oracle-weblogic-app-deployment-internal-app-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Deployment Runtime Actions
  name: Oracle WebLogic Server App Deployment Runtime/Actions API
  slug: oracle-weblogic-app-deployment-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Deployment Runtime Operations
  name: Oracle WebLogic Server App Deployment Runtime API
  slug: oracle-weblogic-app-deployment-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Runtime State Runtime Actions
  name: Oracle WebLogic Server App Runtime State Runtime/Actions API
  slug: oracle-weblogic-app-runtime-state-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: App Runtime State Runtime Operations
  name: Oracle WebLogic Server App Runtime State Runtime API
  slug: oracle-weblogic-app-runtime-state-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Auditor Operations
  name: Oracle WebLogic Server Auditor API
  slug: oracle-weblogic-auditor-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Auth Config Provider Operations
  name: Oracle WebLogic Server Auth Config Provider API
  slug: oracle-weblogic-auth-config-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Authentication Provider Operations
  name: Oracle WebLogic Server Authentication Provider API
  slug: oracle-weblogic-authentication-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Authorizer Operations
  name: Oracle WebLogic Server Authorizer API
  slug: oracle-weblogic-authorizer-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Batch Config Operations
  name: Oracle WebLogic Server Batch Config API
  slug: oracle-weblogic-batch-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Batch Job Repository Runtime Operations
  name: Oracle WebLogic Server Batch Job Repository Runtime API
  slug: oracle-weblogic-batch-job-repository-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Callout Operations
  name: Oracle WebLogic Server Callout API
  slug: oracle-weblogic-callout-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Capacity Operations
  name: Oracle WebLogic Server Capacity API
  slug: oracle-weblogic-capacity-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Cdi Container Operations
  name: Oracle WebLogic Server Cdi Container API
  slug: oracle-weblogic-cdi-container-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Cert Path Provider Operations
  name: Oracle WebLogic Server Cert Path Provider API
  slug: oracle-weblogic-cert-path-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Cert Revoc Operations
  name: Oracle WebLogic Server Cert Revoc API
  slug: oracle-weblogic-cert-revoc-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Cert Revoc Ca Operations
  name: Oracle WebLogic Server Cert Revoc Ca API
  slug: oracle-weblogic-cert-revoc-ca-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: 'Change Manager Actions The change manager resources are used manage WebLogic configuration edit sessions. To explicitly manage an edit session: Use changeManager/startEdit to start an edit session. Us'
  name: Oracle WebLogic Server Change Manager/Actions API
  slug: oracle-weblogic-change-manager-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: 'Change Manager Operations The change manager resources are used manage WebLogic configuration edit sessions. To explicitly manage an edit session: Use changeManager/startEdit to start an edit session.'
  name: Oracle WebLogic Server Change Manager API
  slug: oracle-weblogic-change-manager-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Client Params Operations
  name: Oracle WebLogic Server Client Params API
  slug: oracle-weblogic-client-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Cluster Operations
  name: Oracle WebLogic Server Cluster API
  slug: oracle-weblogic-cluster-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Address Provider Operations
  name: Oracle WebLogic Server Coherence Address Provider API
  slug: oracle-weblogic-coherence-address-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Address Providers Operations
  name: Oracle WebLogic Server Coherence Address Providers API
  slug: oracle-weblogic-coherence-address-providers-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cache Operations
  name: Oracle WebLogic Server Coherence Cache API
  slug: oracle-weblogic-coherence-cache-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cache Config Operations
  name: Oracle WebLogic Server Coherence Cache Config API
  slug: oracle-weblogic-coherence-cache-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cluster Params Operations
  name: Oracle WebLogic Server Coherence Cluster Params API
  slug: oracle-weblogic-coherence-cluster-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cluster System Resource Actions
  name: Oracle WebLogic Server Coherence Cluster System Resource/Actions API
  slug: oracle-weblogic-coherence-cluster-system-resource-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cluster System Resource Operations
  name: Oracle WebLogic Server Coherence Cluster System Resource API
  slug: oracle-weblogic-coherence-cluster-system-resource-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cluster Well Known Address Operations
  name: Oracle WebLogic Server Coherence Cluster Well Known Address API
  slug: oracle-weblogic-coherence-cluster-well-known-address-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Cluster Well Known Addresses Operations
  name: Oracle WebLogic Server Coherence Cluster Well Known Addresses API
  slug: oracle-weblogic-coherence-cluster-well-known-addresses-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Federation Params Operations
  name: Oracle WebLogic Server Coherence Federation Params API
  slug: oracle-weblogic-coherence-federation-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Identity Asserter Operations
  name: Oracle WebLogic Server Coherence Identity Asserter API
  slug: oracle-weblogic-coherence-identity-asserter-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Init Param Operations
  name: Oracle WebLogic Server Coherence Init Param API
  slug: oracle-weblogic-coherence-init-param-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Keystore Params Operations
  name: Oracle WebLogic Server Coherence Keystore Params API
  slug: oracle-weblogic-coherence-keystore-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Logging Params Operations
  name: Oracle WebLogic Server Coherence Logging Params API
  slug: oracle-weblogic-coherence-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Management Address Provider Operations
  name: Oracle WebLogic Server Coherence Management Address Provider API
  slug: oracle-weblogic-coherence-management-address-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Management Cluster Operations
  name: Oracle WebLogic Server Coherence Management Cluster API
  slug: oracle-weblogic-coherence-management-cluster-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Coherence Member Config ] scoped Coherence Member Config Operations'
  name: Oracle WebLogic Server Coherence Member Config/Server Templates/Coherence Member Config API
  slug: oracle-weblogic-coherence-member-config-server-templates-coherence-member-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Coherence Member Config ] scoped Coherence Member Config Operations'
  name: Oracle WebLogic Server Coherence Member Config/Servers/Coherence Member Config API
  slug: oracle-weblogic-coherence-member-config-servers-coherence-member-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Persistence Params Operations
  name: Oracle WebLogic Server Coherence Persistence Params API
  slug: oracle-weblogic-coherence-persistence-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Server Operations
  name: Oracle WebLogic Server Coherence Server API
  slug: oracle-weblogic-coherence-server-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Server Start Operations
  name: Oracle WebLogic Server Coherence Server Start API
  slug: oracle-weblogic-coherence-server-start-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Service Operations
  name: Oracle WebLogic Server Coherence Service API
  slug: oracle-weblogic-coherence-service-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Socket Address Operations
  name: Oracle WebLogic Server Coherence Socket Address API
  slug: oracle-weblogic-coherence-socket-address-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Coherence Tier Operations
  name: Oracle WebLogic Server Coherence Tier API
  slug: oracle-weblogic-coherence-tier-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Configuration Properties scoped Configuration Property Operations
  name: Oracle WebLogic Server Configuration Property/Configuration Properties API
  slug: oracle-weblogic-configuration-property-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Configuration Properties ] scoped Configuration Property Operations'
  name: Oracle WebLogic Server Configuration Property/Server Templates/Configuration Properties API
  slug: oracle-weblogic-configuration-property-server-templates-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Configuration Properties ] scoped Configuration Property Operations'
  name: Oracle WebLogic Server Configuration Property/Servers/Configuration Properties API
  slug: oracle-weblogic-configuration-property-servers-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Webservice Securities / Webservice Credential Providers / Configuration Properties ] scoped Configuration Property Operations'
  name: Oracle WebLogic Server Configuration Property/Webservice Securities/Webservice Credential Providers/Configuration Properties API
  slug: oracle-weblogic-configuration-property-webservice-securities-webservice-credential-providers-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Webservice Securities / Webservice Security Tokens / Configuration Properties ] scoped Configuration Property Operations'
  name: Oracle WebLogic Server Configuration Property/Webservice Securities/Webservice Security Tokens/Configuration Properties API
  slug: oracle-weblogic-configuration-property-webservice-securities-webservice-security-tokens-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Webservice Securities / Webservice Token Handlers / Configuration Properties ] scoped Configuration Property Operations'
  name: Oracle WebLogic Server Configuration Property/Webservice Securities/Webservice Token Handlers/Configuration Properties API
  slug: oracle-weblogic-configuration-property-webservice-securities-webservice-token-handlers-configuration-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Context Case Operations
  name: Oracle WebLogic Server Context Case API
  slug: oracle-weblogic-context-case-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Context Request Class Operations
  name: Oracle WebLogic Server Context Request Class API
  slug: oracle-weblogic-context-request-class-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Credential Mapper Operations
  name: Oracle WebLogic Server Credential Mapper API
  slug: oracle-weblogic-credential-mapper-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Current User Operations
  name: Oracle WebLogic Server Current User API
  slug: oracle-weblogic-current-user-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Custom Resource Operations
  name: Oracle WebLogic Server Custom Resource API
  slug: oracle-weblogic-custom-resource-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Data Source / Data Source Log File ] scoped Data Source Log File Operations'
  name: Oracle WebLogic Server Data Source Log File/Server Templates/Data Source/Data Source Log File API
  slug: oracle-weblogic-data-source-log-file-server-templates-data-source-data-source-log-file-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Data Source / Data Source Log File ] scoped Data Source Log File Operations'
  name: Oracle WebLogic Server Data Source Log File/Servers/Data Source/Data Source Log File API
  slug: oracle-weblogic-data-source-log-file-servers-data-source-data-source-log-file-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Data Source ] scoped Data Source Operations'
  name: Oracle WebLogic Server Data Source/Server Templates/Data Source API
  slug: oracle-weblogic-data-source-server-templates-data-source-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Data Source ] scoped Data Source Operations'
  name: Oracle WebLogic Server Data Source/Servers/Data Source API
  slug: oracle-weblogic-data-source-servers-data-source-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Database Less Leasing Basis Operations
  name: Oracle WebLogic Server Database Less Leasing Basis API
  slug: oracle-weblogic-database-less-leasing-basis-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: DB Client Data Deployment Runtime Operations
  name: Oracle WebLogic Server DB Client Data Deployment Runtime API
  slug: oracle-weblogic-db-client-data-deployment-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: DB Client Data Directory Operations
  name: Oracle WebLogic Server DB Client Data Directory API
  slug: oracle-weblogic-db-client-data-directory-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Debug Patches Operations
  name: Oracle WebLogic Server Debug Patches API
  slug: oracle-weblogic-debug-patches-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Server Debug / Debug Scopes ] scoped Debug Scope Operations'
  name: Oracle WebLogic Server Debug Scope/Server Templates/Server Debug/Debug Scopes API
  slug: oracle-weblogic-debug-scope-server-templates-server-debug-debug-scopes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Server Debug / Debug Scopes ] scoped Debug Scope Operations'
  name: Oracle WebLogic Server Debug Scope/Servers/Server Debug/Debug Scopes API
  slug: oracle-weblogic-debug-scope-servers-server-debug-debug-scopes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Default Delivery Params Operations
  name: Oracle WebLogic Server Default Delivery Params API
  slug: oracle-weblogic-default-delivery-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Default File Store ] scoped Default File Store Operations'
  name: Oracle WebLogic Server Default File Store/Server Templates/Default File Store API
  slug: oracle-weblogic-default-file-store-server-templates-default-file-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Default File Store ] scoped Default File Store Operations'
  name: Oracle WebLogic Server Default File Store/Servers/Default File Store API
  slug: oracle-weblogic-default-file-store-servers-default-file-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Queues / Delivery Failure Params ] scoped Delivery Failure Params Actions'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Queues/Delivery Failure Params/Actions API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-queues-delivery-failure-params-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Queues / Delivery Failure Params ] scoped Delivery Failure Params Operations'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Queues/Delivery Failure Params API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-queues-delivery-failure-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Delivery Failure Params ] scoped Delivery Failure Params Actions'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Templates/Delivery Failure Params/Actions API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-templates-delivery-failure-params-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Delivery Failure Params ] scoped Delivery Failure Params Operations'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Templates/Delivery Failure Params API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-templates-delivery-failure-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Delivery Failure Params ] scoped Delivery Failure Params Actions'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Topics/Delivery Failure Params/Actions API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-topics-delivery-failure-params-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Delivery Failure Params ] scoped Delivery Failure Params Operations'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Topics/Delivery Failure Params API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-topics-delivery-failure-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Queues / Delivery Failure Params ] scoped Delivery Failure Params Actions'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Uniform Distributed Queues/Delivery Failure Params/Actions API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-uniform-distributed-queues-delivery-failure-params-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Queues / Delivery Failure Params ] scoped Delivery Failure Params Operations'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Uniform Distributed Queues/Delivery Failure Params API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-uniform-distributed-queues-delivery-failure-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Delivery Failure Params ] scoped Delivery Failure Params Actions'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Delivery Failure Params/Actions API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-uniform-distributed-topics-delivery-failure-params-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Delivery Failure Params ] scoped Delivery Failure Params Operations'
  name: Oracle WebLogic Server Delivery Failure Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Delivery Failure Params API
  slug: oracle-weblogic-delivery-failure-params-jms-system-resources-jms-resource-uniform-distributed-topics-delivery-failure-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Queues / Delivery Params Overrides ] scoped Delivery Params Overrides Operations'
  name: Oracle WebLogic Server Delivery Params Overrides/JMS System Resources/JMS Resource/Queues/Delivery Params Overrides API
  slug: oracle-weblogic-delivery-params-overrides-jms-system-resources-jms-resource-queues-delivery-params-overrides-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Delivery Params Overrides ] scoped Delivery Params Overrides Operations'
  name: Oracle WebLogic Server Delivery Params Overrides/JMS System Resources/JMS Resource/Templates/Delivery Params Overrides API
  slug: oracle-weblogic-delivery-params-overrides-jms-system-resources-jms-resource-templates-delivery-params-overrides-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Delivery Params Overrides ] scoped Delivery Params Overrides Operations'
  name: Oracle WebLogic Server Delivery Params Overrides/JMS System Resources/JMS Resource/Topics/Delivery Params Overrides API
  slug: oracle-weblogic-delivery-params-overrides-jms-system-resources-jms-resource-topics-delivery-params-overrides-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Queues / Delivery Params Overrides ] scoped Delivery Params Overrides Operations'
  name: Oracle WebLogic Server Delivery Params Overrides/JMS System Resources/JMS Resource/Uniform Distributed Queues/Delivery Params Overrides API
  slug: oracle-weblogic-delivery-params-overrides-jms-system-resources-jms-resource-uniform-distributed-queues-delivery-params-overrides-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Delivery Params Overrides ] scoped Delivery Params Overrides Operations'
  name: Oracle WebLogic Server Delivery Params Overrides/JMS System Resources/JMS Resource/Uniform Distributed Topics/Delivery Params Overrides API
  slug: oracle-weblogic-delivery-params-overrides-jms-system-resources-jms-resource-uniform-distributed-topics-delivery-params-overrides-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Deployment Manager Actions
  name: Oracle WebLogic Server Deployment Manager/Actions API
  slug: oracle-weblogic-deployment-manager-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Deployment Manager Operations
  name: Oracle WebLogic Server Deployment Manager API
  slug: oracle-weblogic-deployment-manager-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Deployment Progress Object Actions
  name: Oracle WebLogic Server Deployment Progress Object/Actions API
  slug: oracle-weblogic-deployment-progress-object-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Deployment Progress Object Operations
  name: Oracle WebLogic Server Deployment Progress Object API
  slug: oracle-weblogic-deployment-progress-object-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Deployment Validation Plugin Operations
  name: Oracle WebLogic Server Deployment Validation Plugin API
  slug: oracle-weblogic-deployment-validation-plugin-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Descriptor Operations
  name: Oracle WebLogic Server Descriptor API
  slug: oracle-weblogic-descriptor-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Destination Key Operations
  name: Oracle WebLogic Server Destination Key API
  slug: oracle-weblogic-destination-key-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Domain Actions
  name: Oracle WebLogic Server Domain/Actions API
  slug: oracle-weblogic-domain-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Domain Operations
  name: Oracle WebLogic Server Domain API
  slug: oracle-weblogic-domain-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Domain Runtime Actions
  name: Oracle WebLogic Server Domain Runtime/Actions API
  slug: oracle-weblogic-domain-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Domain Security Runtime Actions
  name: Oracle WebLogic Server Domain Security Runtime/Actions API
  slug: oracle-weblogic-domain-security-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Domain Security Runtime Operations
  name: Oracle WebLogic Server Domain Security Runtime API
  slug: oracle-weblogic-domain-security-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Dynamic Servers Operations
  name: Oracle WebLogic Server Dynamic Servers API
  slug: oracle-weblogic-dynamic-servers-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Edit Session Configuration Manager Actions
  name: Oracle WebLogic Server Edit Session Configuration Manager/Actions API
  slug: oracle-weblogic-edit-session-configuration-manager-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Edit Session Configuration Manager Operations
  name: Oracle WebLogic Server Edit Session Configuration Manager API
  slug: oracle-weblogic-edit-session-configuration-manager-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Edit Session Configuration Runtime Actions
  name: Oracle WebLogic Server Edit Session Configuration Runtime/Actions API
  slug: oracle-weblogic-edit-session-configuration-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Edit Session Configuration Runtime Operations
  name: Oracle WebLogic Server Edit Session Configuration Runtime API
  slug: oracle-weblogic-edit-session-configuration-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Elastic Service Manager Runtime Actions
  name: Oracle WebLogic Server Elastic Service Manager Runtime/Actions API
  slug: oracle-weblogic-elastic-service-manager-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Elastic Service Manager Runtime Operations
  name: Oracle WebLogic Server Elastic Service Manager Runtime API
  slug: oracle-weblogic-elastic-service-manager-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Embedded LDAP Operations
  name: Oracle WebLogic Server Embedded LDAP API
  slug: oracle-weblogic-embedded-ldap-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Execute Queues ] scoped Execute Queue Operations'
  name: Oracle WebLogic Server Execute Queue/Server Templates/Execute Queues API
  slug: oracle-weblogic-execute-queue-server-templates-execute-queues-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Execute Queues ] scoped Execute Queue Operations'
  name: Oracle WebLogic Server Execute Queue/Servers/Execute Queues API
  slug: oracle-weblogic-execute-queue-servers-execute-queues-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Self Tuning / Context Request Classes / Context Cases / Fair Share Request Class ] scoped Fair Share Request Class Operations'
  name: Oracle WebLogic Server Fair Share Request Class/Self Tuning/Context Request Classes/Context Cases/Fair Share Request Class API
  slug: oracle-weblogic-fair-share-request-class-self-tuning-context-request-classes-context-cases-fair-share-request-class-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Self Tuning / Fair Share Request Classes ] scoped Fair Share Request Class Operations'
  name: Oracle WebLogic Server Fair Share Request Class/Self Tuning/Fair Share Request Classes API
  slug: oracle-weblogic-fair-share-request-class-self-tuning-fair-share-request-classes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Federation Services ] scoped Federation Services Operations'
  name: Oracle WebLogic Server Federation Services/Server Templates/Federation Services API
  slug: oracle-weblogic-federation-services-server-templates-federation-services-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Federation Services ] scoped Federation Services Operations'
  name: Oracle WebLogic Server Federation Services/Servers/Federation Services API
  slug: oracle-weblogic-federation-services-servers-federation-services-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: File Store Operations
  name: Oracle WebLogic Server File Store API
  slug: oracle-weblogic-file-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Flow Control Params Operations
  name: Oracle WebLogic Server Flow Control Params API
  slug: oracle-weblogic-flow-control-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Foreign Connection Factory Operations
  name: Oracle WebLogic Server Foreign Connection Factory API
  slug: oracle-weblogic-foreign-connection-factory-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Foreign Destination Operations
  name: Oracle WebLogic Server Foreign Destination API
  slug: oracle-weblogic-foreign-destination-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Foreign JNDI Link Operations
  name: Oracle WebLogic Server Foreign JNDI Link API
  slug: oracle-weblogic-foreign-jndi-link-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Foreign JNDI Provider Operations
  name: Oracle WebLogic Server Foreign JNDI Provider API
  slug: oracle-weblogic-foreign-jndi-provider-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Foreign Server Operations
  name: Oracle WebLogic Server Foreign Server API
  slug: oracle-weblogic-foreign-server-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Group Params Operations
  name: Oracle WebLogic Server Group Params API
  slug: oracle-weblogic-group-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Gzip Compression Operations
  name: Oracle WebLogic Server Gzip Compression API
  slug: oracle-weblogic-gzip-compression-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Health Score scoped Health Score Operations
  name: Oracle WebLogic Server Health Score/Health Score API
  slug: oracle-weblogic-health-score-health-score-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Health Score ] scoped Health Score Operations'
  name: Oracle WebLogic Server Health Score/Server Templates/Health Score API
  slug: oracle-weblogic-health-score-server-templates-health-score-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Health Score ] scoped Health Score Operations'
  name: Oracle WebLogic Server Health Score/Servers/Health Score API
  slug: oracle-weblogic-health-score-servers-health-score-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Http2 Config Operations
  name: Oracle WebLogic Server Http2 Config API
  slug: oracle-weblogic-http2-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / IIOP ] scoped IIOP Operations'
  name: Oracle WebLogic Server IIOP/Server Templates/IIOP API
  slug: oracle-weblogic-iiop-server-templates-iiop-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / IIOP ] scoped IIOP Operations'
  name: Oracle WebLogic Server IIOP/Servers/IIOP API
  slug: oracle-weblogic-iiop-servers-iiop-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Interceptor Operations
  name: Oracle WebLogic Server Interceptor API
  slug: oracle-weblogic-interceptor-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Interceptors Operations
  name: Oracle WebLogic Server Interceptors API
  slug: oracle-weblogic-interceptors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JASPIC Operations
  name: Oracle WebLogic Server JASPIC API
  slug: oracle-weblogic-jaspic-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Connection Pool Params Operations
  name: Oracle WebLogic Server JDBC Connection Pool Params API
  slug: oracle-weblogic-jdbc-connection-pool-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Data Source Operations
  name: Oracle WebLogic Server JDBC Data Source API
  slug: oracle-weblogic-jdbc-data-source-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Data Source Params Operations
  name: Oracle WebLogic Server JDBC Data Source Params API
  slug: oracle-weblogic-jdbc-data-source-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Driver Params Operations
  name: Oracle WebLogic Server JDBC Driver Params API
  slug: oracle-weblogic-jdbc-driver-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Oracle Params Operations
  name: Oracle WebLogic Server JDBC Oracle Params API
  slug: oracle-weblogic-jdbc-oracle-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / JDBC Resource / Internal Properties ] scoped JDBC Properties Operations'
  name: Oracle WebLogic Server JDBC Properties/JDBC System Resources/JDBC Resource/Internal Properties API
  slug: oracle-weblogic-jdbc-properties-jdbc-system-resources-jdbc-resource-internal-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / JDBC Resource / JDBC Driver Params / Properties ] scoped JDBC Properties Operations'
  name: Oracle WebLogic Server JDBC Properties/JDBC System Resources/JDBC Resource/JDBC Driver Params/Properties API
  slug: oracle-weblogic-jdbc-properties-jdbc-system-resources-jdbc-resource-jdbc-driver-params-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / JDBC Resource / Internal Properties / Properties ] scoped JDBC Property Operations'
  name: Oracle WebLogic Server JDBC Property/JDBC System Resources/JDBC Resource/Internal Properties/Properties API
  slug: oracle-weblogic-jdbc-property-jdbc-system-resources-jdbc-resource-internal-properties-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / JDBC Resource / JDBC Driver Params / Properties / Properties ] scoped JDBC Property Operations'
  name: Oracle WebLogic Server JDBC Property/JDBC System Resources/JDBC Resource/JDBC Driver Params/Properties/Properties API
  slug: oracle-weblogic-jdbc-property-jdbc-system-resources-jdbc-resource-jdbc-driver-params-properties-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC Store Operations
  name: Oracle WebLogic Server JDBC Store API
  slug: oracle-weblogic-jdbc-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBC System Resource Operations
  name: Oracle WebLogic Server JDBC System Resource API
  slug: oracle-weblogic-jdbc-system-resource-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JDBCXA Params Operations
  name: Oracle WebLogic Server JDBCXA Params API
  slug: oracle-weblogic-jdbcxa-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMS Bridge Destination Operations
  name: Oracle WebLogic Server JMS Bridge Destination API
  slug: oracle-weblogic-jms-bridge-destination-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMS Connection Factory Operations
  name: Oracle WebLogic Server JMS Connection Factory API
  slug: oracle-weblogic-jms-connection-factory-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMS Message Log File Operations
  name: Oracle WebLogic Server JMS Message Log File API
  slug: oracle-weblogic-jms-message-log-file-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMS Server Operations
  name: Oracle WebLogic Server JMS Server API
  slug: oracle-weblogic-jms-server-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMS System Resource Operations
  name: Oracle WebLogic Server JMS System Resource API
  slug: oracle-weblogic-jms-system-resource-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMSSAF Message Log File Operations
  name: Oracle WebLogic Server JMSSAF Message Log File API
  slug: oracle-weblogic-jmssaf-message-log-file-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JMX Operations
  name: Oracle WebLogic Server JMX API
  slug: oracle-weblogic-jmx-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Jolt Connection Pool Operations
  name: Oracle WebLogic Server Jolt Connection Pool API
  slug: oracle-weblogic-jolt-connection-pool-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JPA Operations
  name: Oracle WebLogic Server JPA API
  slug: oracle-weblogic-jpa-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JTA Operations
  name: Oracle WebLogic Server JTA API
  slug: oracle-weblogic-jta-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: JTA Cluster Operations
  name: Oracle WebLogic Server JTA Cluster API
  slug: oracle-weblogic-jta-cluster-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / JTA Migratable Target ] scoped JTA Migratable Target Operations'
  name: Oracle WebLogic Server JTA Migratable Target/Server Templates/JTA Migratable Target API
  slug: oracle-weblogic-jta-migratable-target-server-templates-jta-migratable-target-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / JTA Migratable Target ] scoped JTA Migratable Target Operations'
  name: Oracle WebLogic Server JTA Migratable Target/Servers/JTA Migratable Target API
  slug: oracle-weblogic-jta-migratable-target-servers-jta-migratable-target-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Clusters / JTA Cluster / JTA Remote Domains ] scoped JTA Remote Domain Operations'
  name: Oracle WebLogic Server JTA Remote Domain/Clusters/JTA Cluster/JTA Remote Domains API
  slug: oracle-weblogic-jta-remote-domain-clusters-jta-cluster-jta-remote-domains-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JTA / JTA Remote Domains ] scoped JTA Remote Domain Operations'
  name: Oracle WebLogic Server JTA Remote Domain/JTA/JTA Remote Domains API
  slug: oracle-weblogic-jta-remote-domain-jta-jta-remote-domains-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Lib Deployment Runtime Operations
  name: Oracle WebLogic Server Lib Deployment Runtime API
  slug: oracle-weblogic-lib-deployment-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Internal Libraries scoped Library Operations
  name: Oracle WebLogic Server Library/Internal Libraries API
  slug: oracle-weblogic-library-internal-libraries-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Libraries scoped Library Operations
  name: Oracle WebLogic Server Library/Libraries API
  slug: oracle-weblogic-library-libraries-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Lifecycle Manager Config Operations
  name: Oracle WebLogic Server Lifecycle Manager Config API
  slug: oracle-weblogic-lifecycle-manager-config-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Lifecycle Manager End Point Operations
  name: Oracle WebLogic Server Lifecycle Manager End Point API
  slug: oracle-weblogic-lifecycle-manager-end-point-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Load Balancing Params Operations
  name: Oracle WebLogic Server Load Balancing Params API
  slug: oracle-weblogic-load-balancing-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Log Filter Operations
  name: Oracle WebLogic Server Log Filter API
  slug: oracle-weblogic-log-filter-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Log scoped Log Operations
  name: Oracle WebLogic Server Log/Log API
  slug: oracle-weblogic-log-log-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Log Runtime Actions
  name: Oracle WebLogic Server Log Runtime/Actions API
  slug: oracle-weblogic-log-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Log Runtime Operations
  name: Oracle WebLogic Server Log Runtime API
  slug: oracle-weblogic-log-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Log ] scoped Log Operations'
  name: Oracle WebLogic Server Log/Server Templates/Log API
  slug: oracle-weblogic-log-server-templates-log-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Log ] scoped Log Operations'
  name: Oracle WebLogic Server Log/Servers/Log API
  slug: oracle-weblogic-log-servers-log-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Machine Operations
  name: Oracle WebLogic Server Machine API
  slug: oracle-weblogic-machine-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Mail Session Operations
  name: Oracle WebLogic Server Mail Session API
  slug: oracle-weblogic-mail-session-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Executor Service Operations
  name: Oracle WebLogic Server Managed Executor Service API
  slug: oracle-weblogic-managed-executor-service-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Executor Service Template Operations
  name: Oracle WebLogic Server Managed Executor Service Template API
  slug: oracle-weblogic-managed-executor-service-template-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Scheduled Executor Service Operations
  name: Oracle WebLogic Server Managed Scheduled Executor Service API
  slug: oracle-weblogic-managed-scheduled-executor-service-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Scheduled Executor Service Template Operations
  name: Oracle WebLogic Server Managed Scheduled Executor Service Template API
  slug: oracle-weblogic-managed-scheduled-executor-service-template-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Thread Factory Operations
  name: Oracle WebLogic Server Managed Thread Factory API
  slug: oracle-weblogic-managed-thread-factory-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Managed Thread Factory Template Operations
  name: Oracle WebLogic Server Managed Thread Factory Template API
  slug: oracle-weblogic-managed-thread-factory-template-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: The Management API from Oracle WebLogic Server — 105 operation(s) for management.
  name: Oracle WebLogic Server Management API
  slug: oracle-weblogic-management-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Max Threads Constraint Operations
  name: Oracle WebLogic Server Max Threads Constraint API
  slug: oracle-weblogic-max-threads-constraint-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Message Driven Control EJB Runtime Actions
  name: Oracle WebLogic Server Message Driven Control EJB Runtime/Actions API
  slug: oracle-weblogic-message-driven-control-ejb-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Message Driven Control EJB Runtime Operations
  name: Oracle WebLogic Server Message Driven Control EJB Runtime API
  slug: oracle-weblogic-message-driven-control-ejb-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Queues / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/Queues/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-queues-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / SAF Imported Destinations / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/SAF Imported Destinations/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-saf-imported-destinations-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / SAF Imported Destinations / SAF Queues / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/SAF Imported Destinations/SAF Queues/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-saf-imported-destinations-saf-queues-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / SAF Imported Destinations / SAF Topics / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/SAF Imported Destinations/SAF Topics/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-saf-imported-destinations-saf-topics-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/Templates/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-templates-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/Topics/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-topics-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Queues / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/Uniform Distributed Queues/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-uniform-distributed-queues-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Message Logging Params ] scoped Message Logging Params Operations'
  name: Oracle WebLogic Server Message Logging Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Message Logging Params API
  slug: oracle-weblogic-message-logging-params-jms-system-resources-jms-resource-uniform-distributed-topics-message-logging-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Messaging Bridge Operations
  name: Oracle WebLogic Server Messaging Bridge API
  slug: oracle-weblogic-messaging-bridge-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Migratable Service Coordinator Runtime Actions
  name: Oracle WebLogic Server Migratable Service Coordinator Runtime/Actions API
  slug: oracle-weblogic-migratable-service-coordinator-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Migratable Service Coordinator Runtime Operations
  name: Oracle WebLogic Server Migratable Service Coordinator Runtime API
  slug: oracle-weblogic-migratable-service-coordinator-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Migratable Target Operations
  name: Oracle WebLogic Server Migratable Target API
  slug: oracle-weblogic-migratable-target-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Migration Data Runtime Operations
  name: Oracle WebLogic Server Migration Data Runtime API
  slug: oracle-weblogic-migration-data-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Min Threads Constraint Operations
  name: Oracle WebLogic Server Min Threads Constraint API
  slug: oracle-weblogic-min-threads-constraint-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Multicast ] scoped Multicast Params Operations'
  name: Oracle WebLogic Server Multicast Params/JMS System Resources/JMS Resource/Templates/Multicast API
  slug: oracle-weblogic-multicast-params-jms-system-resources-jms-resource-templates-multicast-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Multicast ] scoped Multicast Params Operations'
  name: Oracle WebLogic Server Multicast Params/JMS System Resources/JMS Resource/Topics/Multicast API
  slug: oracle-weblogic-multicast-params-jms-system-resources-jms-resource-topics-multicast-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Multicast ] scoped Multicast Params Operations'
  name: Oracle WebLogic Server Multicast Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Multicast API
  slug: oracle-weblogic-multicast-params-jms-system-resources-jms-resource-uniform-distributed-topics-multicast-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Network Access Points ] scoped Network Access Point Operations'
  name: Oracle WebLogic Server Network Access Point/Server Templates/Network Access Points API
  slug: oracle-weblogic-network-access-point-server-templates-network-access-points-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Network Access Points ] scoped Network Access Point Operations'
  name: Oracle WebLogic Server Network Access Point/Servers/Network Access Points API
  slug: oracle-weblogic-network-access-point-servers-network-access-points-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Node Manager Operations
  name: Oracle WebLogic Server Node Manager API
  slug: oracle-weblogic-node-manager-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Node Manager Runtime Operations
  name: Oracle WebLogic Server Node Manager Runtime API
  slug: oracle-weblogic-node-manager-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Optional Feature Operations
  name: Oracle WebLogic Server Optional Feature API
  slug: oracle-weblogic-optional-feature-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Optional Feature Deployment Operations
  name: Oracle WebLogic Server Optional Feature Deployment API
  slug: oracle-weblogic-optional-feature-deployment-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Osgi Framework Operations
  name: Oracle WebLogic Server Osgi Framework API
  slug: oracle-weblogic-osgi-framework-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Clusters / Overload Protection ] scoped Overload Protection Operations'
  name: Oracle WebLogic Server Overload Protection/Clusters/Overload Protection API
  slug: oracle-weblogic-overload-protection-clusters-overload-protection-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Overload Protection ] scoped Overload Protection Operations'
  name: Oracle WebLogic Server Overload Protection/Server Templates/Overload Protection API
  slug: oracle-weblogic-overload-protection-server-templates-overload-protection-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Overload Protection ] scoped Overload Protection Operations'
  name: Oracle WebLogic Server Overload Protection/Servers/Overload Protection API
  slug: oracle-weblogic-overload-protection-servers-overload-protection-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Parameter Operations
  name: Oracle WebLogic Server Parameter API
  slug: oracle-weblogic-parameter-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Password Validator Operations
  name: Oracle WebLogic Server Password Validator API
  slug: oracle-weblogic-password-validator-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Path Service Operations
  name: Oracle WebLogic Server Path Service API
  slug: oracle-weblogic-path-service-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Property Operations
  name: Oracle WebLogic Server Property API
  slug: oracle-weblogic-property-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Queue Operations
  name: Oracle WebLogic Server Queue API
  slug: oracle-weblogic-queue-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Quota Operations
  name: Oracle WebLogic Server Quota API
  slug: oracle-weblogic-quota-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: RDBMS Security Store Operations
  name: Oracle WebLogic Server RDBMS Security Store API
  slug: oracle-weblogic-rdbms-security-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Realm Operations
  name: Oracle WebLogic Server Realm API
  slug: oracle-weblogic-realm-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Remote Console Helper Operations
  name: Oracle WebLogic Server Remote Console Helper API
  slug: oracle-weblogic-remote-console-helper-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Self Tuning / Context Request Classes / Context Cases / Response Time Request Class ] scoped Response Time Request Class Operations'
  name: Oracle WebLogic Server Response Time Request Class/Self Tuning/Context Request Classes/Context Cases/Response Time Request Class API
  slug: oracle-weblogic-response-time-request-class-self-tuning-context-request-classes-context-cases-response-time-request-class-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Self Tuning / Response Time Request Classes ] scoped Response Time Request Class Operations'
  name: Oracle WebLogic Server Response Time Request Class/Self Tuning/Response Time Request Classes API
  slug: oracle-weblogic-response-time-request-class-self-tuning-response-time-request-classes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Restful Management Services Operations
  name: Oracle WebLogic Server Restful Management Services API
  slug: oracle-weblogic-restful-management-services-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Role Mapper Operations
  name: Oracle WebLogic Server Role Mapper API
  slug: oracle-weblogic-role-mapper-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Rollout Service Runtime Actions
  name: Oracle WebLogic Server Rollout Service Runtime/Actions API
  slug: oracle-weblogic-rollout-service-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Rollout Service Runtime Operations
  name: Oracle WebLogic Server Rollout Service Runtime API
  slug: oracle-weblogic-rollout-service-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Agent Operations
  name: Oracle WebLogic Server SAF Agent API
  slug: oracle-weblogic-saf-agent-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Error Handling Operations
  name: Oracle WebLogic Server SAF Error Handling API
  slug: oracle-weblogic-saf-error-handling-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Imported Destinations Operations
  name: Oracle WebLogic Server SAF Imported Destinations API
  slug: oracle-weblogic-saf-imported-destinations-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Login Context Operations
  name: Oracle WebLogic Server SAF Login Context API
  slug: oracle-weblogic-saf-login-context-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Queue Operations
  name: Oracle WebLogic Server SAF Queue API
  slug: oracle-weblogic-saf-queue-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Remote Context Operations
  name: Oracle WebLogic Server SAF Remote Context API
  slug: oracle-weblogic-saf-remote-context-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SAF Topic Operations
  name: Oracle WebLogic Server SAF Topic API
  slug: oracle-weblogic-saf-topic-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Scaling Task Runtime Actions
  name: Oracle WebLogic Server Scaling Task Runtime/Actions API
  slug: oracle-weblogic-scaling-task-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Scaling Task Runtime Operations
  name: Oracle WebLogic Server Scaling Task Runtime API
  slug: oracle-weblogic-scaling-task-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Secure Mode Operations
  name: Oracle WebLogic Server Secure Mode API
  slug: oracle-weblogic-secure-mode-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Security Configuration Operations
  name: Oracle WebLogic Server Security Configuration API
  slug: oracle-weblogic-security-configuration-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Security Params Operations
  name: Oracle WebLogic Server Security Params API
  slug: oracle-weblogic-security-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Self Tuning Operations
  name: Oracle WebLogic Server Self Tuning API
  slug: oracle-weblogic-self-tuning-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Operations
  name: Oracle WebLogic Server Server API
  slug: oracle-weblogic-server-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Server Debug ] scoped Server Debug Operations'
  name: Oracle WebLogic Server Server Debug/Server Templates/Server Debug API
  slug: oracle-weblogic-server-debug-server-templates-server-debug-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Server Debug ] scoped Server Debug Operations'
  name: Oracle WebLogic Server Server Debug/Servers/Server Debug API
  slug: oracle-weblogic-server-debug-servers-server-debug-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Clusters / Overload Protection / Server Failure Trigger ] scoped Server Failure Trigger Operations'
  name: Oracle WebLogic Server Server Failure Trigger/Clusters/Overload Protection/Server Failure Trigger API
  slug: oracle-weblogic-server-failure-trigger-clusters-overload-protection-server-failure-trigger-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Overload Protection / Server Failure Trigger ] scoped Server Failure Trigger Operations'
  name: Oracle WebLogic Server Server Failure Trigger/Server Templates/Overload Protection/Server Failure Trigger API
  slug: oracle-weblogic-server-failure-trigger-server-templates-overload-protection-server-failure-trigger-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Overload Protection / Server Failure Trigger ] scoped Server Failure Trigger Operations'
  name: Oracle WebLogic Server Server Failure Trigger/Servers/Overload Protection/Server Failure Trigger API
  slug: oracle-weblogic-server-failure-trigger-servers-overload-protection-server-failure-trigger-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Life Cycle Runtime Actions
  name: Oracle WebLogic Server Server Life Cycle Runtime/Actions API
  slug: oracle-weblogic-server-life-cycle-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Life Cycle Runtime Operations
  name: Oracle WebLogic Server Server Life Cycle Runtime API
  slug: oracle-weblogic-server-life-cycle-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Life Cycle Task Runtime Actions
  name: Oracle WebLogic Server Server Life Cycle Task Runtime/Actions API
  slug: oracle-weblogic-server-life-cycle-task-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Life Cycle Task Runtime Operations
  name: Oracle WebLogic Server Server Life Cycle Task Runtime API
  slug: oracle-weblogic-server-life-cycle-task-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Server Start ] scoped Server Start Operations'
  name: Oracle WebLogic Server Server Start/Server Templates/Server Start API
  slug: oracle-weblogic-server-start-server-templates-server-start-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Server Start ] scoped Server Start Operations'
  name: Oracle WebLogic Server Server Start/Servers/Server Start API
  slug: oracle-weblogic-server-start-servers-server-start-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Server Template Operations
  name: Oracle WebLogic Server Server Template API
  slug: oracle-weblogic-server-template-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Service Migration Data Runtime Operations
  name: Oracle WebLogic Server Service Migration Data Runtime API
  slug: oracle-weblogic-service-migration-data-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Shutdown Class Operations
  name: Oracle WebLogic Server Shutdown Class API
  slug: oracle-weblogic-shutdown-class-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Single Sign On Services ] scoped Single Sign On Services Operations'
  name: Oracle WebLogic Server Single Sign On Services/Server Templates/Single Sign On Services API
  slug: oracle-weblogic-single-sign-on-services-server-templates-single-sign-on-services-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Single Sign On Services ] scoped Single Sign On Services Operations'
  name: Oracle WebLogic Server Single Sign On Services/Servers/Single Sign On Services API
  slug: oracle-weblogic-single-sign-on-services-servers-single-sign-on-services-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Singleton Service Operations
  name: Oracle WebLogic Server Singleton Service API
  slug: oracle-weblogic-singleton-service-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SNMP Agent Operations
  name: Oracle WebLogic Server SNMP Agent API
  slug: oracle-weblogic-snmp-agent-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SNMP Agent Deployment Operations
  name: Oracle WebLogic Server SNMP Agent Deployment API
  slug: oracle-weblogic-snmp-agent-deployment-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SNMP Agent Runtime Actions
  name: Oracle WebLogic Server SNMP Agent Runtime/Actions API
  slug: oracle-weblogic-snmp-agent-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: SNMP Agent Runtime Operations
  name: Oracle WebLogic Server SNMP Agent Runtime API
  slug: oracle-weblogic-snmp-agent-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Attribute Changes ] scoped SNMP Attribute Change Operations'
  name: Oracle WebLogic Server SNMP Attribute Change/SNMP Agent Deployments/SNMP Attribute Changes API
  slug: oracle-weblogic-snmp-attribute-change-snmp-agent-deployments-snmp-attribute-changes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Attribute Changes ] scoped SNMP Attribute Change Operations'
  name: Oracle WebLogic Server SNMP Attribute Change/SNMP Agent/SNMP Attribute Changes API
  slug: oracle-weblogic-snmp-attribute-change-snmp-agent-snmp-attribute-changes-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Counter Monitors ] scoped SNMP Counter Monitor Operations'
  name: Oracle WebLogic Server SNMP Counter Monitor/SNMP Agent Deployments/SNMP Counter Monitors API
  slug: oracle-weblogic-snmp-counter-monitor-snmp-agent-deployments-snmp-counter-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Counter Monitors ] scoped SNMP Counter Monitor Operations'
  name: Oracle WebLogic Server SNMP Counter Monitor/SNMP Agent/SNMP Counter Monitors API
  slug: oracle-weblogic-snmp-counter-monitor-snmp-agent-snmp-counter-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Gauge Monitors ] scoped SNMP Gauge Monitor Operations'
  name: Oracle WebLogic Server SNMP Gauge Monitor/SNMP Agent Deployments/SNMP Gauge Monitors API
  slug: oracle-weblogic-snmp-gauge-monitor-snmp-agent-deployments-snmp-gauge-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Gauge Monitors ] scoped SNMP Gauge Monitor Operations'
  name: Oracle WebLogic Server SNMP Gauge Monitor/SNMP Agent/SNMP Gauge Monitors API
  slug: oracle-weblogic-snmp-gauge-monitor-snmp-agent-snmp-gauge-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Log Filters ] scoped SNMP Log Filter Operations'
  name: Oracle WebLogic Server SNMP Log Filter/SNMP Agent Deployments/SNMP Log Filters API
  slug: oracle-weblogic-snmp-log-filter-snmp-agent-deployments-snmp-log-filters-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Log Filters ] scoped SNMP Log Filter Operations'
  name: Oracle WebLogic Server SNMP Log Filter/SNMP Agent/SNMP Log Filters API
  slug: oracle-weblogic-snmp-log-filter-snmp-agent-snmp-log-filters-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Proxies ] scoped SNMP Proxy Operations'
  name: Oracle WebLogic Server SNMP Proxy/SNMP Agent Deployments/SNMP Proxies API
  slug: oracle-weblogic-snmp-proxy-snmp-agent-deployments-snmp-proxies-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Proxies ] scoped SNMP Proxy Operations'
  name: Oracle WebLogic Server SNMP Proxy/SNMP Agent/SNMP Proxies API
  slug: oracle-weblogic-snmp-proxy-snmp-agent-snmp-proxies-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP String Monitors ] scoped SNMP String Monitor Operations'
  name: Oracle WebLogic Server SNMP String Monitor/SNMP Agent Deployments/SNMP String Monitors API
  slug: oracle-weblogic-snmp-string-monitor-snmp-agent-deployments-snmp-string-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP String Monitors ] scoped SNMP String Monitor Operations'
  name: Oracle WebLogic Server SNMP String Monitor/SNMP Agent/SNMP String Monitors API
  slug: oracle-weblogic-snmp-string-monitor-snmp-agent-snmp-string-monitors-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent Deployments / SNMP Trap Destinations ] scoped SNMP Trap Destination Operations'
  name: Oracle WebLogic Server SNMP Trap Destination/SNMP Agent Deployments/SNMP Trap Destinations API
  slug: oracle-weblogic-snmp-trap-destination-snmp-agent-deployments-snmp-trap-destinations-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ SNMP Agent / SNMP Trap Destinations ] scoped SNMP Trap Destination Operations'
  name: Oracle WebLogic Server SNMP Trap Destination/SNMP Agent/SNMP Trap Destinations API
  slug: oracle-weblogic-snmp-trap-destination-snmp-agent-snmp-trap-destinations-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / SSL ] scoped SSL Operations'
  name: Oracle WebLogic Server SSL/Server Templates/SSL API
  slug: oracle-weblogic-ssl-server-templates-ssl-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / SSL ] scoped SSL Operations'
  name: Oracle WebLogic Server SSL/Servers/SSL API
  slug: oracle-weblogic-ssl-servers-ssl-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Startup Class Operations
  name: Oracle WebLogic Server Startup Class API
  slug: oracle-weblogic-startup-class-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ App Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/App Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-app-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ App Deployments / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/App Deployments/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-app-deployments-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Coherence Cluster System Resources / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Coherence Cluster System Resources/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-coherence-cluster-system-resources-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Coherence Cluster System Resources / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Coherence Cluster System Resources/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-coherence-cluster-system-resources-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Custom Resources / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Custom Resources/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-custom-resources-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Custom Resources / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Custom Resources/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-custom-resources-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ DB Client Data Directories / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/DB Client Data Directories/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-db-client-data-directories-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ DB Client Data Directories / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/DB Client Data Directories/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-db-client-data-directories-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Internal App Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Internal App Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-internal-app-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Internal App Deployments / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Internal App Deployments/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-internal-app-deployments-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Internal Libraries / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Internal Libraries/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-internal-libraries-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Internal Libraries / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Internal Libraries/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-internal-libraries-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/JDBC System Resources/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-jdbc-system-resources-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JDBC System Resources / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/JDBC System Resources/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-jdbc-system-resources-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/JMS System Resources/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-jms-system-resources-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/JMS System Resources/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-jms-system-resources-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Libraries / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Libraries/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-libraries-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Libraries / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/Libraries/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-libraries-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ WLDF System Resources / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/WLDF System Resources/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-wldf-system-resources-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ WLDF System Resources / Sub Deployments / Sub Deployments ] scoped Sub Deployment Operations'
  name: Oracle WebLogic Server Sub Deployment/WLDF System Resources/Sub Deployments/Sub Deployments API
  slug: oracle-weblogic-sub-deployment-wldf-system-resources-sub-deployments-sub-deployments-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Operations
  name: Oracle WebLogic Server System Component API
  slug: oracle-weblogic-system-component-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Configuration Operations
  name: Oracle WebLogic Server System Component Configuration API
  slug: oracle-weblogic-system-component-configuration-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Life Cycle Runtime Actions
  name: Oracle WebLogic Server System Component Life Cycle Runtime/Actions API
  slug: oracle-weblogic-system-component-life-cycle-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Life Cycle Runtime Operations
  name: Oracle WebLogic Server System Component Life Cycle Runtime API
  slug: oracle-weblogic-system-component-life-cycle-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Life Cycle Task Runtime Actions
  name: Oracle WebLogic Server System Component Life Cycle Task Runtime/Actions API
  slug: oracle-weblogic-system-component-life-cycle-task-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Life Cycle Task Runtime Operations
  name: Oracle WebLogic Server System Component Life Cycle Task Runtime API
  slug: oracle-weblogic-system-component-life-cycle-task-runtime-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: System Component Start Operations
  name: Oracle WebLogic Server System Component Start API
  slug: oracle-weblogic-system-component-start-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Elastic Service Manager Runtime / Scaling Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Elastic Service Manager Runtime/Scaling Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-elastic-service-manager-runtime-scaling-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Elastic Service Manager Runtime / Scaling Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Elastic Service Manager Runtime/Scaling Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-elastic-service-manager-runtime-scaling-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Elastic Service Manager Runtime / Scaling Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Elastic Service Manager Runtime/Scaling Tasks/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-elastic-service-manager-runtime-scaling-tasks-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Elastic Service Manager Runtime / Scaling Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Elastic Service Manager Runtime/Scaling Tasks/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-elastic-service-manager-runtime-scaling-tasks-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/All Workflows/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-all-workflows-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/All Workflows/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-all-workflows-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/All Workflows/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-all-workflows-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/All Workflows/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-all-workflows-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Inactive Workflows/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-inactive-workflows-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Inactive Workflows/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-inactive-workflows-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Inactive Workflows/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-inactive-workflows-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Inactive Workflows/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-inactive-workflows-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Stopped Workflows/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-stopped-workflows-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Stopped Workflows/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-stopped-workflows-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Stopped Workflows/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-rollout-service-stopped-workflows-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Rollout Service/Stopped Workflows/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-rollout-service-stopped-workflows-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Life Cycle Runtimes / Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Server Life Cycle Runtimes/Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-server-life-cycle-runtimes-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Life Cycle Runtimes / Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Server Life Cycle Runtimes/Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-server-life-cycle-runtimes-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Life Cycle Runtimes / Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/Server Life Cycle Runtimes/Tasks/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-server-life-cycle-runtimes-tasks-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Life Cycle Runtimes / Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/Server Life Cycle Runtimes/Tasks/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-server-life-cycle-runtimes-tasks-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ System Component Life Cycle Runtimes / Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/System Component Life Cycle Runtimes/Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-system-component-life-cycle-runtimes-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ System Component Life Cycle Runtimes / Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/System Component Life Cycle Runtimes/Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-system-component-life-cycle-runtimes-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ System Component Life Cycle Runtimes / Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Actions'
  name: Oracle WebLogic Server Task Runtime/System Component Life Cycle Runtimes/Tasks/Sub Tasks/Sub Tasks/Actions API
  slug: oracle-weblogic-task-runtime-system-component-life-cycle-runtimes-tasks-sub-tasks-sub-tasks-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ System Component Life Cycle Runtimes / Tasks / Sub Tasks / Sub Tasks ] scoped Task Runtime Operations'
  name: Oracle WebLogic Server Task Runtime/System Component Life Cycle Runtimes/Tasks/Sub Tasks/Sub Tasks API
  slug: oracle-weblogic-task-runtime-system-component-life-cycle-runtimes-tasks-sub-tasks-sub-tasks-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Template Actions
  name: Oracle WebLogic Server Template/Actions API
  slug: oracle-weblogic-template-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Template Operations
  name: Oracle WebLogic Server Template API
  slug: oracle-weblogic-template-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Queues / Thresholds ] scoped Threshold Params Operations'
  name: Oracle WebLogic Server Threshold Params/JMS System Resources/JMS Resource/Queues/Thresholds API
  slug: oracle-weblogic-threshold-params-jms-system-resources-jms-resource-queues-thresholds-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Thresholds ] scoped Threshold Params Operations'
  name: Oracle WebLogic Server Threshold Params/JMS System Resources/JMS Resource/Templates/Thresholds API
  slug: oracle-weblogic-threshold-params-jms-system-resources-jms-resource-templates-thresholds-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Thresholds ] scoped Threshold Params Operations'
  name: Oracle WebLogic Server Threshold Params/JMS System Resources/JMS Resource/Topics/Thresholds API
  slug: oracle-weblogic-threshold-params-jms-system-resources-jms-resource-topics-thresholds-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Queues / Thresholds ] scoped Threshold Params Operations'
  name: Oracle WebLogic Server Threshold Params/JMS System Resources/JMS Resource/Uniform Distributed Queues/Thresholds API
  slug: oracle-weblogic-threshold-params-jms-system-resources-jms-resource-uniform-distributed-queues-thresholds-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Thresholds ] scoped Threshold Params Operations'
  name: Oracle WebLogic Server Threshold Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Thresholds API
  slug: oracle-weblogic-threshold-params-jms-system-resources-jms-resource-uniform-distributed-topics-thresholds-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Topic Operations
  name: Oracle WebLogic Server Topic API
  slug: oracle-weblogic-topic-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Templates / Topic Subscription Params ] scoped Topic Subscription Params Operations'
  name: Oracle WebLogic Server Topic Subscription Params/JMS System Resources/JMS Resource/Templates/Topic Subscription Params API
  slug: oracle-weblogic-topic-subscription-params-jms-system-resources-jms-resource-templates-topic-subscription-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Topics / Topic Subscription Params ] scoped Topic Subscription Params Operations'
  name: Oracle WebLogic Server Topic Subscription Params/JMS System Resources/JMS Resource/Topics/Topic Subscription Params API
  slug: oracle-weblogic-topic-subscription-params-jms-system-resources-jms-resource-topics-topic-subscription-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ JMS System Resources / JMS Resource / Uniform Distributed Topics / Topic Subscription Params ] scoped Topic Subscription Params Operations'
  name: Oracle WebLogic Server Topic Subscription Params/JMS System Resources/JMS Resource/Uniform Distributed Topics/Topic Subscription Params API
  slug: oracle-weblogic-topic-subscription-params-jms-system-resources-jms-resource-uniform-distributed-topics-topic-subscription-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Transaction Log JDBC Store ] scoped Transaction Log JDBC Store Operations'
  name: Oracle WebLogic Server Transaction Log JDBC Store/Server Templates/Transaction Log JDBC Store API
  slug: oracle-weblogic-transaction-log-jdbc-store-server-templates-transaction-log-jdbc-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Transaction Log JDBC Store ] scoped Transaction Log JDBC Store Operations'
  name: Oracle WebLogic Server Transaction Log JDBC Store/Servers/Transaction Log JDBC Store API
  slug: oracle-weblogic-transaction-log-jdbc-store-servers-transaction-log-jdbc-store-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Transaction Params Operations
  name: Oracle WebLogic Server Transaction Params API
  slug: oracle-weblogic-transaction-params-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Uniform Distributed Queue Operations
  name: Oracle WebLogic Server Uniform Distributed Queue API
  slug: oracle-weblogic-uniform-distributed-queue-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Uniform Distributed Topic Operations
  name: Oracle WebLogic Server Uniform Distributed Topic API
  slug: oracle-weblogic-uniform-distributed-topic-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: User Lockout Manager Operations
  name: Oracle WebLogic Server User Lockout Manager API
  slug: oracle-weblogic-user-lockout-manager-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Version Operations
  name: Oracle WebLogic Server Version API
  slug: oracle-weblogic-version-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Virtual Host Operations
  name: Oracle WebLogic Server Virtual Host API
  slug: oracle-weblogic-virtual-host-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Server Diagnostic Config / WLDF Builtin System Resource Descriptor Bean / Watch Notification / Actions ] scoped WLDF Action Operations'
  name: Oracle WebLogic Server WLDF Action/Server Templates/Server Diagnostic Config/WLDF Builtin System Resource Descriptor Bean/Watch Notification/Actions API
  slug: oracle-weblogic-wldf-action-server-templates-server-diagnostic-config-wldf-builtin-system-resource-descriptor-bean-watch-notification-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Servers / Server Diagnostic Config / WLDF Builtin System Resource Descriptor Bean / Watch Notification / Actions ] scoped WLDF Action Operations'
  name: Oracle WebLogic Server WLDF Action/Servers/Server Diagnostic Config/WLDF Builtin System Resource Descriptor Bean/Watch Notification/Actions API
  slug: oracle-weblogic-wldf-action-servers-server-diagnostic-config-wldf-builtin-system-resource-descriptor-bean-watch-notification-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ WLDF System Resources / WLDF Resource / Watch Notification / Actions ] scoped WLDF Action Operations'
  name: Oracle WebLogic Server WLDF Action/WLDF System Resources/WLDF Resource/Watch Notification/Actions API
  slug: oracle-weblogic-wldf-action-wldf-system-resources-wldf-resource-watch-notification-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Server Templates / Server Diagnostic Config / WLDF Builtin System Resource Descriptor Bean / Watch Notification / Actions / Array Properties ] scoped WLDF Array Property Operations'
  name: Oracle WebLogic Server WLDF Array Property/Server Templates/Server Diagnostic Config/WLDF Builtin System Resource Descriptor Bean/Watch Notification/Actions/Array Properties API
  slug: oracle-weblogic-wldf-array-property-server-templates-server-diagnostic-config-wldf-builtin-system-resource-descriptor-bean-watch-notification-actions-array-properties-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows ] scoped Workflow Task Runtime Actions'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/All Workflows/Actions API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-all-workflows-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / All Workflows ] scoped Workflow Task Runtime Operations'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/All Workflows API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-all-workflows-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows ] scoped Workflow Task Runtime Actions'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/Inactive Workflows/Actions API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-inactive-workflows-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Inactive Workflows ] scoped Workflow Task Runtime Operations'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/Inactive Workflows API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-inactive-workflows-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows ] scoped Workflow Task Runtime Actions'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/Stopped Workflows/Actions API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-stopped-workflows-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: '[ Rollout Service / Stopped Workflows ] scoped Workflow Task Runtime Operations'
  name: Oracle WebLogic Server Workflow Task Runtime/Rollout Service/Stopped Workflows API
  slug: oracle-weblogic-workflow-task-runtime-rollout-service-stopped-workflows-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Wsee Policy Subject Manager Runtime Actions
  name: Oracle WebLogic Server Wsee Policy Subject Manager Runtime/Actions API
  slug: oracle-weblogic-wsee-policy-subject-manager-runtime-actions-api
- baseURL: https://{host}:{port}/management/weblogic/latest
  baseurl_source: declared
  description: Wsee Policy Subject Manager Runtime Operations
  name: Oracle WebLogic Server Wsee Policy Subject Manager Runtime API
  slug: oracle-weblogic-wsee-policy-subject-manager-runtime-api
artifact_total: 517
collections:
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment API
  slug: open-oracle-weblogic-application-deployment-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Application Deployments API
  slug: open-oracle-weblogic-application-deployments-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Application Runtime API
  slug: open-oracle-weblogic-application-runtime-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Clusters API
  slug: open-oracle-weblogic-clusters-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Data Sources API
  slug: open-oracle-weblogic-data-sources-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Deployment Configuration API
  slug: open-oracle-weblogic-deployment-configuration-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Deployment Lifecycle API
  slug: open-oracle-weblogic-deployment-lifecycle-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment API
  slug: open-oracle-weblogic-deployment
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Domain Configuration API
  slug: open-oracle-weblogic-domain-configuration-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Domain Runtime API
  slug: open-oracle-weblogic-domain-runtime-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Edit Session API
  slug: open-oracle-weblogic-edit-session-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment JDBC Runtime API
  slug: open-oracle-weblogic-jdbc-runtime-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment JMS API
  slug: open-oracle-weblogic-jms-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment JMS Runtime API
  slug: open-oracle-weblogic-jms-runtime-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Library Deployments API
  slug: open-oracle-weblogic-library-deployments-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Machines API
  slug: open-oracle-weblogic-machines-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic RESTful Management Services API
  slug: open-oracle-weblogic-management
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Monitoring and Diagnostics API
  slug: open-oracle-weblogic-monitoring
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Runtime Search API
  slug: open-oracle-weblogic-runtime-search-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Search API
  slug: open-oracle-weblogic-search-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Security API
  slug: open-oracle-weblogic-security-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Server Lifecycle API
  slug: open-oracle-weblogic-server-lifecycle-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Server Runtime API
  slug: open-oracle-weblogic-server-runtime-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Server Templates API
  slug: open-oracle-weblogic-server-templates-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Servers API
  slug: open-oracle-weblogic-servers-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Tasks API
  slug: open-oracle-weblogic-tasks-api
- collection_type: open
  name: Oracle WebLogic Server Oracle WebLogic Deployment Application Deployment Thread Pool Runtime API
  slug: open-oracle-weblogic-thread-pool-runtime-api
common:
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/rules/oracle-weblogic-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-weblogic-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/rules/oracle-weblogic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-weblogic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/vocabulary/oracle-weblogic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-weblogic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/data-model/oracle-weblogic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-weblogic-data-model.yml
- group: build
  href: https://artifacts.apis.io/oracle-weblogic/cli/oracle-weblogic-cli.yml
  title: ''
  type: CLI
  url: cli/oracle-weblogic-cli.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/conventions/oracle-weblogic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-weblogic-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/14.1.2/wlrur/overview.html
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/lifecycle/oracle-weblogic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-weblogic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/errors/oracle-weblogic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-weblogic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-weblogic/conformance/oracle-weblogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-weblogic-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-weblogic/hosts/oracle-weblogic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-weblogic-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-weblogic/vendors/oracle-weblogic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-weblogic-vendors.yml
- group: build
  href: https://artifacts.apis.io/oracle-weblogic/packages/oracle-weblogic-packages.yml
  title: ''
  type: SDKs
  url: packages/oracle-weblogic-packages.yml
- group: build
  href: https://artifacts.apis.io/oracle-weblogic/packages/oracle-weblogic-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-weblogic-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oracle.com/health/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-weblogic-server/overview
- group: commercial
  href: https://artifacts.apis.io/oracle-weblogic/plans/oracle-weblogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-weblogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-weblogic/rate-limits/oracle-weblogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-weblogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-weblogic/finops/oracle-weblogic-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-weblogic-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-weblogic/capabilities/oracle-weblogic-capability-edges.yml
  title: Oracle WebLogic Server Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-weblogic-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: agent
  href: https://artifacts.apis.io/oracle-weblogic/agentic-access/oracle-weblogic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-weblogic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-weblogic/security/oracle-weblogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-weblogic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-weblogic/authentication/oracle-weblogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-weblogic-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/middleware/fusion-middleware/weblogic-server/
- group: other
  title: ''
  type: Downloads
  url: https://www.oracle.com/middleware/technologies/weblogic-server-downloads.html
- group: operate
  title: ''
  type: Community
  url: https://community.oracle.com/customerconnect/categories/appsuite-weblogic-server
- group: commercial
  title: ''
  type: License
  url: https://www.oracle.com/downloads/licenses/standard-license.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/weblogicserver/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/middleware/technologies/weblogic.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/weblogic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OracleDevelopers
- group: start
  title: ''
  type: Signup
  url: https://cloud.oracle.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: commercial
  href: https://artifacts.apis.io/oracle-weblogic/terms/oracle-weblogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-weblogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-weblogic/privacy/oracle-weblogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-weblogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-weblogic/eligibility/oracle-weblogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-weblogic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-weblogic/ai-preferences/oracle-weblogic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-weblogic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-weblogic/data-license/oracle-weblogic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-weblogic-data-license.yml
created: '2024'
description: Oracle WebLogic Server is Oracle's Jakarta EE / Java application server for building and deploying enterprise Java applications on premises and in the cloud. It is self-hosted, and each Administration Server exposes RESTful management interfaces (edit, domain runtime, server runtime, server configuration) documented by Oracle with published Swagger contracts, alongside WLST scripting and JMX.
examples:
- key_count: 6
  name: Oracle WebLogic Server Deployapplication Example
  slug: oracle-weblogic-deployapplication-example
finops:
- has_sources: true
  method: generated
  name: Oracle WebLogic Server Finops
  primary_unit: ''
  service_category: Application Server / Middleware
  slug: oracle-weblogic-finops
  template: false
image: https://www.oracle.com/a/ocom/img/weblogic-server.png
json_schemas:
- name: AppDeployment
  property_count: 9
  slug: oracle-weblogic-appdeployment
- name: AppDeploymentCreateRequest
  property_count: 8
  slug: oracle-weblogic-appdeploymentcreaterequest
- name: AppDeploymentRuntime
  property_count: 3
  slug: oracle-weblogic-appdeploymentruntime
- name: AppDeploymentUpdateRequest
  property_count: 4
  slug: oracle-weblogic-appdeploymentupdaterequest
- name: ApplicationRuntime
  property_count: 4
  slug: oracle-weblogic-applicationruntime
- name: AuthenticationProvider
  property_count: 2
  slug: oracle-weblogic-authenticationprovider
- name: AuthenticationProviderCreateRequest
  property_count: 3
  slug: oracle-weblogic-authenticationprovidercreaterequest
- name: Cluster
  property_count: 10
  slug: oracle-weblogic-cluster
- name: ClusterCreateRequest
  property_count: 2
  slug: oracle-weblogic-clustercreaterequest
- name: ClusterUpdateRequest
  property_count: 3
  slug: oracle-weblogic-clusterupdaterequest
- name: ComponentRuntime
  property_count: 9
  slug: oracle-weblogic-componentruntime
- name: Oracle WebLogic JDBC Data Source Configuration
  property_count: 6
  slug: oracle-weblogic-data-source
- name: Oracle WebLogic Deployment Configuration
  property_count: 11
  slug: oracle-weblogic-deployment
- name: Oracle WebLogic Domain Runtime
  property_count: 4
  slug: oracle-weblogic-domain-runtime
- name: Domain
  property_count: 7
  slug: oracle-weblogic-domain
- name: DomainRuntime
  property_count: 3
  slug: oracle-weblogic-domainruntime
- name: DynamicServers
  property_count: 5
  slug: oracle-weblogic-dynamicservers
- name: ErrorResponse
  property_count: 4
  slug: oracle-weblogic-errorresponse
- name: FileStore
  property_count: 4
  slug: oracle-weblogic-filestore
- name: FileStoreCreateRequest
  property_count: 3
  slug: oracle-weblogic-filestorecreaterequest
- name: HealthState
  property_count: 4
  slug: oracle-weblogic-healthstate
- name: Identity
  property_count: 1
  slug: oracle-weblogic-identity
- name: JDBCDataSourceParams
  property_count: 2
  slug: oracle-weblogic-jdbcdatasourceparams
- name: JDBCDataSourceRuntime
  property_count: 21
  slug: oracle-weblogic-jdbcdatasourceruntime
- name: JDBCDriverParams
  property_count: 3
  slug: oracle-weblogic-jdbcdriverparams
- name: JDBCResource
  property_count: 1
  slug: oracle-weblogic-jdbcresource
- name: JDBCServiceRuntime
  property_count: 2
  slug: oracle-weblogic-jdbcserviceruntime
- name: JDBCSystemResource
  property_count: 5
  slug: oracle-weblogic-jdbcsystemresource
- name: JDBCSystemResourceCreateRequest
  property_count: 2
  slug: oracle-weblogic-jdbcsystemresourcecreaterequest
- name: Oracle WebLogic JMS Configuration
  property_count: 6
  slug: oracle-weblogic-jms-configuration
- name: JMSConnectionFactory
  property_count: 3
  slug: oracle-weblogic-jmsconnectionfactory
- name: JMSConnectionFactoryCreateRequest
  property_count: 2
  slug: oracle-weblogic-jmsconnectionfactorycreaterequest
- name: JMSDistributedQueue
  property_count: 3
  slug: oracle-weblogic-jmsdistributedqueue
- name: JMSDistributedQueueCreateRequest
  property_count: 2
  slug: oracle-weblogic-jmsdistributedqueuecreaterequest
- name: JMSRuntime
  property_count: 5
  slug: oracle-weblogic-jmsruntime
- name: JMSServer
  property_count: 7
  slug: oracle-weblogic-jmsserver
- name: JMSServerCreateRequest
  property_count: 5
  slug: oracle-weblogic-jmsservercreaterequest
- name: JMSServerRuntime
  property_count: 11
  slug: oracle-weblogic-jmsserverruntime
- name: JMSSubDeployment
  property_count: 2
  slug: oracle-weblogic-jmssubdeployment
- name: JMSSubDeploymentCreateRequest
  property_count: 2
  slug: oracle-weblogic-jmssubdeploymentcreaterequest
- name: JMSSystemResource
  property_count: 4
  slug: oracle-weblogic-jmssystemresource
- name: JMSSystemResourceCreateRequest
  property_count: 2
  slug: oracle-weblogic-jmssystemresourcecreaterequest
- name: LibDeployment
  property_count: 6
  slug: oracle-weblogic-libdeployment
- name: LibDeploymentCreateRequest
  property_count: 3
  slug: oracle-weblogic-libdeploymentcreaterequest
- name: Link
  property_count: 3
  slug: oracle-weblogic-link
- name: Machine
  property_count: 3
  slug: oracle-weblogic-machine
- name: MachineCreateRequest
  property_count: 1
  slug: oracle-weblogic-machinecreaterequest
- name: Message
  property_count: 3
  slug: oracle-weblogic-message
- name: NetworkAccessPoint
  property_count: 7
  slug: oracle-weblogic-networkaccesspoint
- name: NodeManager
  property_count: 3
  slug: oracle-weblogic-nodemanager
- name: Partition
  property_count: 7
  slug: oracle-weblogic-partition
- name: PartitionCreateRequest
  property_count: 6
  slug: oracle-weblogic-partitioncreaterequest
- name: PartitionLifeCycleRuntime
  property_count: 2
  slug: oracle-weblogic-partitionlifecycleruntime
- name: PartitionRuntime
  property_count: 5
  slug: oracle-weblogic-partitionruntime
- name: Property
  property_count: 2
  slug: oracle-weblogic-property
- name: ResourceGroup
  property_count: 3
  slug: oracle-weblogic-resourcegroup
- name: ResourceGroupCreateRequest
  property_count: 2
  slug: oracle-weblogic-resourcegroupcreaterequest
- name: RuntimeSearchQuery
  property_count: 7
  slug: oracle-weblogic-runtimesearchquery
- name: SearchQuery
  property_count: 6
  slug: oracle-weblogic-searchquery
- name: SecurityRealm
  property_count: 5
  slug: oracle-weblogic-securityrealm
- name: SecurityRealmCreateRequest
  property_count: 2
  slug: oracle-weblogic-securityrealmcreaterequest
- name: Oracle WebLogic Server Configuration
  property_count: 17
  slug: oracle-weblogic-server-configuration
- name: Server
  property_count: 14
  slug: oracle-weblogic-server
- name: ServerCreateRequest
  property_count: 6
  slug: oracle-weblogic-servercreaterequest
- name: ServerLifeCycleRuntime
  property_count: 6
  slug: oracle-weblogic-serverlifecycleruntime
- name: ServerRuntime
  property_count: 13
  slug: oracle-weblogic-serverruntime
- name: ServerStart
  property_count: 5
  slug: oracle-weblogic-serverstart
- name: ServerTemplate
  property_count: 7
  slug: oracle-weblogic-servertemplate
- name: ServerTemplateCreateRequest
  property_count: 5
  slug: oracle-weblogic-servertemplatecreaterequest
- name: ServerUpdateRequest
  property_count: 6
  slug: oracle-weblogic-serverupdaterequest
- name: ServletRuntime
  property_count: 7
  slug: oracle-weblogic-servletruntime
- name: SSLConfiguration
  property_count: 9
  slug: oracle-weblogic-sslconfiguration
- name: SubDeployment
  property_count: 2
  slug: oracle-weblogic-subdeployment
- name: SubDeploymentCreateRequest
  property_count: 2
  slug: oracle-weblogic-subdeploymentcreaterequest
- name: TaskStatus
  property_count: 10
  slug: oracle-weblogic-taskstatus
- name: ThreadPoolRuntime
  property_count: 10
  slug: oracle-weblogic-threadpoolruntime
- name: VirtualTarget
  property_count: 5
  slug: oracle-weblogic-virtualtarget
- name: VirtualTargetCreateRequest
  property_count: 4
  slug: oracle-weblogic-virtualtargetcreaterequest
- name: WebLogic Application Deployment
  property_count: 16
  slug: weblogic-application-deployment
- name: WebLogic Cluster Configuration
  property_count: 18
  slug: weblogic-cluster-configuration
- name: WebLogic JDBC Data Source Configuration
  property_count: 4
  slug: weblogic-datasource-configuration
- name: WebLogic Domain Configuration
  property_count: 17
  slug: weblogic-domain-configuration
- name: WebLogic Server Configuration
  property_count: 22
  slug: weblogic-server-configuration
- name: WebLogic Server Runtime
  property_count: 19
  slug: weblogic-server-runtime
json_structures:
- name: Oracle WebLogic Server Structure
  property_count: 0
  slug: oracle-weblogic-structure
- name: Weblogic Server Configuration Structure
  property_count: 0
  slug: weblogic-server-configuration-structure
jsonld:
- class_count: 40
  name: Oracle Weblogic Context
  property_count: 54
  slug: oracle-weblogic-context
- class_count: 0
  name: Weblogic Context
  property_count: 9
  slug: weblogic-context
layout: provider
modified: '2026-11-25'
name: Oracle WebLogic Server
nav: Providers
network: true
overview: 'Oracle WebLogic Server publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 393 APIs, including Application Deployment API, Application Deployments API, Application Runtime API, and 390 more. Tagged areas include Application Server, Enterprise, Java EE, Middleware, and Oracle.


  The Oracle WebLogic Server catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Oracle WebLogic Server''s developer surface includes CLI, pricing, getting-started guide, changelog, authentication, support, documentation, and 42 more developer resources.'
plans:
- name: Oracle WebLogic Server Plans Pricing
  plan_count: 3
  slug: oracle-weblogic-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Oracle WebLogic Server Rate Limits
  slug: oracle-weblogic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle WebLogic Server — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: oracle-weblogic-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Oracle WebLogic Server API Rules
  rule_count: 59
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 17
  slug: oracle-weblogic-rules
score:
  band: strong
  composite: 61.9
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
    base: 60.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.88
  coverage:
    artifact_dirs: 42
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 73.3
    discoverability: 62.5
    operational_transparency: 61.9
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 395
    mcp: derived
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
screenshot: https://apis.io/screenshots/oracle-weblogic/oracle-weblogic-2026-06-20T191145.png
security:
- kind: authentication
  name: Oracle WebLogic Server Authentication
  slug: oracle-weblogic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oracle WebLogic Server Domain Security
  slug: oracle-weblogic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-weblogic
tags:
- Application Server
- Enterprise
- Java EE
- Middleware
- Oracle
website: https://www.oracle.com/middleware/technologies/weblogic.html
---
