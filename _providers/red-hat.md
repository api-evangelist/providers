---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Red Hat Agentic Access
  operation_count: 77
  slug: red-hat-agentic-access
  summary_line: 77 operations · 27 acting
api_count: 75
apis:
- description: API for managing Red Hat subscriptions, entitlements, and system registrations.
  name: Red Hat Subscription Management API
  slug: red-hat-subscription-management-api
- description: API for managing multiple Kubernetes clusters across hybrid cloud environments, providing cluster lifecycle management, policy-based governance, and application deployment.
  name: Red Hat Advanced Cluster Management API
  slug: red-hat-advanced-cluster-management-api
- description: REST API for managing Kubernetes-native security including vulnerability management, compliance, network segmentation, and risk profiling across OpenShift and Kubernetes clusters.
  name: Red Hat Advanced Cluster Security API
  slug: red-hat-advanced-cluster-security-api
- description: API management platform providing access control, rate limiting, analytics, and developer portal capabilities for managing the full lifecycle of APIs.
  name: Red Hat 3scale API Management
  slug: red-hat-3scale-api-management
- description: API for tracking and analyzing costs associated with Red Hat OpenShift clusters and cloud infrastructure, providing visibility into resource consumption and spend.
  name: Red Hat Cost Management API
  slug: red-hat-cost-management-api
- description: API for building customized RHEL system images for deployment across cloud providers, virtualization platforms, and bare metal environments through the Hybrid Cloud Console.
  name: Red Hat Image Builder API
  slug: red-hat-image-builder-api
- description: API for assessing and monitoring security vulnerabilities across RHEL systems, providing CVE tracking, severity scoring, and remediation guidance.
  name: Red Hat Vulnerability Management API
  slug: red-hat-vulnerability-management-api
- description: API for managing and applying patches to RHEL systems, providing advisories, package updates, and system patch status through the Hybrid Cloud Console.
  name: Red Hat Patch API
  slug: red-hat-patch-api
- description: API for managing security policy compliance assessments on RHEL systems using SCAP profiles, providing compliance scoring, reporting, and policy management.
  name: Red Hat Compliance API
  slug: red-hat-compliance-api
- description: REST API for managing schemas and API design artifacts in a schema registry, supporting formats including Avro, JSON Schema, Protobuf, OpenAPI, and AsyncAPI.
  name: Red Hat Build of Apicurio Registry API
  slug: red-hat-build-of-apicurio-registry-api
- description: HTTP bridge API for producing and consuming messages to Apache Kafka topics without requiring a native Kafka client, deployed as part of Red Hat Streams for Apache Kafka on OpenShift.
  name: Red Hat Streams for Apache Kafka Bridge API
  slug: red-hat-streams-for-apache-kafka-bridge-api
- description: AI-powered API that provides generative AI assistance for creating Ansible automation content, helping users generate Ansible Playbooks and task recommendations.
  name: Red Hat Ansible Lightspeed API
  slug: red-hat-ansible-lightspeed-api
- description: REST API for managing host inventory data within the Hybrid Cloud Console, providing system profile information, tagging, grouping, and host lifecycle management.
  name: Red Hat Managed Inventory API
  slug: red-hat-managed-inventory-api
- description: API for creating and managing automated remediation playbooks that address security vulnerabilities, compliance issues, and configuration drift identified by Red Hat Insights services.
  name: Red Hat Remediations API
  slug: red-hat-remediations-api
- description: API for managing notification preferences, integrations, and event routing within the Hybrid Cloud Console, enabling alerts through email, webhook, and third-party services.
  name: Red Hat Notifications API
  slug: red-hat-notifications-api
- description: API for managing role-based access control policies within the Hybrid Cloud Console, including user groups, roles, permissions, and access policies.
  name: Red Hat Role-Based Access Control API
  slug: red-hat-role-based-access-control-api
- description: Predictive analytics API that provides proactive recommendations for improving the stability, performance, and security of RHEL systems through the Hybrid Cloud Console.
  name: Red Hat Advisor API
  slug: red-hat-advisor-api
- description: API for detecting potential malware signatures on RHEL systems registered with the Hybrid Cloud Console, providing scanning results and threat analysis.
  name: Red Hat Malware Detection API
  slug: red-hat-malware-detection-api
- description: API for managing source connections and integrations within the Hybrid Cloud Console, enabling connectivity to cloud providers and other external services.
  name: Red Hat Sources API
  slug: red-hat-sources-api
- description: API for configuring third-party integrations and notification endpoints within the Hybrid Cloud Console, supporting webhook, email, and service integrations.
  name: Red Hat Integrations API
  slug: red-hat-integrations-api
- description: API for analyzing resource utilization and providing optimization recommendations for RHEL systems, helping right-size workloads and reduce waste.
  name: Red Hat Resource Optimization API
  slug: red-hat-resource-optimization-api
- description: API for exporting data from Hybrid Cloud Console services in JSON or CSV formats, enabling bulk data retrieval for inventory, notifications, and other services.
  name: Red Hat Export Service API
  slug: red-hat-export-service-api
- description: API for dispatching and managing Ansible Playbook execution on hosts connected via Cloud Connector, enabling automated remediation and configuration management.
  name: Red Hat Playbook Dispatcher API
  slug: red-hat-playbook-dispatcher-api
- description: API for managing custom and Red Hat content repositories within the Hybrid Cloud Console, enabling organizations to curate and distribute software packages.
  name: Red Hat Content Sources API
  slug: red-hat-content-sources-api
- description: API for managing and issuing Red Hat-generated tasks on registered infrastructure, enabling automated system maintenance and configuration operations.
  name: Red Hat Tasks API
  slug: red-hat-tasks-api
- description: API for monitoring and reporting Red Hat subscription utilization including OpenShift, RHEL, and other product usage metrics for capacity planning and compliance.
  name: Red Hat Subscriptions Usage API
  slug: red-hat-subscriptions-usage-api
- description: API for managing user subscriptions, clusters, and organizations through the OpenShift Cluster Manager, providing account-level operations and resource management.
  name: Red Hat Account Management Service API
  slug: red-hat-account-management-service-api
- description: API for managing access control on resources of OpenShift Cluster Manager services, enabling fine-grained authorization policies and permission management.
  name: Red Hat Authorization Service API
  slug: red-hat-authorization-service-api
- description: API for receiving and maintaining logs from internal sources related to OpenShift clusters, providing centralized log management and retrieval.
  name: Red Hat Service Logs API
  slug: red-hat-service-logs-api
- description: REST API for managing connectors that enable integration between Red Hat services and external systems, supporting connector lifecycle operations.
  name: Red Hat Connector Management API
  slug: red-hat-connector-management-api
- description: API for retrieving upgrade path information and recommendations for OpenShift clusters, helping plan and execute cluster version upgrades safely.
  name: Red Hat Upgrades Information Service API
  slug: red-hat-upgrades-information-service-api
- description: API for fetching, uploading, organizing, and distributing Ansible Collections through Red Hat Automation Hub, providing access to Red Hat Certified and partner content.
  name: Red Hat Automation Hub API
  slug: red-hat-automation-hub-api
- description: API providing gathering conditions to the Insights Operator, defining what data should be collected from OpenShift clusters for analysis and recommendations.
  name: Red Hat Operator Gathering Conditions Service API
  slug: red-hat-operator-gathering-conditions-service-api
- description: API for ingesting payloads and data uploads from registered systems into the Hybrid Cloud Console platform for processing by downstream services.
  name: Red Hat Payload Ingress Service API
  slug: red-hat-payload-ingress-service-api
- description: Aggregation API for Insights Advisor that exposes recommendations for single and multiple OpenShift clusters, providing AI-powered operational guidance.
  name: Red Hat Lightspeed Advisor for OpenShift API
  slug: red-hat-lightspeed-advisor-for-openshift-api
- description: API for tracking and analyzing vulnerabilities affecting OpenShift Container Platform clusters, providing CVE exposure data and remediation status.
  name: Red Hat OCP Vulnerability Dashboard API
  slug: red-hat-ocp-vulnerability-dashboard-api
- description: API for the Web Root Cause Analysis service, providing incident tracking, root cause analysis, and post-incident review capabilities for OpenShift managed services.
  name: Red Hat Web-RCA Service API
  slug: red-hat-web-rca-service-api
- description: API for managing support cases through the Red Hat Customer Portal, supporting case creation, updates, comments, attachments, and escalation workflows.
  name: Red Hat Case Management API
  slug: red-hat-case-management-api
- description: Public API for querying Red Hat security data including CVE details, CSAF advisories, OVAL data, and vulnerability severity scores across Red Hat products.
  name: Red Hat Security Data API
  slug: red-hat-security-data-api
- description: API for fleet edge management capabilities including device provisioning, image management, update orchestration, and fleet-level configuration of RHEL-based edge devices.
  name: Red Hat Edge Management API
  slug: red-hat-edge-management-api
- description: API providing RHEL product lifecycle data including release dates, end-of-life schedules, and upgrade path planning information.
  name: Red Hat Lightspeed for RHEL Planning API
  slug: red-hat-lightspeed-for-rhel-planning-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for managing cluster add-ons that extend OpenShift cluster functionality.
  name: Red Hat Add-Ons API
  phrasing_intents:
  - id: listAddons
    intent: List add-ons available for OpenShift clusters
    question: Which add-ons can I install on my OpenShift cluster?
  phrasing_ops: 1
  slug: red-hat-add-ons-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing client applications registered in a realm for authentication and authorization.
  name: Red Hat Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients registered in a realm
    question: Which client applications are registered in my Keycloak realm?
  - id: createClient
    intent: Register a new client application
    question: How do I register a new client application in a realm?
  phrasing_ops: 2
  slug: red-hat-clients-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for listing available cloud providers and their regions for cluster deployment.
  name: Red Hat Cloud Providers API
  phrasing_intents:
  - id: listCloudProviders
    intent: List cloud providers for OpenShift clusters
    question: Which cloud providers can I deploy OpenShift clusters on?
  - id: listCloudProviderRegions
    intent: List regions for a cloud provider
    question: Which regions can I deploy an OpenShift cluster in on a given cloud provider?
  phrasing_ops: 2
  slug: red-hat-cloud-providers-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for provisioning, managing, and retrieving OpenShift clusters across cloud providers.
  name: Red Hat Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List OpenShift clusters
    question: Which OpenShift clusters does my account manage?
  - id: createCluster
    intent: Provision an OpenShift cluster
    question: How do I provision a new ROSA cluster?
  - id: getCluster
    intent: Get an OpenShift cluster's details
    question: What is the status and configuration of one cluster?
  - id: updateCluster
    intent: Update an OpenShift cluster's configuration
    question: Can I change the number of nodes on an existing cluster?
  - id: deleteCluster
    intent: Delete an OpenShift cluster
    question: How do I tear down an OpenShift cluster?
  phrasing_ops: 5
  slug: red-hat-clusters-api
- baseURL: https://satellite.example.com
  baseurl_source: spec
  description: Operations for managing content views that define curated snapshots of software repositories for controlled content delivery.
  name: Red Hat Content Views API
  phrasing_intents:
  - id: listContentViews
    intent: List content views
    question: Which content views exist for curating software delivery?
  - id: createContentView
    intent: Create a content view
    question: How do I create a content view to include specific repositories?
  phrasing_ops: 2
  slug: red-hat-content-views-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing credentials used by automation jobs to authenticate with managed hosts and external services.
  name: Red Hat Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List credentials for automation jobs
    question: Which credentials are configured for Ansible jobs?
  phrasing_ops: 1
  slug: red-hat-credentials-api
- baseURL: https://satellite.example.com
  baseurl_source: spec
  description: Operations for managing lifecycle environments that define the promotion path for content from development to production.
  name: Red Hat Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List lifecycle environments
    question: What lifecycle environments exist in my organization?
  phrasing_ops: 1
  slug: red-hat-environments-api
- baseURL: https://satellite.example.com
  baseurl_source: spec
  description: Operations for listing and managing errata (security advisories, bug fixes, and enhancements) applicable to registered hosts.
  name: Red Hat Errata API
  phrasing_intents:
  - id: listHostErrata
    intent: List errata applicable to a host
    question: Which security advisories and bug fixes apply to a specific host?
  - id: listErrata
    intent: List available errata
    question: What security advisories and bug fixes are available across my hosts?
  phrasing_ops: 2
  slug: red-hat-errata-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing user groups that enable bulk role and attribute assignment.
  name: Red Hat Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups in a realm
    question: Which groups exist in my realm?
  phrasing_ops: 1
  slug: red-hat-groups-api
- baseURL: https://satellite.example.com
  baseurl_source: spec
  description: Operations for managing host groups that provide shared configuration templates for provisioning and management.
  name: Red Hat Host Groups API
  phrasing_intents:
  - id: listHostGroups
    intent: List host groups
    question: Which host groups exist in Satellite for provisioning templates?
  phrasing_ops: 1
  slug: red-hat-host-groups-api
- baseURL: https://satellite.example.com
  baseurl_source: spec
  description: Operations for managing hosts registered with Satellite, including provisioning, facts, and power management.
  name: Red Hat Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List managed hosts
    question: Which hosts are managed by Satellite?
  - id: getHost
    intent: Get a host's details
    question: What operating system and content view does a host report?
  - id: updateHost
    intent: Update a managed host
    question: Can I change the configuration of a host Satellite manages?
  - id: deleteHost
    intent: Delete a managed host record
    question: How do I remove a host from Satellite?
  phrasing_ops: 4
  slug: red-hat-hosts-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing external identity providers for federated authentication such as SAML and OIDC.
  name: Red Hat Identity Providers API
  phrasing_intents:
  - id: listIdentityProviders
    intent: List identity providers in a realm
    question: Which SAML, OIDC and social identity providers are configured in my Keycloak realm?
  - id: getApiClustersMgmtV1ClustersByClusterIdIdentityProviders
    intent: List identity providers for a cluster
    question: How do I see which identity providers authenticate users on an OpenShift cluster?
  - id: createIdentityProvider
    intent: Configure a cluster identity provider
    question: How do I add GitHub login to an OpenShift cluster?
  phrasing_ops: 3
  slug: red-hat-identity-providers-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing inventories that define collections of hosts and groups for automation targeting.
  name: Red Hat Inventories API
  phrasing_intents:
  - id: listInventories
    intent: List inventories
    question: What inventories exist in my Automation Hub organization?
  - id: createInventory
    intent: Create an inventory
    question: How do I create a new inventory for my hosts?
  phrasing_ops: 2
  slug: red-hat-inventories-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing job templates that define parameterized playbook runs against inventories of managed hosts.
  name: Red Hat Job Templates API
  phrasing_intents:
  - id: listJobTemplates
    intent: List job templates
    question: Which job templates are defined in my Automation Hub?
  - id: createJobTemplate
    intent: Create a job template
    question: How do I define a new job template that runs a playbook against an inventory?
  - id: getJobTemplate
    intent: Get a job template
    question: What inventory and playbook does a particular job template use?
  - id: updateJobTemplate
    intent: Update a job template
    question: Can I change the playbook or inventory on an existing job template?
  - id: deleteJobTemplate
    intent: Delete a job template
    question: How do I remove a job template I no longer need?
  - id: launchJobTemplate
    intent: Launch a job from a template
    question: How do I run a playbook defined in a job template?
  phrasing_ops: 6
  slug: red-hat-job-templates-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for launching, monitoring, and managing automation job executions and their output.
  name: Red Hat Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List job executions
    question: Which job runs have been executed on my Automation Controller?
  - id: getJob
    intent: Get a job execution
    question: What status and timing does a specific job run have?
  - id: cancelJob
    intent: Cancel a running job
    question: Can I stop a job that is still pending or running?
  phrasing_ops: 3
  slug: red-hat-jobs-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for managing machine pools that define groups of compute nodes within a cluster.
  name: Red Hat Machine Pools API
  phrasing_intents:
  - id: listMachinePools
    intent: List a cluster's machine pools
    question: Which machine pools are configured on my OpenShift cluster?
  - id: createMachinePool
    intent: Add a machine pool to a cluster
    question: How do I add a new pool of worker nodes to an OpenShift cluster?
  phrasing_ops: 2
  slug: red-hat-machine-pools-api
- baseURL: https://quay.io/api/v1
  baseurl_source: spec
  description: Operations for retrieving manifest information and security scan results for container images.
  name: Red Hat Manifests API
  phrasing_intents:
  - id: getManifestSecurity
    intent: Get security scan results for an image manifest
    question: What vulnerabilities were found in a specific image digest?
  phrasing_ops: 1
  slug: red-hat-manifests-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing organizations that provide multi-tenancy and access control boundaries.
  name: Red Hat Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations in Ansible Automation Platform
    question: Which organizations exist in Ansible Automation Platform?
  - id: getOrganization
    intent: Get an organization in Satellite
    question: How many members does a Satellite organization have?
  - id: getApiV2Organizations
    intent: List organizations in Satellite
    question: What Satellite organizations provide multi-tenancy isolation?
  phrasing_ops: 3
  slug: red-hat-organizations-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing projects that represent collections of Ansible playbooks sourced from version control.
  name: Red Hat Projects API
  phrasing_intents:
  - id: listProjects
    intent: List source control projects
    question: Which projects contain my Ansible playbooks?
  phrasing_ops: 1
  slug: red-hat-projects-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing Keycloak realms that serve as tenants for isolating identity configurations.
  name: Red Hat Realms API
  phrasing_intents:
  - id: listRealms
    intent: List Keycloak realms
    question: Which realms exist in my Keycloak admin console?
  - id: getRealm
    intent: Get a realm's configuration
    question: What login settings and token policies does a realm have?
  - id: updateRealm
    intent: Update a realm's configuration
    question: How do I disable self-registration on a realm?
  phrasing_ops: 3
  slug: red-hat-realms-api
- baseURL: https://quay.io/api/v1
  baseurl_source: spec
  description: Operations for managing container image repositories, including creation, listing, and deletion.
  name: Red Hat Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List container image repositories
    question: Which container image repositories do I have access to?
  - id: createRepository
    intent: Create a container image repository
    question: How do I create a new container image repository?
  - id: getRepository
    intent: Get a container image repository
    question: What tags and visibility does a repository have?
  - id: deleteRepository
    intent: Delete a container image repository
    question: How do I delete a repository and all its images?
  - id: getKatelloApiV2Repositories
    intent: List Satellite-managed repositories
    question: Which RPM and container repositories does Satellite manage?
  phrasing_ops: 5
  slug: red-hat-repositories-api
- baseURL: https://quay.io/api/v1
  baseurl_source: spec
  description: The Repository API from Red Hat — 2 operation(s) for repository.
  name: Red Hat Repository API
  phrasing_intents:
  - id: listRepositoryTags
    intent: List tags on a repository
    question: Which tags exist on my container repository?
  - id: changeTag
    intent: Point a tag at a manifest digest
    question: How do I retag an image so a tag points at a different manifest digest?
  - id: deleteTag
    intent: Delete a tag from a repository
    question: How do I remove a tag from a container repository?
  phrasing_ops: 3
  slug: red-hat-repository-api
- baseURL: https://quay.io/api/v1
  baseurl_source: spec
  description: Operations for managing robot accounts that provide automated access to repositories.
  name: Red Hat Robot Accounts API
  phrasing_intents:
  - id: getOrgRobot
    intent: Get an organization robot account
    question: How do I get the token of a robot account in my organization?
  - id: createOrgRobot
    intent: Create an organization robot account
    question: How do I create a robot account for automated registry access?
  phrasing_ops: 2
  slug: red-hat-robot-accounts-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing realm-level and client-level roles for authorization.
  name: Red Hat Roles API
  phrasing_intents:
  - id: listRealmRoles
    intent: List realm-level roles
    question: Which roles can be assigned to users in a realm?
  - id: createRealmRole
    intent: Create a realm-level role
    question: How do I add a new role that users can be assigned?
  phrasing_ops: 2
  slug: red-hat-roles-api
- baseURL: https://console.redhat.com/api
  baseurl_source: spec
  description: Operations for listing and retrieving Advisor rules that define the detection logic for system issues.
  name: Red Hat Rules API
  phrasing_intents:
  - id: listRules
    intent: List Advisor rules
    question: Which Advisor rules detect configuration issues on my RHEL systems?
  - id: getRule
    intent: Get an Advisor rule
    question: What does a specific Advisor rule recommend and how many systems are affected?
  - id: listRuleSystems
    intent: List systems affected by a rule
    question: Which systems are currently affected by a particular Advisor rule?
  phrasing_ops: 3
  slug: red-hat-rules-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for viewing and managing active user sessions across a realm.
  name: Red Hat Sessions API
  phrasing_intents:
  - id: deleteSession
    intent: Log a user out of a client by session ID
    question: How do I terminate a single user session so they are logged out of a client?
  phrasing_ops: 1
  slug: red-hat-sessions-api
- baseURL: https://console.redhat.com/api
  baseurl_source: spec
  description: Operations for retrieving aggregate statistics about system health and recommendation coverage.
  name: Red Hat Stats API
  phrasing_intents:
  - id: getSystemStats
    intent: Get system statistics
    question: How many RHEL systems are registered with Red Hat Insights?
  - id: getRuleStats
    intent: Get rule statistics
    question: How many Advisor rules exist, and how are they distributed by category and severity?
  phrasing_ops: 2
  slug: red-hat-stats-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for managing OpenShift cluster subscriptions and entitlements.
  name: Red Hat Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List OpenShift subscriptions
    question: Which OpenShift subscriptions does my account have?
  phrasing_ops: 1
  slug: red-hat-subscriptions-api
- baseURL: https://console.redhat.com/api
  baseurl_source: spec
  description: Operations for retrieving registered systems and their Insights status.
  name: Red Hat Systems API
  phrasing_intents:
  - id: listSystems
    intent: List registered systems
    question: Which RHEL systems are registered with Red Hat Insights?
  - id: getSystem
    intent: Get a registered system's details
    question: What is the last check-in time of a registered system?
  phrasing_ops: 2
  slug: red-hat-systems-api
- baseURL: https://quay.io/api/v1
  baseurl_source: spec
  description: Operations for managing teams within organizations and their repository permissions.
  name: Red Hat Teams API
  phrasing_intents:
  - id: createOrUpdateTeam
    intent: Create or update a team in an organization
    question: How do I create a team of developers in an organization?
  phrasing_ops: 1
  slug: red-hat-teams-api
- baseURL: https://console.redhat.com/api
  baseurl_source: spec
  description: Operations for retrieving curated topics that group related recommendations by technology area or risk category.
  name: Red Hat Topics API
  phrasing_intents:
  - id: listTopics
    intent: List Advisor topics
    question: Which Advisor topics group related rules and recommendations?
  phrasing_ops: 1
  slug: red-hat-topics-api
- baseURL: https://keycloak.example.com
  baseurl_source: spec
  description: Operations for managing user accounts, credentials, and profile attributes within a realm.
  name: Red Hat Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in a realm
    question: How do I list all users in a Keycloak realm?
  - id: createUser
    intent: Create a user in a realm
    question: How do I add a new user to a Keycloak realm?
  - id: getUser
    intent: Get a user in a realm
    question: How do I look up one user's profile in a realm?
  - id: updateUser
    intent: Update a user in a realm
    question: How do I change a user's email or name in a realm?
  - id: deleteUser
    intent: Delete a user from a realm
    question: How do I remove a user from a realm?
  - id: getLoggedInUser
    intent: Get the current user
    question: How do I get my own user profile?
  phrasing_ops: 6
  slug: red-hat-users-api
- baseURL: https://api.openshift.com
  baseurl_source: spec
  description: Operations for listing available OpenShift versions for cluster provisioning and upgrades.
  name: Red Hat Versions API
  phrasing_intents:
  - id: listVersions
    intent: List OpenShift versions available for clusters
    question: Which OpenShift versions can I provision clusters with?
  phrasing_ops: 1
  slug: red-hat-versions-api
- baseURL: https://ansible-platform.example.com
  baseurl_source: spec
  description: Operations for managing workflow job templates that chain multiple job templates into orchestrated automation workflows.
  name: Red Hat Workflow Job Templates API
  phrasing_intents:
  - id: listWorkflowJobTemplates
    intent: List workflow job templates
    question: Which workflow job templates exist in my Automation Controller?
  phrasing_ops: 1
  slug: red-hat-workflow-job-templates-api
arazzos:
- description: Resolve an organization, create an inventory, build a job template on it, and launch a first run.
  name: Red Hat Ansible Automation Platform Build Inventory and Template
  slug: red-hat-aap-build-inventory-and-template-workflow
- description: Launch an existing job template, poll its job, and cancel it if it stalls.
  name: Red Hat Ansible Automation Platform Launch, Monitor, and Cancel Job
  slug: red-hat-aap-launch-monitor-cancel-job-workflow
- description: Create a job template, launch it, and poll the resulting job to completion.
  name: Red Hat Ansible Automation Platform Provision and Run Job
  slug: red-hat-aap-provision-and-run-job-workflow
- description: Pull fleet statistics, find a system by display name, and retrieve its detail.
  name: Red Hat Insights Inspect a System
  slug: red-hat-insights-inspect-system-workflow
- description: Find a high-risk advisor rule, list the systems it affects, and inspect the first one.
  name: Red Hat Insights Triage a Rule's Affected Systems
  slug: red-hat-insights-rule-affected-systems-workflow
- description: Confirm a realm exists, create a realm role, then create a user in that realm.
  name: Red Hat Keycloak Provision Realm Role and User
  slug: red-hat-keycloak-provision-role-and-user-workflow
- description: Look up a user by username and update it if it exists, otherwise create it.
  name: Red Hat Keycloak Upsert a Realm User
  slug: red-hat-keycloak-upsert-user-workflow
- description: Find a cluster by name, confirm it is ready, then attach an identity provider.
  name: Red Hat OpenShift Configure Cluster Identity Provider
  slug: red-hat-openshift-configure-cluster-identity-workflow
- description: Pick a version and cloud provider, create a cluster, poll until ready, then add a machine pool.
  name: Red Hat OpenShift Provision Cluster and Add Machine Pool
  slug: red-hat-openshift-provision-cluster-workflow
- description: Read a repository, list its tags, and pull the security report for the latest tag's manifest.
  name: Red Hat Quay Audit Repository Tags
  slug: red-hat-quay-audit-repository-tags-workflow
- description: Create a Quay repository, point a tag at a manifest, then poll its security scan.
  name: Red Hat Quay Create Repository, Tag Image, and Scan
  slug: red-hat-quay-create-repo-tag-and-scan-workflow
- description: Confirm an organization, create a robot account for it, then create a repository.
  name: Red Hat Quay Provision Organization Robot and Repository
  slug: red-hat-quay-provision-org-robot-repo-workflow
- description: Resolve an organization, select repositories, and create a content view from them.
  name: Red Hat Satellite Create Content View
  slug: red-hat-satellite-create-content-view-workflow
- description: Find a host, review its applicable errata, and update its content view assignment.
  name: Red Hat Satellite Host Errata Remediation
  slug: red-hat-satellite-host-errata-remediation-workflow
artifact_total: 368
asyncapis:
- description: The Red Hat Streams for Apache Kafka Bridge provides an HTTP-based interface for producing and consuming messages to and from Apache Kafka topics without requiring a native Kafka client. Deployed on O
  name: Red Hat Streams for Apache Kafka Bridge Events
  slug: red-hat-kafka-bridge-asyncapi
- description: The Red Hat Hybrid Cloud Console notifications service delivers event-driven notifications when significant events occur across Insights services, including advisor recommendations, vulnerability aler
  name: Red Hat Hybrid Cloud Console Notifications Events
  slug: red-hat-notifications-webhooks-asyncapi
collections:
- collection_type: postman
  name: Red Hat Ansible Automation Platform API
  slug: postman-red-hat-ansible-automation-platform
- collection_type: postman
  name: Red Hat Insights API
  slug: postman-red-hat-insights
- collection_type: postman
  name: Red Hat Build of Keycloak Admin REST API
  slug: postman-red-hat-keycloak-admin
- collection_type: postman
  name: Red Hat OpenShift Cluster Manager API
  slug: postman-red-hat-openshift-cluster-manager
- collection_type: postman
  name: Red Hat Quay API
  slug: postman-red-hat-quay
- collection_type: postman
  name: Red Hat Satellite API
  slug: postman-red-hat-satellite
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons API
  slug: open-red-hat-add-ons-api
- collection_type: open
  name: Red Hat Ansible Automation Platform API
  slug: open-red-hat-ansible-automation-platform
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Clients API
  slug: open-red-hat-clients-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Cloud Providers API
  slug: open-red-hat-cloud-providers-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Clusters API
  slug: open-red-hat-clusters-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Content Views API
  slug: open-red-hat-content-views-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Credentials API
  slug: open-red-hat-credentials-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Environments API
  slug: open-red-hat-environments-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Errata API
  slug: open-red-hat-errata-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Groups API
  slug: open-red-hat-groups-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Host Groups API
  slug: open-red-hat-host-groups-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Hosts API
  slug: open-red-hat-hosts-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Identity Providers API
  slug: open-red-hat-identity-providers-api
- collection_type: open
  name: Red Hat Insights API
  slug: open-red-hat-insights
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Inventories API
  slug: open-red-hat-inventories-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Job Templates API
  slug: open-red-hat-job-templates-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Jobs API
  slug: open-red-hat-jobs-api
- collection_type: open
  name: Red Hat Build of Keycloak Admin REST API
  slug: open-red-hat-keycloak-admin
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Machine Pools API
  slug: open-red-hat-machine-pools-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Manifests API
  slug: open-red-hat-manifests-api
- collection_type: open
  name: Red Hat OpenShift Cluster Manager API
  slug: open-red-hat-openshift-cluster-manager
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Organizations API
  slug: open-red-hat-organizations-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Projects API
  slug: open-red-hat-projects-api
- collection_type: open
  name: Red Hat Quay API
  slug: open-red-hat-quay
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Realms API
  slug: open-red-hat-realms-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Repositories API
  slug: open-red-hat-repositories-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Repository API
  slug: open-red-hat-repository-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Robot Accounts API
  slug: open-red-hat-robot-accounts-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Roles API
  slug: open-red-hat-roles-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Rules API
  slug: open-red-hat-rules-api
- collection_type: open
  name: Red Hat Satellite API
  slug: open-red-hat-satellite
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Sessions API
  slug: open-red-hat-sessions-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Stats API
  slug: open-red-hat-stats-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Subscriptions API
  slug: open-red-hat-subscriptions-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Systems API
  slug: open-red-hat-systems-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Teams API
  slug: open-red-hat-teams-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Topics API
  slug: open-red-hat-topics-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Users API
  slug: open-red-hat-users-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Versions API
  slug: open-red-hat-versions-api
- collection_type: open
  name: Red Hat Ansible Automation Platform Add-Ons Workflow Job Templates API
  slug: open-red-hat-workflow-job-templates-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redhat.com/zh-cn/technologies/cloud-computing/openshift/get-started
- group: design
  href: https://artifacts.apis.io/red-hat/rules/red-hat-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat/rules/red-hat-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat/rules/red-hat-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat/rules/red-hat-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-satellite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-satellite-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-quay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-quay-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-openshift-cluster-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-openshift-cluster-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-keycloak-admin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-keycloak-admin-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-insights-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-insights-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-ansible-automation-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-ansible-automation-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat/vocabulary/red-hat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/red-hat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/red-hat/asyncapi/red-hat-notifications-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/red-hat-notifications-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.redhat.com/en/trust
- group: operate
  title: ''
  type: Deprecation
  url: https://access.redhat.com/support/policy/updates/errata
- group: build
  href: https://artifacts.apis.io/red-hat/mcp/red-hat-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/red-hat-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/red-hat/hosts/red-hat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-hat-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-hat/integrations/red-hat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/red-hat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat/vendors/red-hat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-hat-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: operate
  href: https://artifacts.apis.io/red-hat/rate-limits/red-hat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat/finops/red-hat-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-finops.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat/plans/red-hat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/red-hat/capabilities/red-hat-capability-edges.yml
  title: Red Hat Business Capability Map
  type: CapabilityMap
  url: capabilities/red-hat-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/stolostron/rhacm-docs/issues
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: agent
  href: https://artifacts.apis.io/red-hat/agentic-access/red-hat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat/security/red-hat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat/security/red-hat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/red-hat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/red-hat/security/red-hat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-hat/authentication/red-hat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-authentication.yml
- group: build
  href: https://artifacts.apis.io/red-hat/packages/red-hat-packages.yml
  title: ''
  type: Packages
  url: packages/red-hat-packages.yml
- group: agent
  href: https://artifacts.apis.io/red-hat/well-known/red-hat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/red-hat/well-known/red-hat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat/mcp/red-hat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/red-hat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/red-hat/llms/red-hat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-llms.txt
- group: design
  href: https://artifacts.apis.io/red-hat/conformance/red-hat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-conformance.yml
- group: design
  href: https://artifacts.apis.io/red-hat/errors/red-hat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat/lifecycle/red-hat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red-hat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat/conventions/red-hat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/red-hat-conventions.yml
- group: operate
  href: https://artifacts.apis.io/red-hat/changelog/red-hat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/red-hat-changelog.yml
- group: build
  href: https://artifacts.apis.io/red-hat/cli/red-hat-cli.yml
  title: ''
  type: CLI
  url: cli/red-hat-cli.yml
- group: design
  href: https://artifacts.apis.io/red-hat/components/red-hat-components.yml
  title: ''
  type: Components
  url: components/red-hat-components.yml
- group: design
  href: https://artifacts.apis.io/red-hat/data-model/red-hat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-data-model.yml
- group: start
  href: https://artifacts.apis.io/red-hat/sandbox/red-hat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/red-hat-sandbox.yml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-openshift-cluster-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-openshift-cluster-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-ansible-automation-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-keycloak-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-keycloak-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-insights-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-quay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-quay-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat/overlays/red-hat-satellite-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-satellite-overlay.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://www.redhat.com/en/blog/empower-your-ai-tools-new-agent-skills-red-hat-enterprise-linux
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat/overview
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-aap-build-inventory-and-template-workflow.yml
  title: Red Hat Ansible Automation Platform Build Inventory and Template
  type: Arazzo
  url: arazzo/red-hat-aap-build-inventory-and-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-aap-launch-monitor-cancel-job-workflow.yml
  title: Red Hat Ansible Automation Platform Launch, Monitor, and Cancel Job
  type: Arazzo
  url: arazzo/red-hat-aap-launch-monitor-cancel-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-aap-provision-and-run-job-workflow.yml
  title: Red Hat Ansible Automation Platform Provision and Run Job
  type: Arazzo
  url: arazzo/red-hat-aap-provision-and-run-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-insights-inspect-system-workflow.yml
  title: Red Hat Insights Inspect a System
  type: Arazzo
  url: arazzo/red-hat-insights-inspect-system-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-insights-rule-affected-systems-workflow.yml
  title: Red Hat Insights Triage a Rule's Affected Systems
  type: Arazzo
  url: arazzo/red-hat-insights-rule-affected-systems-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-keycloak-provision-role-and-user-workflow.yml
  title: Red Hat Keycloak Provision Realm Role and User
  type: Arazzo
  url: arazzo/red-hat-keycloak-provision-role-and-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-keycloak-upsert-user-workflow.yml
  title: Red Hat Keycloak Upsert a Realm User
  type: Arazzo
  url: arazzo/red-hat-keycloak-upsert-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-openshift-configure-cluster-identity-workflow.yml
  title: Red Hat OpenShift Configure Cluster Identity Provider
  type: Arazzo
  url: arazzo/red-hat-openshift-configure-cluster-identity-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-openshift-provision-cluster-workflow.yml
  title: Red Hat OpenShift Provision Cluster and Add Machine Pool
  type: Arazzo
  url: arazzo/red-hat-openshift-provision-cluster-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-quay-audit-repository-tags-workflow.yml
  title: Red Hat Quay Audit Repository Tags
  type: Arazzo
  url: arazzo/red-hat-quay-audit-repository-tags-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-quay-create-repo-tag-and-scan-workflow.yml
  title: Red Hat Quay Create Repository, Tag Image, and Scan
  type: Arazzo
  url: arazzo/red-hat-quay-create-repo-tag-and-scan-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-quay-provision-org-robot-repo-workflow.yml
  title: Red Hat Quay Provision Organization Robot and Repository
  type: Arazzo
  url: arazzo/red-hat-quay-provision-org-robot-repo-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-satellite-create-content-view-workflow.yml
  title: Red Hat Satellite Create Content View
  type: Arazzo
  url: arazzo/red-hat-satellite-create-content-view-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/arazzo/red-hat-satellite-host-errata-remediation-workflow.yml
  title: Red Hat Satellite Host Errata Remediation
  type: Arazzo
  url: arazzo/red-hat-satellite-host-errata-remediation-workflow.yml
- group: design
  href: https://artifacts.apis.io/red-hat/json-ld/red-hat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red-hat/json-schema/red-hat-openshift-cluster-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-openshift-cluster-schema.json
- group: docs
  href: https://artifacts.apis.io/red-hat/json-schema/red-hat-ansible-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-ansible-job-schema.json
- group: docs
  href: https://artifacts.apis.io/red-hat/json-schema/red-hat-insights-advisory-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-insights-advisory-schema.json
- group: docs
  href: https://artifacts.apis.io/red-hat/json-schema/red-hat-quay-repository-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-quay-repository-schema.json
- group: other
  title: ''
  type: Features
  url: https://www.redhat.com/en/technologies
- group: other
  title: ''
  type: UseCases
  url: https://www.redhat.com/en/solutions
- group: build
  title: ''
  type: Integrations
  url: https://catalog.redhat.com
- group: start
  title: ''
  type: Portal
  url: https://developers.redhat.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redhat.com/en/products
- group: company
  title: ''
  type: Blog
  url: https://developers.redhat.com/blog
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: auth
  title: ''
  type: Authentication
  url: https://access.redhat.com/articles/3626371
- group: start
  title: ''
  type: Console
  url: https://console.redhat.com
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com
- group: start
  title: ''
  type: Signup
  url: https://developers.redhat.com/register
- group: start
  title: ''
  type: Login
  url: https://sso.redhat.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redhatofficial
- group: build
  title: ''
  type: SDKs
  url: https://github.com/openshift/client-go
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/redhat-developer
- group: operate
  title: ''
  type: Community
  url: https://access.redhat.com/discussions
- group: operate
  title: ''
  type: StackOverflow
  url: https://developers.redhat.com/stack-overflow
- group: learn
  title: ''
  type: YouTube
  url: https://developers.redhat.com/videos
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/vulnerabilities
- group: other
  title: ''
  type: API Catalog
  url: https://developers.redhat.com/api-catalog
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://access.redhat.com/knowledgebase
- group: learn
  title: ''
  type: Training
  url: https://www.redhat.com/en/services/training-and-certification
- group: other
  title: ''
  type: Events
  url: https://www.redhat.com/en/events
- group: other
  title: ''
  type: X
  url: https://twitter.com/RedHat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/red-hat
- group: other
  title: ''
  type: Feed
  url: https://developers.redhat.com/blog/feed
- group: auth
  title: ''
  type: Security Data
  url: https://access.redhat.com/security/data
- group: other
  title: ''
  type: Ecosystem Catalog
  url: https://catalog.redhat.com
- group: design
  title: ''
  type: Product Lifecycle
  url: https://access.redhat.com/product-life-cycles
- group: start
  title: ''
  type: Customer Portal
  url: https://access.redhat.com
- group: docs
  title: ''
  type: API Documentation
  url: https://console.redhat.com/docs/api
- group: start
  title: ''
  type: Hybrid Cloud Console
  url: https://console.redhat.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/en/store
- group: commercial
  href: https://artifacts.apis.io/red-hat/terms/red-hat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/red-hat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/red-hat/privacy/red-hat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/red-hat-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/red-hat/deprecation/red-hat-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/red-hat-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/red-hat/compliance/red-hat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red-hat-compliance.yml
- group: other
  href: https://artifacts.apis.io/red-hat/eligibility/red-hat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/red-hat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/red-hat/ai-preferences/red-hat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/red-hat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat/data-license/red-hat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/red-hat-data-license.yml
created: '2024-01-15'
description: APIs and developer resources from Red Hat, a leading provider of enterprise open source solutions including Linux, cloud, container, and Kubernetes technologies. Red Hat delivers hybrid cloud solutions, open source platforms, and enterprise support, enabling organizations to build, deploy, and manage applications across on‑premises, public cloud, and edge environments with a focus on security, automation, and scalability.
examples:
- key_count: 1
  name: Red Hat Ansible Automation Platform Error Example
  slug: red-hat-ansible-automation-platform-error-example
- key_count: 10
  name: Red Hat Ansible Automation Platform Inventory Example
  slug: red-hat-ansible-automation-platform-inventory-example
- key_count: 13
  name: Red Hat Ansible Automation Platform Job Example
  slug: red-hat-ansible-automation-platform-job-example
- key_count: 17
  name: Red Hat Ansible Automation Platform Job Template Example
  slug: red-hat-ansible-automation-platform-job-template-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated Credential List Example
  slug: red-hat-ansible-automation-platform-paginated-credential-list-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated Inventory List Example
  slug: red-hat-ansible-automation-platform-paginated-inventory-list-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated Job List Example
  slug: red-hat-ansible-automation-platform-paginated-job-list-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated Job Template List Example
  slug: red-hat-ansible-automation-platform-paginated-job-template-list-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated List Example
  slug: red-hat-ansible-automation-platform-paginated-list-example
- key_count: 4
  name: Red Hat Ansible Automation Platform Paginated Project List Example
  slug: red-hat-ansible-automation-platform-paginated-project-list-example
- key_count: 1
  name: Red Hat Insights Paginated Rule List Example
  slug: red-hat-insights-paginated-rule-list-example
- key_count: 1
  name: Red Hat Insights Paginated System List Example
  slug: red-hat-insights-paginated-system-list-example
- key_count: 4
  name: Red Hat Insights Pagination Links Example
  slug: red-hat-insights-pagination-links-example
- key_count: 1
  name: Red Hat Insights Pagination Meta Example
  slug: red-hat-insights-pagination-meta-example
- key_count: 12
  name: Red Hat Insights Rule Example
  slug: red-hat-insights-rule-example
- key_count: 3
  name: Red Hat Insights Rule Stats Example
  slug: red-hat-insights-rule-stats-example
- key_count: 10
  name: Red Hat Insights System Example
  slug: red-hat-insights-system-example
- key_count: 3
  name: Red Hat Insights System Stats Example
  slug: red-hat-insights-system-stats-example
- key_count: 6
  name: Red Hat Insights Topic Example
  slug: red-hat-insights-topic-example
- key_count: 12
  name: Red Hat Keycloak Admin Client Example
  slug: red-hat-keycloak-admin-client-example
- key_count: 4
  name: Red Hat Keycloak Admin Group Example
  slug: red-hat-keycloak-admin-group-example
- key_count: 5
  name: Red Hat Keycloak Admin Identity Provider Representation Example
  slug: red-hat-keycloak-admin-identity-provider-representation-example
- key_count: 12
  name: Red Hat Keycloak Admin Realm Example
  slug: red-hat-keycloak-admin-realm-example
- key_count: 5
  name: Red Hat Keycloak Admin Role Example
  slug: red-hat-keycloak-admin-role-example
- key_count: 11
  name: Red Hat Keycloak Admin User Example
  slug: red-hat-keycloak-admin-user-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Addon List Example
  slug: red-hat-openshift-cluster-manager-addon-list-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Cloud Provider List Example
  slug: red-hat-openshift-cluster-manager-cloud-provider-list-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Cloud Region List Example
  slug: red-hat-openshift-cluster-manager-cloud-region-list-example
- key_count: 13
  name: Red Hat Openshift Cluster Manager Cluster Example
  slug: red-hat-openshift-cluster-manager-cluster-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Cluster List Example
  slug: red-hat-openshift-cluster-manager-cluster-list-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Error Example
  slug: red-hat-openshift-cluster-manager-error-example
- key_count: 7
  name: Red Hat Openshift Cluster Manager Identity Provider Example
  slug: red-hat-openshift-cluster-manager-identity-provider-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Identity Provider List Example
  slug: red-hat-openshift-cluster-manager-identity-provider-list-example
- key_count: 7
  name: Red Hat Openshift Cluster Manager Machine Pool Example
  slug: red-hat-openshift-cluster-manager-machine-pool-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Machine Pool List Example
  slug: red-hat-openshift-cluster-manager-machine-pool-list-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Subscription List Example
  slug: red-hat-openshift-cluster-manager-subscription-list-example
- key_count: 5
  name: Red Hat Openshift Cluster Manager Version List Example
  slug: red-hat-openshift-cluster-manager-version-list-example
- key_count: 5
  name: Red Hat Quay Organization Example
  slug: red-hat-quay-organization-example
- key_count: 7
  name: Red Hat Quay Repository Example
  slug: red-hat-quay-repository-example
- key_count: 2
  name: Red Hat Quay Repository List Example
  slug: red-hat-quay-repository-list-example
- key_count: 4
  name: Red Hat Quay Robot Account Example
  slug: red-hat-quay-robot-account-example
- key_count: 2
  name: Red Hat Quay Security Scan Result Example
  slug: red-hat-quay-security-scan-result-example
- key_count: 3
  name: Red Hat Quay Tag List Example
  slug: red-hat-quay-tag-list-example
- key_count: 4
  name: Red Hat Quay User Example
  slug: red-hat-quay-user-example
- key_count: 13
  name: Red Hat Satellite Host Example
  slug: red-hat-satellite-host-example
- key_count: 5
  name: Red Hat Satellite Paginated Content View List Example
  slug: red-hat-satellite-paginated-content-view-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Environment List Example
  slug: red-hat-satellite-paginated-environment-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Errata List Example
  slug: red-hat-satellite-paginated-errata-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Host Group List Example
  slug: red-hat-satellite-paginated-host-group-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Host List Example
  slug: red-hat-satellite-paginated-host-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Organization List Example
  slug: red-hat-satellite-paginated-organization-list-example
- key_count: 5
  name: Red Hat Satellite Paginated Repository List Example
  slug: red-hat-satellite-paginated-repository-list-example
finops:
- has_sources: true
  method: derived
  name: Red Hat Finops
  primary_unit: subscription
  service_category: ''
  slug: red-hat-finops
  template: false
image: https://www.redhat.com/cms/managed-files/Logo-Red_Hat-A-Standard-RGB.svg
json_schemas:
- name: AddonList
  property_count: 5
  slug: red-hat-addon-list
- name: Error
  property_count: 1
  slug: red-hat-ansible-automation-platform-error
- name: Inventory
  property_count: 10
  slug: red-hat-ansible-automation-platform-inventory
- name: Job
  property_count: 13
  slug: red-hat-ansible-automation-platform-job
- name: JobTemplate
  property_count: 17
  slug: red-hat-ansible-automation-platform-job-template
- name: PaginatedCredentialList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-credential-list
- name: PaginatedInventoryList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-inventory-list
- name: PaginatedJobList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-job-list
- name: PaginatedJobTemplateList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-job-template-list
- name: PaginatedList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-list
- name: PaginatedProjectList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-project-list
- name: Red Hat Ansible Automation Platform Job
  property_count: 22
  slug: red-hat-ansible-job
- name: Client
  property_count: 12
  slug: red-hat-client
- name: CloudProviderList
  property_count: 5
  slug: red-hat-cloud-provider-list
- name: CloudRegionList
  property_count: 5
  slug: red-hat-cloud-region-list
- name: ClusterList
  property_count: 5
  slug: red-hat-cluster-list
- name: Cluster
  property_count: 13
  slug: red-hat-cluster
- name: Group
  property_count: 4
  slug: red-hat-group
- name: Host
  property_count: 13
  slug: red-hat-host
- name: IdentityProviderList
  property_count: 5
  slug: red-hat-identity-provider-list
- name: IdentityProviderRepresentation
  property_count: 5
  slug: red-hat-identity-provider-representation
- name: IdentityProvider
  property_count: 7
  slug: red-hat-identity-provider
- name: Red Hat Insights Advisory
  property_count: 13
  slug: red-hat-insights-advisory
- name: PaginatedRuleList
  property_count: 1
  slug: red-hat-insights-paginated-rule-list
- name: PaginatedSystemList
  property_count: 1
  slug: red-hat-insights-paginated-system-list
- name: PaginationLinks
  property_count: 4
  slug: red-hat-insights-pagination-links
- name: PaginationMeta
  property_count: 1
  slug: red-hat-insights-pagination-meta
- name: Rule
  property_count: 12
  slug: red-hat-insights-rule
- name: RuleStats
  property_count: 3
  slug: red-hat-insights-rule-stats
- name: System
  property_count: 10
  slug: red-hat-insights-system
- name: SystemStats
  property_count: 3
  slug: red-hat-insights-system-stats
- name: Topic
  property_count: 6
  slug: red-hat-insights-topic
- name: Inventory
  property_count: 10
  slug: red-hat-inventory
- name: Job
  property_count: 13
  slug: red-hat-job
- name: JobTemplate
  property_count: 17
  slug: red-hat-job-template
- name: Client
  property_count: 12
  slug: red-hat-keycloak-admin-client
- name: Group
  property_count: 4
  slug: red-hat-keycloak-admin-group
- name: IdentityProviderRepresentation
  property_count: 5
  slug: red-hat-keycloak-admin-identity-provider-representation
- name: Realm
  property_count: 12
  slug: red-hat-keycloak-admin-realm
- name: Role
  property_count: 5
  slug: red-hat-keycloak-admin-role
- name: User
  property_count: 11
  slug: red-hat-keycloak-admin-user
- name: MachinePoolList
  property_count: 5
  slug: red-hat-machine-pool-list
- name: MachinePool
  property_count: 7
  slug: red-hat-machine-pool
- name: AddonList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-addon-list
- name: CloudProviderList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cloud-provider-list
- name: CloudRegionList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cloud-region-list
- name: ClusterList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cluster-list
- name: Cluster
  property_count: 13
  slug: red-hat-openshift-cluster-manager-cluster
- name: Error
  property_count: 5
  slug: red-hat-openshift-cluster-manager-error
- name: IdentityProviderList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-identity-provider-list
- name: IdentityProvider
  property_count: 7
  slug: red-hat-openshift-cluster-manager-identity-provider
- name: MachinePoolList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-machine-pool-list
- name: MachinePool
  property_count: 7
  slug: red-hat-openshift-cluster-manager-machine-pool
- name: SubscriptionList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-subscription-list
- name: VersionList
  property_count: 5
  slug: red-hat-openshift-cluster-manager-version-list
- name: Red Hat OpenShift Cluster
  property_count: 15
  slug: red-hat-openshift-cluster
- name: Organization
  property_count: 5
  slug: red-hat-organization
- name: PaginatedContentViewList
  property_count: 5
  slug: red-hat-paginated-content-view-list
- name: PaginatedCredentialList
  property_count: 4
  slug: red-hat-paginated-credential-list
- name: PaginatedEnvironmentList
  property_count: 5
  slug: red-hat-paginated-environment-list
- name: PaginatedErrataList
  property_count: 5
  slug: red-hat-paginated-errata-list
- name: PaginatedHostGroupList
  property_count: 5
  slug: red-hat-paginated-host-group-list
- name: PaginatedHostList
  property_count: 5
  slug: red-hat-paginated-host-list
- name: PaginatedInventoryList
  property_count: 4
  slug: red-hat-paginated-inventory-list
- name: PaginatedJobList
  property_count: 4
  slug: red-hat-paginated-job-list
- name: PaginatedJobTemplateList
  property_count: 4
  slug: red-hat-paginated-job-template-list
- name: PaginatedList
  property_count: 4
  slug: red-hat-paginated-list
- name: PaginatedOrganizationList
  property_count: 5
  slug: red-hat-paginated-organization-list
- name: PaginatedProjectList
  property_count: 4
  slug: red-hat-paginated-project-list
- name: PaginatedRepositoryList
  property_count: 5
  slug: red-hat-paginated-repository-list
- name: PaginatedRuleList
  property_count: 3
  slug: red-hat-paginated-rule-list
- name: PaginatedSystemList
  property_count: 3
  slug: red-hat-paginated-system-list
- name: Organization
  property_count: 5
  slug: red-hat-quay-organization
- name: RepositoryList
  property_count: 2
  slug: red-hat-quay-repository-list
- name: Repository
  property_count: 7
  slug: red-hat-quay-repository
- name: RobotAccount
  property_count: 4
  slug: red-hat-quay-robot-account
- name: SecurityScanResult
  property_count: 2
  slug: red-hat-quay-security-scan-result
- name: TagList
  property_count: 3
  slug: red-hat-quay-tag-list
- name: User
  property_count: 4
  slug: red-hat-quay-user
- name: Realm
  property_count: 12
  slug: red-hat-realm
- name: RepositoryList
  property_count: 2
  slug: red-hat-repository-list
- name: Repository
  property_count: 7
  slug: red-hat-repository
- name: RobotAccount
  property_count: 4
  slug: red-hat-robot-account
- name: Role
  property_count: 5
  slug: red-hat-role
- name: Rule
  property_count: 12
  slug: red-hat-rule
- name: RuleStats
  property_count: 3
  slug: red-hat-rule-stats
- name: Host
  property_count: 13
  slug: red-hat-satellite-host
- name: PaginatedContentViewList
  property_count: 5
  slug: red-hat-satellite-paginated-content-view-list
- name: PaginatedEnvironmentList
  property_count: 5
  slug: red-hat-satellite-paginated-environment-list
- name: PaginatedErrataList
  property_count: 5
  slug: red-hat-satellite-paginated-errata-list
- name: PaginatedHostGroupList
  property_count: 5
  slug: red-hat-satellite-paginated-host-group-list
- name: PaginatedHostList
  property_count: 5
  slug: red-hat-satellite-paginated-host-list
- name: PaginatedOrganizationList
  property_count: 5
  slug: red-hat-satellite-paginated-organization-list
- name: PaginatedRepositoryList
  property_count: 5
  slug: red-hat-satellite-paginated-repository-list
- name: SecurityScanResult
  property_count: 2
  slug: red-hat-security-scan-result
- name: SubscriptionList
  property_count: 5
  slug: red-hat-subscription-list
- name: System
  property_count: 10
  slug: red-hat-system
- name: SystemStats
  property_count: 3
  slug: red-hat-system-stats
- name: TagList
  property_count: 3
  slug: red-hat-tag-list
- name: Topic
  property_count: 6
  slug: red-hat-topic
- name: User_2
  property_count: 4
  slug: red-hat-user-2
- name: User
  property_count: 11
  slug: red-hat-user
- name: VersionList
  property_count: 5
  slug: red-hat-version-list
json_structures:
- name: Red Hat Ansible Automation Platform Error Structure
  property_count: 1
  slug: red-hat-ansible-automation-platform-error-structure
- name: Red Hat Ansible Automation Platform Inventory Structure
  property_count: 10
  slug: red-hat-ansible-automation-platform-inventory-structure
- name: Red Hat Ansible Automation Platform Job Structure
  property_count: 13
  slug: red-hat-ansible-automation-platform-job-structure
- name: Red Hat Ansible Automation Platform Job Template Structure
  property_count: 17
  slug: red-hat-ansible-automation-platform-job-template-structure
- name: Red Hat Ansible Automation Platform Paginated Credential List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-credential-list-structure
- name: Red Hat Ansible Automation Platform Paginated Inventory List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-inventory-list-structure
- name: Red Hat Ansible Automation Platform Paginated Job List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-job-list-structure
- name: Red Hat Ansible Automation Platform Paginated Job Template List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-job-template-list-structure
- name: Red Hat Ansible Automation Platform Paginated List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-list-structure
- name: Red Hat Ansible Automation Platform Paginated Project List Structure
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-project-list-structure
- name: Red Hat Insights Paginated Rule List Structure
  property_count: 1
  slug: red-hat-insights-paginated-rule-list-structure
- name: Red Hat Insights Paginated System List Structure
  property_count: 1
  slug: red-hat-insights-paginated-system-list-structure
- name: Red Hat Insights Pagination Links Structure
  property_count: 4
  slug: red-hat-insights-pagination-links-structure
- name: Red Hat Insights Pagination Meta Structure
  property_count: 1
  slug: red-hat-insights-pagination-meta-structure
- name: Red Hat Insights Rule Stats Structure
  property_count: 3
  slug: red-hat-insights-rule-stats-structure
- name: Red Hat Insights Rule Structure
  property_count: 12
  slug: red-hat-insights-rule-structure
- name: Red Hat Insights System Stats Structure
  property_count: 3
  slug: red-hat-insights-system-stats-structure
- name: Red Hat Insights System Structure
  property_count: 10
  slug: red-hat-insights-system-structure
- name: Red Hat Insights Topic Structure
  property_count: 6
  slug: red-hat-insights-topic-structure
- name: Red Hat Keycloak Admin Client Structure
  property_count: 12
  slug: red-hat-keycloak-admin-client-structure
- name: Red Hat Keycloak Admin Group Structure
  property_count: 4
  slug: red-hat-keycloak-admin-group-structure
- name: Red Hat Keycloak Admin Identity Provider Representation Structure
  property_count: 5
  slug: red-hat-keycloak-admin-identity-provider-representation-structure
- name: Red Hat Keycloak Admin Realm Structure
  property_count: 12
  slug: red-hat-keycloak-admin-realm-structure
- name: Red Hat Keycloak Admin Role Structure
  property_count: 5
  slug: red-hat-keycloak-admin-role-structure
- name: Red Hat Keycloak Admin User Structure
  property_count: 11
  slug: red-hat-keycloak-admin-user-structure
- name: Red Hat Openshift Cluster Manager Addon List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-addon-list-structure
- name: Red Hat Openshift Cluster Manager Cloud Provider List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cloud-provider-list-structure
- name: Red Hat Openshift Cluster Manager Cloud Region List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cloud-region-list-structure
- name: Red Hat Openshift Cluster Manager Cluster List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-cluster-list-structure
- name: Red Hat Openshift Cluster Manager Cluster Structure
  property_count: 13
  slug: red-hat-openshift-cluster-manager-cluster-structure
- name: Red Hat Openshift Cluster Manager Error Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-error-structure
- name: Red Hat Openshift Cluster Manager Identity Provider List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-identity-provider-list-structure
- name: Red Hat Openshift Cluster Manager Identity Provider Structure
  property_count: 7
  slug: red-hat-openshift-cluster-manager-identity-provider-structure
- name: Red Hat Openshift Cluster Manager Machine Pool List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-machine-pool-list-structure
- name: Red Hat Openshift Cluster Manager Machine Pool Structure
  property_count: 7
  slug: red-hat-openshift-cluster-manager-machine-pool-structure
- name: Red Hat Openshift Cluster Manager Subscription List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-subscription-list-structure
- name: Red Hat Openshift Cluster Manager Version List Structure
  property_count: 5
  slug: red-hat-openshift-cluster-manager-version-list-structure
- name: Red Hat Quay Organization Structure
  property_count: 5
  slug: red-hat-quay-organization-structure
- name: Red Hat Quay Repository List Structure
  property_count: 2
  slug: red-hat-quay-repository-list-structure
- name: Red Hat Quay Repository Structure
  property_count: 7
  slug: red-hat-quay-repository-structure
- name: Red Hat Quay Robot Account Structure
  property_count: 4
  slug: red-hat-quay-robot-account-structure
- name: Red Hat Quay Security Scan Result Structure
  property_count: 2
  slug: red-hat-quay-security-scan-result-structure
- name: Red Hat Quay Tag List Structure
  property_count: 3
  slug: red-hat-quay-tag-list-structure
- name: Red Hat Quay User Structure
  property_count: 4
  slug: red-hat-quay-user-structure
- name: Red Hat Satellite Host Structure
  property_count: 13
  slug: red-hat-satellite-host-structure
- name: Red Hat Satellite Paginated Content View List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-content-view-list-structure
- name: Red Hat Satellite Paginated Environment List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-environment-list-structure
- name: Red Hat Satellite Paginated Errata List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-errata-list-structure
- name: Red Hat Satellite Paginated Host Group List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-host-group-list-structure
- name: Red Hat Satellite Paginated Host List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-host-list-structure
- name: Red Hat Satellite Paginated Organization List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-organization-list-structure
- name: Red Hat Satellite Paginated Repository List Structure
  property_count: 5
  slug: red-hat-satellite-paginated-repository-list-structure
jsonld:
- class_count: 0
  name: Red Hat Ansible Automation Platform Context
  property_count: 0
  slug: red-hat-ansible-automation-platform-context
- class_count: 1
  name: Red Hat Context
  property_count: 55
  slug: red-hat-context
- class_count: 0
  name: Red Hat Insights Context
  property_count: 0
  slug: red-hat-insights-context
- class_count: 0
  name: Red Hat Keycloak Admin Context
  property_count: 0
  slug: red-hat-keycloak-admin-context
- class_count: 0
  name: Red Hat Openshift Cluster Manager Context
  property_count: 0
  slug: red-hat-openshift-cluster-manager-context
- class_count: 0
  name: Red Hat Quay Context
  property_count: 0
  slug: red-hat-quay-context
- class_count: 0
  name: Red Hat Satellite Context
  property_count: 0
  slug: red-hat-satellite-context
layout: provider
mcp_servers:
- description: Red Hat ships official Model Context Protocol servers as part of its AI portfolio rather than a single company-wide hosted endpoint. The primary one is the MCP server for Red Hat OpenShift (technology
  name: Red Hat MCP Server
  slug: red-hat-mcp-yml
modified: '2026-08-21'
name: Red Hat
nav: Providers
network: true
overview: 'Red Hat is listed with 75 APIs on the [APIs.io](https://apis.io/) network, including Streams for Apache Kafka Bridge API, Notifications API, Add-Ons API, and 72 more. Tagged areas include Red Hat, Cloud, Containers, Enterprise, and Hybrid Cloud.


  The Red Hat catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 7 JSON-LD contexts, and 4 Spectral governance rulesets.


  Red Hat''s developer surface includes getting-started guide, authentication, changelog, CLI, sandbox, developer portal, documentation, and 110 more developer resources.'
plans:
- name: Red Hat Plans Pricing
  plan_count: 3
  slug: red-hat-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Red Hat Rate Limits
  slug: red-hat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Red Hat — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: red-hat-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: red-hat-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Red Hat API Rules
  rule_count: 69
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 15
  slug: red-hat-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Red Hat API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: red-hat-spectral-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.57
  coverage:
    artifact_dirs: 55
    catalog_earned: 64.0
    catalog_earned_first_party: 12.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 36.0
    developer_ergonomics: 75.0
    discoverability: 63.3
    operational_transparency: 66.7
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 52.5
      derived: 40
      marker_coverage: 100.0
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/red-hat/red-hat-2026-06-20T192726.png
security:
- kind: authentication
  name: Red Hat Authentication
  slug: red-hat-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Red Hat Domain Security
  slug: red-hat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat Vulnerability Disclosure
  slug: red-hat-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Red Hat Trust Center
  slug: red-hat-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO 27001, ISO 27017, ISO 27018, PCI DSS 4.0, FIPS 140-2, FIPS 140-3, Common Criteria, FedRAMP High
skill_count: 4
skills:
- name: red-hat-cancel-job
  slug: red-hat-cancel-job
  url: https://artifacts.apis.io/red-hat/skills/red-hat-cancel-job.md
- name: clusters
  slug: red-hat-clusters-skill
  url: https://artifacts.apis.io/red-hat/skills/red-hat-clusters-skill.md
- name: red-hat-create-client
  slug: red-hat-create-client
  url: https://artifacts.apis.io/red-hat/skills/red-hat-create-client.md
- name: red-hat-inventory-management
  slug: red-hat-inventory-management
  url: https://artifacts.apis.io/red-hat/skills/red-hat-inventory-management.md
slug: red-hat
tags:
- Red Hat
- Cloud
- Containers
- Enterprise
- Hybrid Cloud
- Kubernetes
- Linux
- Open Source
website: https://www.redhat.com
---
