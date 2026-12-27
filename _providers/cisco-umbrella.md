---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 3
  name: Cisco Umbrella Agentic Access
  operation_count: 256
  slug: cisco-umbrella-agentic-access
  summary_line: 256 operations · 79 acting · 3 human-in-the-loop
api_count: 52
apis:
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Activities API from Cisco Umbrella — 1 operation(s) for activities.
  name: Cisco Umbrella Activities API
  phrasing_intents:
  - id: listActivities
    intent: List user behavioral analysis activities
    question: What user behavioral activities have been recorded in Cloudlock?
  phrasing_ops: 1
  slug: cisco-umbrella-activities-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Activity API from Cisco Umbrella — 7 operation(s) for activity.
  name: Cisco Umbrella Activity API
  phrasing_intents:
  - id: getActivities
    intent: List all DNS, proxy, firewall and IPS activity
    question: Can I pull every DNS, proxy, firewall and IPS activity across my network in one call?
  - id: getActivityDns
    intent: List DNS activity
    question: What DNS queries did my users make in a given period?
  - id: getActivityProxy
    intent: List proxy activity
    question: Which web requests were logged through the proxy in a timeframe?
  - id: getActivityFirewall
    intent: List firewall activity
    question: What firewall rule matches blocked traffic on a given IP and port?
  - id: getActivityIntrusion
    intent: List IPS activity
    question: Which intrusion prevention signatures triggered in a time window?
  - id: getActivityIP
    intent: List IP activity (deprecated)
    question: Is the IP activity endpoint still available for firewall and IPS traffic?
  - id: getActivityAmpRetrospective
    intent: List AMP retrospective activity
    question: Can I look up malware detections by SHA-256 hash retrospectively?
  phrasing_ops: 7
  slug: cisco-umbrella-activity-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The API Keys API from Cisco Umbrella — 3 operation(s) for api keys.
  name: Cisco Umbrella API Keys API
  phrasing_intents:
  - id: getAPIKeys
    intent: List API keys
    question: Which API keys has my organization created?
  - id: createAPIKeys
    intent: Create an API key
    question: How do I generate a new API key with limited scopes?
  - id: getAPIKey
    intent: Get an API key
    question: What scopes and allowed IPs does a particular API key have?
  - id: deleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key my team no longer uses?
  - id: patchAPIKey
    intent: Update an API key
    question: Can I rotate the secret of an existing API key?
  - id: refreshApiKey
    intent: Rotate an API key's secret
    question: How do I rotate the secret of an API key without creating a new one?
  phrasing_ops: 6
  slug: cisco-umbrella-api-keys-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: API Usage reports
  name: Cisco Umbrella API Usage Report API
  phrasing_intents:
  - id: getAPIUsageRequests
    intent: Report API requests made by client programs
    question: How many API requests did each client program make in a time period?
  - id: getAPIUsageResponses
    intent: Report API responses and status codes
    question: How many API responses were returned in a period, and how many failed?
  - id: getAPIUsageKeys
    intent: Report API key usage counts
    question: Which API keys made the most requests in a time period?
  - id: getAPIUsageSummary
    intent: Summarize total API requests and failures
    question: What is the total number of API requests and how many failed in a period?
  phrasing_ops: 4
  slug: cisco-umbrella-api-usage-report-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Application Categories API from Cisco Umbrella — 1 operation(s) for application categories.
  name: Cisco Umbrella Application Categories API
  phrasing_intents:
  - id: getApplicationCategories
    intent: List application categories
    question: What application categories are in my network traffic?
  phrasing_ops: 1
  slug: cisco-umbrella-application-categories-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Manage the application lists and the internet destinations in the application lists.
  name: Cisco Umbrella Application Lists API
  phrasing_intents:
  - id: getApplicationLists
    intent: List application lists
    question: Which application lists exist in my organization?
  - id: createApplicationList
    intent: Create an application list
    question: How do I create a new application list for my organization?
  - id: getApplicationList
    intent: Get an application list
    question: What applications and categories are in a particular application list?
  - id: putApplicationList
    intent: Update an application list
    question: How do I change the applications in an existing application list?
  - id: deleteApplicationList
    intent: Delete an application list
    question: How do I delete an application list?
  - id: updateUsageApplications
    intent: Get application usage across lists
    question: Which applications are used most across my application lists?
  phrasing_ops: 6
  slug: cisco-umbrella-application-lists-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Applications API from Cisco Umbrella — 6 operation(s) for applications.
  name: Cisco Umbrella Applications API
  phrasing_intents:
  - id: getApplicationsAppDiscovery
    intent: List discovered applications
    question: Which applications have been discovered in my network?
  - id: patchApplications
    intent: Bulk update application labels
    question: Can I approve or reject several discovered applications in one request?
  - id: getApplication
    intent: Get a discovered application
    question: What is the name and category of a specific discovered application?
  - id: updateApplication
    intent: Label one discovered application
    question: Can I mark a single discovered application as approved or under audit?
  - id: getApplicationRisk
    intent: Get the risk score of an application
    question: How risky is a particular discovered application?
  - id: getApplicationIdentities
    intent: List identities for an application
    question: Which identities are associated with a discovered application?
  - id: getApplicationAttributes
    intent: List attributes of an application
    question: What attributes are recorded for a discovered application?
  - id: getApplicationsInfo
    intent: Get summary info about discovered applications
    question: How many discovered applications are there in total?
  phrasing_ops: 8
  slug: cisco-umbrella-applications-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Apps API from Cisco Umbrella — 4 operation(s) for apps.
  name: Cisco Umbrella Apps API
  phrasing_intents:
  - id: listApplications
    intent: List the organization's installed applications
    question: Which SaaS applications are installed in my organization?
  - id: listApplicationAccessScopes
    intent: List the access scopes of an application
    question: What permissions does a particular application have?
  - id: updateAppsClassification
    intent: Update an application's classification
    question: Can I change the classification of an application?
  - id: listApplicationInstallations
    intent: List where an application is installed
    question: Where is a given application installed?
  phrasing_ops: 4
  slug: cisco-umbrella-apps-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The AS Information for a Domain API from Cisco Umbrella — 2 operation(s) for as information for a domain.
  name: Cisco Umbrella AS Information for a Domain API
  phrasing_intents:
  - id: getBgpRoutesIp
    intent: Find the AS and IP prefixes for an IP
    question: Which autonomous system owns a given IP address?
  - id: getBgpRoutesAsn
    intent: List the IP prefixes of an autonomous system
    question: What IP ranges does an autonomous system cover?
  phrasing_ops: 2
  slug: cisco-umbrella-as-information-for-a-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Bandwidth by Hour API from Cisco Umbrella — 1 operation(s) for bandwidth by hour.
  name: Cisco Umbrella Bandwidth by Hour API
  phrasing_intents:
  - id: getBandwidthByHour
    intent: Get hourly proxy bandwidth usage
    question: How many bytes did my proxy traffic use each hour?
  phrasing_ops: 1
  slug: cisco-umbrella-bandwidth-by-hour-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Bandwidth by Timerange API from Cisco Umbrella — 1 operation(s) for bandwidth by timerange.
  name: Cisco Umbrella Bandwidth by Timerange API
  phrasing_intents:
  - id: getBandwidthByTimerange
    intent: Get bandwidth bytes in a time range
    question: How many bytes did my proxy traffic use between two times?
  phrasing_ops: 1
  slug: cisco-umbrella-bandwidth-by-timerange-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Cisco Secure Malware Analytics Integration API from Cisco Umbrella — 5 operation(s) for cisco secure malware analytics integration.
  name: Cisco Umbrella Cisco Secure Malware Analytics Integration API
  phrasing_intents:
  - id: getSamplesDestination
    intent: List samples associated with a domain, IP or URL
    question: Which malware samples are associated with a domain or IP?
  - id: getSampleHash
    intent: Get details about one malware sample by hash
    question: What does a single malware sample hash reveal about the malware?
  - id: getSampleHashArtifacts
    intent: List samples related to a malware sample
    question: What other samples are related to a given malware sample?
  - id: getSampleHashConnections
    intent: List network connections tied to a malware sample
    question: Which domains and IPs did a malware sample connect to?
  - id: getSampleHashBehaviors
    intent: List behaviors of a malware sample
    question: What actions or properties does a malware sample exhibit?
  phrasing_ops: 5
  slug: cisco-umbrella-cisco-secure-malware-analytics-integration-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Cnames API from Cisco Umbrella — 2 operation(s) for cnames.
  name: Cisco Umbrella Cnames API
  phrasing_intents:
  - id: getCnames
    intent: List service provider console CNAMEs
    question: Which CNAMEs are configured for the service providers console?
  - id: createCname
    intent: Add a CNAME to the service providers console
    question: How do I add a CNAME record for the service providers console?
  - id: getCname
    intent: Get a service provider console CNAME
    question: What does one CNAME for the service providers console contain?
  - id: updateCname
    intent: Update a service provider console CNAME
    question: How do I change the CNAME record on the service providers console?
  - id: deleteCname
    intent: Delete a service provider console CNAME
    question: How do I remove a CNAME from the service providers console?
  phrasing_ops: 5
  slug: cisco-umbrella-cnames-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Co-occurrences for a Domain API from Cisco Umbrella — 1 operation(s) for co-occurrences for a domain.
  name: Cisco Umbrella Co-occurrences for a Domain API
  phrasing_intents:
  - id: getRecommendationsName
    intent: List domains that co-occur with a domain
    question: Which domains are accessed at the same time as a given domain?
  phrasing_ops: 1
  slug: cisco-umbrella-co-occurrences-for-a-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Contacts API from Cisco Umbrella — 2 operation(s) for contacts.
  name: Cisco Umbrella Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts for the service providers console
    question: Which contacts are configured for the service providers console?
  - id: createContact
    intent: Add a contact to the service providers console
    question: How do I add a new contact to the service providers console?
  - id: getContact
    intent: Get a contact from the service providers console
    question: How do I look up one contact record in the service providers console?
  - id: updateContact
    intent: Update a contact in the service providers console
    question: How do I change an existing contact in the service providers console?
  - id: deleteContact
    intent: Delete a contact from the service providers console
    question: How do I remove a contact from the service providers console?
  phrasing_ops: 5
  slug: cisco-umbrella-contacts-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Data Center API from Cisco Umbrella — 1 operation(s) for data center.
  name: Cisco Umbrella Data Center API
  phrasing_intents:
  - id: getDatacenters
    intent: List IPsec-enabled data centers
    question: Which data centers in my organization have IPsec enabled?
  phrasing_ops: 1
  slug: cisco-umbrella-data-center-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Debugging API from Cisco Umbrella — 4 operation(s) for debugging.
  name: Cisco Umbrella Debugging API
  phrasing_intents:
  - id: getOrgTunnelState
    intent: List all tunnel states
    question: What is the state of every tunnel in my organization?
  - id: getTunnelState
    intent: Get one tunnel's state
    question: Is a specific tunnel up or down?
  - id: getTunnelErrorEvents
    intent: List a tunnel's recent error events
    question: What errors has a tunnel reported recently?
  - id: getTunnelGlobalErrorEvents
    intent: List global errors from a tunnel's source IP
    question: Which global errors came from a tunnel's source IP?
  phrasing_ops: 4
  slug: cisco-umbrella-debugging-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Deployment Status API from Cisco Umbrella — 1 operation(s) for deployment status.
  name: Cisco Umbrella Deployment Status API
  phrasing_intents:
  - id: getDeploymentStatus
    intent: Get deployment status for a timeframe
    question: What is the deployment status of my Umbrella deployment over a given period?
  phrasing_ops: 1
  slug: cisco-umbrella-deployment-status-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Destination Lists
  name: Cisco Umbrella Destination Lists API
  phrasing_intents:
  - id: getDestinationLists
    intent: List destination lists
    question: What destination lists exist in my organization?
  - id: createDestinationList
    intent: Create a destination list
    question: How do I block a set of domains by creating a destination list?
  - id: updateDestinationLists
    intent: Rename a destination list
    question: Can I rename an existing destination list?
  - id: deleteDestinationList
    intent: Delete a destination list
    question: How do I remove a destination list I no longer use?
  - id: getDestinationList
    intent: Get a destination list
    question: What destinations are in a particular destination list?
  phrasing_ops: 5
  slug: cisco-umbrella-destination-lists-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Destinations
  name: Cisco Umbrella Destinations API
  phrasing_intents:
  - id: getDestinations
    intent: List destinations in a destination list
    question: Which destinations are in one of my destination lists?
  - id: createDestinations
    intent: Add destinations to a destination list
    question: How do I add a domain to a destination list?
  - id: deleteDestinations
    intent: Remove destinations from a destination list
    question: How do I remove domains from a destination list?
  phrasing_ops: 3
  slug: cisco-umbrella-destinations-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Domain Status and Categorization API from Cisco Umbrella — 2 operation(s) for domain status and categorization.
  name: Cisco Umbrella Domain Status and Categorization API
  phrasing_intents:
  - id: getDomainsCategorization
    intent: Look up one domain's status and category
    question: Is a single domain safe, malicious or undetermined?
  - id: postDomainsCategorization
    intent: Check status and categories for many domains
    question: Can I check the security status of a batch of domains at once?
  phrasing_ops: 2
  slug: cisco-umbrella-domain-status-and-categorization-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Domain Volume API from Cisco Umbrella — 1 operation(s) for domain volume.
  name: Cisco Umbrella Domain Volume API
  phrasing_intents:
  - id: getDomainVolume
    intent: Get a domain's search volume over time
    question: How many times has a domain been searched in the last 30 days?
  phrasing_ops: 1
  slug: cisco-umbrella-domain-volume-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Entities API from Cisco Umbrella — 1 operation(s) for entities.
  name: Cisco Umbrella Entities API
  phrasing_intents:
  - id: listEntities
    intent: List assets and their exposure
    question: Which documents in my organization have exposure above a certain level?
  phrasing_ops: 1
  slug: cisco-umbrella-entities-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Identities API from Cisco Umbrella — 1 operation(s) for identities.
  name: Cisco Umbrella Identities API
  phrasing_intents:
  - id: getProtocolIdentities
    intent: List identities for a protocol
    question: Which identities are talking to a given protocol, like DNS or HTTP?
  phrasing_ops: 1
  slug: cisco-umbrella-identities-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Identity Distribution API from Cisco Umbrella — 2 operation(s) for identity distribution.
  name: Cisco Umbrella Identity Distribution API
  phrasing_intents:
  - id: getIdentityDistribution
    intent: Count requests by identity type
    question: How many requests did each identity type generate?
  - id: getIdentityDistributionType
    intent: Count requests by user identity for a traffic type
    question: How many requests come from each user identity for a given traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-identity-distribution-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Incident Aggregates API from Cisco Umbrella — 3 operation(s) for incident aggregates.
  name: Cisco Umbrella Incident Aggregates API
  phrasing_intents:
  - id: listIncidentAggregatesPolicies
    intent: Aggregate incidents by policy
    question: How many incidents are happening per policy?
  - id: listIncidentAggregatesStatus
    intent: Get incident status aggregates
    question: What is the status breakdown of my incidents?
  - id: listIncidentAggregatesUsers
    intent: See incident status for each user
    question: Which users are behind the most cloud activity incidents?
  phrasing_ops: 3
  slug: cisco-umbrella-incident-aggregates-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Incident Entities API from Cisco Umbrella — 1 operation(s) for incident entities.
  name: Cisco Umbrella Incident Entities API
  phrasing_intents:
  - id: listIncidentEntities
    intent: Get entity details from an incident
    question: Which entity was involved in a Cloudlock incident?
  phrasing_ops: 1
  slug: cisco-umbrella-incident-entities-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Incidents API from Cisco Umbrella — 2 operation(s) for incidents.
  name: Cisco Umbrella Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List CloudLock incidents
    question: What data loss incidents were triggered by CloudLock policies?
  - id: getIncident
    intent: Get a CloudLock incident
    question: What details does CloudLock have about one specific incident?
  - id: updateIncident
    intent: Update a CloudLock incident
    question: Can I change the status of an incident I already reviewed?
  phrasing_ops: 3
  slug: cisco-umbrella-incidents-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Internal Domains API from Cisco Umbrella — 2 operation(s) for internal domains.
  name: Cisco Umbrella Internal Domains API
  phrasing_intents:
  - id: createInternalDomain
    intent: Add an internal domain
    question: How do I add a domain that internal users should never leave?
  - id: listInternalDomains
    intent: List internal domains
    question: Which domains are marked as internal in my organization?
  - id: getInternalDomain
    intent: Get an internal domain
    question: What sites is a given internal domain applied to?
  - id: updateInternalDomain
    intent: Update an internal domain
    question: Can I change the description of an existing internal domain?
  - id: deleteInternalDomain
    intent: Delete an internal domain
    question: How do I remove an internal domain from my organization?
  phrasing_ops: 5
  slug: cisco-umbrella-internal-domains-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Internal Networks API from Cisco Umbrella — 3 operation(s) for internal networks.
  name: Cisco Umbrella Internal Networks API
  phrasing_intents:
  - id: createInternalNetwork
    intent: Create an internal network
    question: How do I add an internal network for DNS policies?
  - id: listInternalNetworks
    intent: List internal networks
    question: Which internal networks are defined in my organization?
  - id: getInternalNetwork
    intent: Get an internal network
    question: What IP and prefix does a given internal network have?
  - id: updateInternalNetwork
    intent: Update an internal network
    question: How do I change the IP or prefix of an existing internal network?
  - id: deleteInternalNetwork
    intent: Delete an internal network
    question: How do I remove an internal network I no longer use?
  - id: listInternalNetworkPolicies
    intent: List policies for an internal network
    question: Which DNS or Web policies use a given internal network?
  phrasing_ops: 6
  slug: cisco-umbrella-internal-networks-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The IP Libraries API from Cisco Umbrella — 4 operation(s) for ip libraries.
  name: Cisco Umbrella IP Libraries API
  phrasing_intents:
  - id: deleteEntriesIpSuspicious
    intent: Delete suspicious IPs
    question: How do I remove custom suspicious IP addresses?
  - id: listEntriesIpSuspicious
    intent: List suspicious IP feeds
    question: Which IP addresses are on my suspicious IP feed?
  - id: importCsvEntriesIpSuspicious
    intent: Import a CSV of suspicious IPs
    question: How do I upload a CSV file of suspicious IP addresses?
  - id: updateEntryIpSuspicious
    intent: Update a suspicious IP entry
    question: How do I change the expiration date of a suspicious IP?
  - id: deleteEntriesIpTrusted
    intent: Delete trusted IPs
    question: How do I remove trusted IP addresses?
  - id: listEntriesTrustedIp
    intent: List trusted IP feeds
    question: Which IP addresses are on my trusted IP feed?
  - id: importCsvEntriesIpTrusted
    intent: Import a CSV of trusted IPs
    question: How do I upload a CSV file of trusted IP addresses?
  - id: updateEntryIpTrusted
    intent: Update a trusted IP entry
    question: How do I change the name or description of a trusted IP?
  phrasing_ops: 8
  slug: cisco-umbrella-ip-libraries-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Logos API from Cisco Umbrella — 2 operation(s) for logos.
  name: Cisco Umbrella Logos API
  phrasing_intents:
  - id: getLogos
    intent: List service provider console logos
    question: What logos are configured for the service providers console?
  - id: createLogo
    intent: Add a logo to the service providers console
    question: How do I upload a new logo for the service providers console?
  - id: getLogo
    intent: Get one service provider console logo
    question: Can I fetch a single logo configured for the service providers console?
  - id: updateLogo
    intent: Update a service provider console logo
    question: How do I change the image URL of an existing console logo?
  - id: deleteLogo
    intent: Delete a service provider console logo
    question: How do I remove a logo from the service providers console?
  phrasing_ops: 5
  slug: cisco-umbrella-logos-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Managed Providers API from Cisco Umbrella — 2 operation(s) for managed providers.
  name: Cisco Umbrella Managed Providers API
  phrasing_intents:
  - id: createManagedProviderCustomer
    intent: Create a managed provider customer
    question: How do I add a new customer to my managed provider account?
  - id: listManagedProviderCustomers
    intent: List managed provider customers
    question: Which customers are managed by my provider account?
  - id: getManagedProviderCustomer
    intent: Get a managed provider customer
    question: What are the details of one managed provider customer?
  - id: deleteMangedProviderCustomer
    intent: Delete a managed provider customer
    question: How do I remove a customer from my managed provider account?
  - id: updateManagedProviderCustomer
    intent: Update a managed provider customer
    question: Can I change the name or seat count of a managed provider customer?
  phrasing_ops: 5
  slug: cisco-umbrella-managed-providers-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Umbrella Network Device Management
  name: Cisco Umbrella Network Devices API
  phrasing_intents:
  - id: createNetworkDevice
    intent: Register a network device
    question: How do I register a new router or switch as a network device?
  - id: getAllNetworkDevices
    intent: List network devices
    question: Which network devices are registered in my organization?
  - id: updateNetworkDevice
    intent: Rename a network device
    question: Can I change the name of an existing network device?
  - id: getNetworkDevice
    intent: Get a network device
    question: What model and serial number does a particular network device have?
  - id: deleteNetworkDevice
    intent: Remove a network device
    question: How do I remove a decommissioned device from my network devices?
  - id: listNetworkDevicePolicies
    intent: List policies for a network device
    question: Which DNS and web policies apply to a network device?
  phrasing_ops: 6
  slug: cisco-umbrella-network-devices-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Networks API from Cisco Umbrella — 3 operation(s) for networks.
  name: Cisco Umbrella Networks API
  phrasing_intents:
  - id: createNetwork
    intent: Create a network
    question: How do I add a new network with an IP range?
  - id: listNetworks
    intent: List networks
    question: Which networks are defined in my organization?
  - id: getNetwork
    intent: Get a network
    question: What IP range and status does a network have?
  - id: updateNetwork
    intent: Update a network
    question: Can I change an existing network's IP address?
  - id: deleteNetwork
    intent: Delete a network
    question: How do I remove a network?
  - id: listNetworkPolicies
    intent: List a network's policies
    question: Which policies apply to a network?
  phrasing_ops: 6
  slug: cisco-umbrella-networks-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Information API from Cisco Umbrella — 1 operation(s) for organization information.
  name: Cisco Umbrella Organization Information API
  phrasing_intents:
  - id: getOrganizationInfo
    intent: Get the OrgInfo.json properties
    question: Where do I get the OrgInfo.json file for Secure Client?
  phrasing_ops: 1
  slug: cisco-umbrella-organization-information-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Requests by Hour and Category API from Cisco Umbrella — 2 operation(s) for organization requests by hour and category.
  name: Cisco Umbrella Organization Requests by Hour and Category API
  phrasing_intents:
  - id: getRequestsByHourAndCategory
    intent: Get category activity volume by hour
    question: How many requests did each category get per hour over a date range?
  - id: getRequestsByHourAndCategoryAndType
    intent: Get hourly category activity for a traffic type
    question: How do I see category activity per hour for a specific traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-organization-requests-by-hour-and-category-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Requests by Hour API from Cisco Umbrella — 2 operation(s) for organization requests by hour.
  name: Cisco Umbrella Organization Requests by Hour API
  phrasing_intents:
  - id: getRequestsByHour
    intent: List daily requests across the organization
    question: How many requests did my organization make each day over a date range?
  - id: getOrganizationRequestsByHour
    intent: List requests by hour for a traffic type
    question: What did my organization's requests look like hour by hour for a given traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-organization-requests-by-hour-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Requests by Timerange and Category API from Cisco Umbrella — 2 operation(s) for organization requests by timerange and category.
  name: Cisco Umbrella Organization Requests by Timerange and Category API
  phrasing_intents:
  - id: getRequestsByTimerangeAndCategory
    intent: List category activity volume over a time range
    question: How many requests did each category get over a time range?
  - id: getRequestsByTimerangeAndCategoryType
    intent: List category activity for a traffic type over a time range
    question: How do I break category activity down by traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-organization-requests-by-timerange-and-category-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Requests by Timerange API from Cisco Umbrella — 2 operation(s) for organization requests by timerange.
  name: Cisco Umbrella Organization Requests by Timerange API
  phrasing_intents:
  - id: getRequestsByTimerange
    intent: List DNS requests over a time range
    question: How many DNS requests did my organization make in the last 24 hours?
  - id: getRequestsByTimerangeType
    intent: Count requests by time range and category
    question: How many requests did we receive in a given time period broken out by category?
  phrasing_ops: 2
  slug: cisco-umbrella-organization-requests-by-timerange-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Organization Tunnel API from Cisco Umbrella — 4 operation(s) for organization tunnel.
  name: Cisco Umbrella Organization Tunnel API
  phrasing_intents:
  - id: listTunnels
    intent: List network tunnels
    question: Which network tunnels are configured in my organization?
  - id: addTunnel
    intent: Create a network tunnel
    question: How do I add a new network tunnel for a site?
  - id: getTunnel
    intent: Get a network tunnel
    question: What are the details of one network tunnel?
  - id: updateTunnel
    intent: Update a network tunnel
    question: How do I rename a network tunnel or change its site origin?
  - id: deleteTunnel
    intent: Delete a network tunnel
    question: How do I remove a network tunnel?
  - id: updateTunnelCredentials
    intent: Rotate a network tunnel's keys
    question: How do I rotate the pre-shared keys on a tunnel?
  - id: getTunnelPolicies
    intent: List policies that include a tunnel
    question: Which policies include a given network tunnel?
  phrasing_ops: 7
  slug: cisco-umbrella-organization-tunnel-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Passive DNS API from Cisco Umbrella — 4 operation(s) for passive dns.
  name: Cisco Umbrella Passive DNS API
  phrasing_intents:
  - id: getPassiveDNSName
    intent: Get passive DNS records for a name
    question: What A, AAAA and CNAME records have been seen for a hostname?
  - id: getPassiveDNSDomain
    intent: Get passive DNS records where the answer is a domain
    question: Which domains have resolved to a given IP address?
  - id: getPassiveDNSIp
    intent: Get passive DNS records for an IP address
    question: What domains have resolved to a particular IP address?
  - id: getPassiveDNSRaw
    intent: Get raw Passive DNS records for a domain
    question: How do I see all raw DNS responses for a domain?
  phrasing_ops: 4
  slug: cisco-umbrella-passive-dns-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Policies API from Cisco Umbrella — 1 operation(s) for policies.
  name: Cisco Umbrella Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List the organization's policies
    question: Which policies are configured in our organization?
  phrasing_ops: 1
  slug: cisco-umbrella-policies-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Umbrella Policy Management
  name: Cisco Umbrella Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List DNS and web policies
    question: Which DNS and web policies are configured in my organization?
  - id: updatePolicyIdentities
    intent: Add an identity to a policy
    question: How do I add a domain or IP to a DNS policy?
  - id: deletePolicyIdentities
    intent: Remove an identity from a policy
    question: How do I remove a domain from a policy?
  phrasing_ops: 3
  slug: cisco-umbrella-policy-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Popularity List-Top Million Domains API from Cisco Umbrella — 1 operation(s) for popularity list-top million domains.
  name: Cisco Umbrella Popularity List-Top Million Domains API
  phrasing_intents:
  - id: getTopmillion
    intent: Get the most seen domains
    question: Which domains are most queried across the Umbrella network?
  phrasing_ops: 1
  slug: cisco-umbrella-popularity-list-top-million-domains-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Protocols API from Cisco Umbrella — 2 operation(s) for protocols.
  name: Cisco Umbrella Protocols API
  phrasing_intents:
  - id: getProtocols
    intent: List application protocols
    question: Which application protocols are active in my network?
  - id: getProtocol
    intent: Get one application protocol
    question: What does a single discovered protocol look like?
  phrasing_ops: 2
  slug: cisco-umbrella-protocols-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Category Requests by Organization API from Cisco Umbrella — 1 operation(s) for provider category requests by organization.
  name: Cisco Umbrella Provider Category Requests by Organization API
  phrasing_intents:
  - id: getProviderCategoryRequestsByOrganization
    intent: Count blocked category requests by organization
    question: How many category requests did my organization block last month?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-category-requests-by-organization-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Deployment Status API from Cisco Umbrella — 1 operation(s) for provider deployment status.
  name: Cisco Umbrella Provider Deployment Status API
  phrasing_intents:
  - id: getDeploymentStatusByOrganization
    intent: Get deployment status summary counts
    question: How many devices in my organization were blocked by Umbrella over a date range?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-deployment-status-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Requests by Category API from Cisco Umbrella — 1 operation(s) for provider requests by category.
  name: Cisco Umbrella Provider Requests by Category API
  phrasing_intents:
  - id: getProviderRequestsByCategory
    intent: Count blocked provider requests by category
    question: How many blocked requests came from each provider category in a date range?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-requests-by-category-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Requests by Destination API from Cisco Umbrella — 1 operation(s) for provider requests by destination.
  name: Cisco Umbrella Provider Requests by Destination API
  phrasing_intents:
  - id: getProviderRequestsByDestination
    intent: Summarize provider requests by destination
    question: How many requests did my domains make to each provider over a time range?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-requests-by-destination-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Requests by Hour API from Cisco Umbrella — 1 operation(s) for provider requests by hour.
  name: Cisco Umbrella Provider Requests by Hour API
  phrasing_intents:
  - id: getProviderRequestsByHour
    intent: Get provider requests by hour
    question: How many requests did my provider make each hour over a date range?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-requests-by-hour-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Requests by Organization API from Cisco Umbrella — 1 operation(s) for provider requests by organization.
  name: Cisco Umbrella Provider Requests by Organization API
  phrasing_intents:
  - id: getProviderRequestsByOrganization
    intent: Summarize DNS requests by organization
    question: How many DNS requests did my organization make over a time period?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-requests-by-organization-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Provider Requests by Timerange API from Cisco Umbrella — 1 operation(s) for provider requests by timerange.
  name: Cisco Umbrella Provider Requests by Timerange API
  phrasing_intents:
  - id: getProviderRequestsByTimerange
    intent: List provider requests over a time range
    question: How many provider requests happened between two timestamps?
  phrasing_ops: 1
  slug: cisco-umbrella-provider-requests-by-timerange-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Providers API from Cisco Umbrella — 14 operation(s) for providers.
  name: Cisco Umbrella Providers API
  phrasing_intents:
  - id: createProviderCustomer
    intent: Create a customer for my provider
    question: How do I add a new customer to my provider account?
  - id: listProviderCustomers
    intent: List customers for my provider
    question: Which customers are registered under my provider account?
  - id: getProviderCustomer
    intent: Get a customer for my provider
    question: What details are stored for one of my provider customers?
  - id: deleteProviderCustomer
    intent: Delete a customer for my provider
    question: How do I remove a customer from my provider account?
  - id: updateProviderCustomer
    intent: Update a customer for my provider
    question: How do I change the package or seats on a customer I manage?
  - id: putTrialConversions
    intent: Convert a trial to a customer
    question: How do I turn an MSSP trial into a full customer?
  - id: createCustomerAccessRequest
    intent: Request access to a customer's organization
    question: How do I request access to a customer's organization?
  - id: getCustomerAccessRequest
    intent: Get a customer access request
    question: What are the details of a customer access request?
  phrasing_ops: 19
  slug: cisco-umbrella-providers-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Related Domains for a Domain API from Cisco Umbrella — 1 operation(s) for related domains for a domain.
  name: Cisco Umbrella Related Domains for a Domain API
  phrasing_intents:
  - id: getLinksName
    intent: List domains co-requested with a domain
    question: Which domains are often searched around the same time as a given domain?
  phrasing_ops: 1
  slug: cisco-umbrella-related-domains-for-a-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Roaming Computers API from Cisco Umbrella — 2 operation(s) for roaming computers.
  name: Cisco Umbrella Roaming Computers API
  phrasing_intents:
  - id: listRoamingComputers
    intent: List roaming computers
    question: Which laptops and mobile devices are roaming computers in my organization?
  - id: getRoamingComputer
    intent: Get a roaming computer
    question: What is the current status of one roaming computer?
  - id: updateRoamingComputer
    intent: Rename a roaming computer
    question: Can I rename a roaming computer in the organization?
  - id: deleteRoamingComputer
    intent: Delete a roaming computer
    question: Can I remove a roaming computer from the organization?
  phrasing_ops: 4
  slug: cisco-umbrella-roaming-computers-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Roles API from Cisco Umbrella — 1 operation(s) for roles.
  name: Cisco Umbrella Roles API
  phrasing_intents:
  - id: listRoles
    intent: List user roles in the organization
    question: Which user roles exist in my organization?
  phrasing_ops: 1
  slug: cisco-umbrella-roles-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The S3 Bucket Key Rotation API from Cisco Umbrella — 1 operation(s) for s3 bucket key rotation.
  name: Cisco Umbrella S3 Bucket Key Rotation API
  phrasing_intents:
  - id: createS3BucketKey
    intent: Rotate the S3 bucket key
    question: How do I refresh the managed S3 bucket key for my organization?
  phrasing_ops: 1
  slug: cisco-umbrella-s3-bucket-key-rotation-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Search Domain API from Cisco Umbrella — 1 operation(s) for search domain.
  name: Cisco Umbrella Search Domain API
  phrasing_intents:
  - id: getSearch
    intent: Search domains by regular expression
    question: Which domains were newly seen matching a regular expression pattern?
  phrasing_ops: 1
  slug: cisco-umbrella-search-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Security Information for a Domain API from Cisco Umbrella — 2 operation(s) for security information for a domain.
  name: Cisco Umbrella Security Information for a Domain API
  phrasing_intents:
  - id: getSecurityName
    intent: Get security features for a domain
    question: What security features does a domain have, like risk score and threat intelligence?
  - id: getDomainsRiskScore
    intent: Get a domain's risk score
    question: How risky is a domain on a 0 to 100 scale?
  phrasing_ops: 2
  slug: cisco-umbrella-security-information-for-a-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Sites API from Cisco Umbrella — 2 operation(s) for sites.
  name: Cisco Umbrella Sites API
  phrasing_intents:
  - id: createSite
    intent: Create a site
    question: How do I create a new site?
  - id: listSites
    intent: List sites in the organization
    question: Which sites exist in my organization?
  - id: getSite
    intent: Get a site
    question: What are the details of one site?
  - id: updateSite
    intent: Rename a site
    question: How do I rename an existing site?
  - id: deleteSite
    intent: Delete a site
    question: How do I delete a site?
  phrasing_ops: 5
  slug: cisco-umbrella-sites-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Subdomains for a Domain API from Cisco Umbrella — 1 operation(s) for subdomains for a domain.
  name: Cisco Umbrella Subdomains for a Domain API
  phrasing_intents:
  - id: getSubDomains
    intent: List subdomains of a domain
    question: What subdomains does a domain have?
  phrasing_ops: 1
  slug: cisco-umbrella-subdomains-for-a-domain-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Summaries by Category API from Cisco Umbrella — 2 operation(s) for summaries by category.
  name: Cisco Umbrella Summaries by Category API
  phrasing_intents:
  - id: getSummariesByCategory
    intent: Summarize requests by category
    question: How many requests did each category get in a time range?
  - id: getSummariesByCategoryType
    intent: Summarize traffic by category type
    question: How many blocked sites did my users visit in the phishing category?
  phrasing_ops: 2
  slug: cisco-umbrella-summaries-by-category-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Summaries by Destination API from Cisco Umbrella — 2 operation(s) for summaries by destination.
  name: Cisco Umbrella Summaries by Destination API
  phrasing_intents:
  - id: getSummariesByDestination
    intent: List destination summaries across all traffic types
    question: How many requests went to a given domain across all traffic types in a time window?
  - id: getSummariesByDestinationType
    intent: List destination summaries for one traffic type
    question: How do I see destination summaries for just DNS or web traffic?
  phrasing_ops: 2
  slug: cisco-umbrella-summaries-by-destination-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Summaries by Rule (Intrusion) API from Cisco Umbrella — 1 operation(s) for summaries by rule (intrusion).
  name: Cisco Umbrella Summaries by Rule (Intrusion) API
  phrasing_intents:
  - id: getSummariesByRuleIntrusion
    intent: Summarize intrusion rule hits
    question: Which intrusion rule signatures triggered the most hits?
  phrasing_ops: 1
  slug: cisco-umbrella-summaries-by-rule-intrusion-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Summary API from Cisco Umbrella — 2 operation(s) for summary.
  name: Cisco Umbrella Summary API
  phrasing_intents:
  - id: getSummary
    intent: Get the full Umbrella summary report
    question: How many requests did Umbrella block across all traffic types?
  - id: getSummaryByType
    intent: Get a traffic-type summary
    question: How many blocked requests did Umbrella see for each traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-summary-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Secure Web Gateway (SWG) device settings
  name: Cisco Umbrella SWG Device Settings API
  phrasing_intents:
  - id: createSecureWebGatewayDeviceSettings
    intent: Override SWG settings for devices
    question: How do I force specific devices to use Secure Web Gateway?
  - id: listSecureWebGatewayDeviceSettings
    intent: List SWG override settings for devices
    question: Which devices have an SWG override setting?
  - id: deleteSecureWebGatewayDeviceSettings
    intent: Remove SWG override settings for devices
    question: How do I stop overriding SWG on devices?
  phrasing_ops: 3
  slug: cisco-umbrella-swg-device-settings-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Manage the roaming computers in the Umbrella organization that have a tag.
  name: Cisco Umbrella Tag Devices API
  phrasing_intents:
  - id: getDevicesWithTag
    intent: List devices tagged with a tag
    question: Which roaming computers have a given tag assigned?
  - id: addTagToDevices
    intent: Add a tag to roaming computers
    question: How do I tag a set of roaming computers with a tag?
  - id: deleteTagOnDevices
    intent: Remove a tag from roaming computers
    question: How do I untag roaming computers?
  phrasing_ops: 3
  slug: cisco-umbrella-tagdevices-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Tagging Timeline API from Cisco Umbrella — 1 operation(s) for tagging timeline.
  name: Cisco Umbrella Tagging Timeline API
  phrasing_intents:
  - id: getTimeline
    intent: Get the tagging timeline for an IP, domain or URL
    question: When did Umbrella first tag a domain with a security category?
  phrasing_ops: 1
  slug: cisco-umbrella-tagging-timeline-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: Manage the tags in the organization.
  name: Cisco Umbrella Tags API
  phrasing_intents:
  - id: getTags
    intent: List organization tags
    question: Which tags are defined in my Umbrella organization?
  - id: createTag
    intent: Add a tag to the organization
    question: How do I create a new tag for organizing devices?
  phrasing_ops: 2
  slug: cisco-umbrella-tags-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Token API from Cisco Umbrella — 1 operation(s) for token.
  name: Cisco Umbrella Token API
  phrasing_intents:
  - id: createAuthToken
    intent: Create an authorization token
    question: How do I get an access token for the Umbrella API?
  phrasing_ops: 1
  slug: cisco-umbrella-token-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Categories API from Cisco Umbrella — 2 operation(s) for top categories.
  name: Cisco Umbrella Top Categories API
  phrasing_intents:
  - id: getTopCategories
    intent: List the top request categories
    question: Which categories received the most requests over a date range?
  - id: getTopCategoriesType
    intent: List top categories for a traffic type
    question: Which categories got the most requests for a given traffic type?
  phrasing_ops: 2
  slug: cisco-umbrella-top-categories-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Destinations API from Cisco Umbrella — 3 operation(s) for top destinations.
  name: Cisco Umbrella Top Destinations API
  phrasing_intents:
  - id: getTopDestinations
    intent: List top destinations by request volume
    question: Which domains received the most requests over a time range?
  - id: getTopDestinationsType
    intent: List top destinations by traffic type
    question: Which traffic types have the most destinations?
  - id: getTopUrls
    intent: List top URLs for a domain
    question: Which URLs are requested most for a given domain?
  phrasing_ops: 3
  slug: cisco-umbrella-top-destinations-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top DNS Query Types API from Cisco Umbrella — 1 operation(s) for top dns query types.
  name: Cisco Umbrella Top DNS Query Types API
  phrasing_intents:
  - id: getTopDNSQueryTypes
    intent: List top DNS query types
    question: Which DNS query types are most common in my Umbrella account?
  phrasing_ops: 1
  slug: cisco-umbrella-top-dns-query-types-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Event Types API from Cisco Umbrella — 1 operation(s) for top event types.
  name: Cisco Umbrella Top Event Types API
  phrasing_intents:
  - id: getTopEventTypes
    intent: List the top event types by request count
    question: Which event types generated the most requests in a date range?
  phrasing_ops: 1
  slug: cisco-umbrella-top-event-types-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Files API from Cisco Umbrella — 1 operation(s) for top files.
  name: Cisco Umbrella Top Files API
  phrasing_intents:
  - id: getTopFilesProxy
    intent: List top files from proxy traffic
    question: Which files were most downloaded in proxy traffic over a time range?
  phrasing_ops: 1
  slug: cisco-umbrella-top-files-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Identities API from Cisco Umbrella — 2 operation(s) for top identities.
  name: Cisco Umbrella Top Identities API
  phrasing_intents:
  - id: getTopIdentities
    intent: List top identities by request volume
    question: Which domains and IPs received the most requests over a time period?
  - id: getTopIdentitiesType
    intent: List top identities for one traffic type
    question: Which identities had the most DNS requests of a single type?
  phrasing_ops: 2
  slug: cisco-umbrella-top-identities-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top IPs API from Cisco Umbrella — 2 operation(s) for top ips.
  name: Cisco Umbrella Top IPs API
  phrasing_intents:
  - id: getTopIps
    intent: List top external IPs by domain
    question: Which external IP addresses did my domains reach most?
  - id: getTopIpsInternal
    intent: List the top internal IP addresses
    question: Which internal IP addresses have the most blocked connections from our network?
  phrasing_ops: 2
  slug: cisco-umbrella-top-ips-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Threat Types API from Cisco Umbrella — 2 operation(s) for top threat types.
  name: Cisco Umbrella Top Threat Types API
  phrasing_intents:
  - id: getTopThreatTypes
    intent: List top threat types across DNS and proxy
    question: What are the most common threat types across DNS and proxy traffic?
  - id: getTopThreatTypesByType
    intent: List top threat types for one traffic type
    question: Which threat types rank highest for DNS traffic?
  phrasing_ops: 2
  slug: cisco-umbrella-top-threat-types-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Top Threats API from Cisco Umbrella — 2 operation(s) for top threats.
  name: Cisco Umbrella Top Threats API
  phrasing_intents:
  - id: getTopThreats
    intent: Get the top domains and threats across all traffic
    question: Which domains are the top threats across DNS and proxy traffic?
  - id: getTopThreatsByType
    intent: Rank top threats for a traffic type
    question: What were the most-hit threats in my Umbrella reports over the past day?
  phrasing_ops: 2
  slug: cisco-umbrella-top-threats-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Total Requests API from Cisco Umbrella — 2 operation(s) for total requests.
  name: Cisco Umbrella Total Requests API
  phrasing_intents:
  - id: getTotalRequests
    intent: Count total requests across all types
    question: How many total requests did my network make in a given period?
  - id: getTotalRequestsByType
    intent: Count requests of one traffic type
    question: How many DNS requests did my network make in a period?
  phrasing_ops: 2
  slug: cisco-umbrella-total-requests-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Users API from Cisco Umbrella — 4 operation(s) for users.
  name: Cisco Umbrella Users API
  phrasing_intents:
  - id: createUser
    intent: Create a user account with a role
    question: How do I add a new user to my organization?
  - id: listUsers
    intent: List user accounts in the organization
    question: Which user accounts exist in my Umbrella organization?
  - id: getUser
    intent: Get a user account
    question: What role and timezone does a particular user have?
  - id: deleteUser
    intent: Delete a user account
    question: How do I remove a user from my organization?
  - id: createPasswordResets
    intent: Reset passwords for child organization users
    question: How do I force password resets for users in a child organization?
  - id: getOrganizationInformation
    intent: Look up provider organizations by a member email
    question: Which provider organizations does a given email belong to?
  phrasing_ops: 6
  slug: cisco-umbrella-users-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Utility API from Cisco Umbrella — 9 operation(s) for utility.
  name: Cisco Umbrella Utility API
  phrasing_intents:
  - id: getApplications
    intent: List application names
    question: Which application names are in the reporting utility?
  - id: getCategories
    intent: List threat categories
    question: What threat categories are available?
  - id: getIdentities
    intent: List identities
    question: How do I list identities by type?
  - id: postIdentities
    intent: Look up identities by ID
    question: Can I fetch several identities at once by their IDs?
  - id: getIdentity
    intent: Get one identity
    question: How do I look up a single identity by its ID?
  - id: getThreatTypes
    intent: List threat types
    question: What threat types are defined?
  - id: getThreatType
    intent: Get one threat type
    question: How do I look up a single threat type by ID?
  - id: getThreatNames
    intent: List threat names
    question: Which threat names are in the reporting utility?
  phrasing_ops: 10
  slug: cisco-umbrella-utility-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The Virtual Appliances API from Cisco Umbrella — 2 operation(s) for virtual appliances.
  name: Cisco Umbrella Virtual Appliances API
  phrasing_intents:
  - id: listVirtualAppliances
    intent: List virtual appliances
    question: Which virtual appliances are deployed in my organization?
  - id: getVirtualAppliance
    intent: Get a virtual appliance
    question: What site is a particular virtual appliance assigned to?
  - id: updateVirtualAppliance
    intent: Move a virtual appliance to a site
    question: How do I move a virtual appliance to a different site?
  - id: deleteVirtualAppliance
    intent: Delete a virtual appliance
    question: How do I decommission a virtual appliance?
  phrasing_ops: 4
  slug: cisco-umbrella-virtual-appliances-api
- baseURL: https://api.umbrella.com/admin/v2
  baseurl_source: declared
  description: The WHOIS Information for a Domain API from Cisco Umbrella — 6 operation(s) for whois information for a domain.
  name: Cisco Umbrella WHOIS Information for a Domain API
  phrasing_intents:
  - id: getWhois
    intent: Get WHOIS information for a domain
    question: Who registered a domain and when does it expire?
  - id: getWhoisHistory
    intent: Get a domain's historical WHOIS records
    question: What has changed in a domain's WHOIS record over time?
  - id: getWhoisNameserver
    intent: Get WHOIS information for a nameserver
    question: Which domains are registered to a particular nameserver?
  - id: getWhoisNameservers
    intent: Get WHOIS for nameservers
    question: What WHOIS information is available for a nameserver?
  - id: getWhoisEmail
    intent: Get WHOIS email information
    question: Which domains were registered with a given email address?
  - id: getWhoisSearch
    intent: Search WHOIS records with a regular expression
    question: Can I find domains whose WHOIS data matches a regular expression?
  phrasing_ops: 6
  slug: cisco-umbrella-whois-information-for-a-domain-api
artifact_total: 232
common:
- group: agent
  href: https://artifacts.apis.io/cisco-umbrella/agentic-access/cisco-umbrella-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-umbrella-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-umbrella/finops/cisco-umbrella-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-umbrella-finops.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/rules/cisco-umbrella-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-umbrella-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/json-ld/cisco-umbrella-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-umbrella-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/vocabulary/cisco-umbrella-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-umbrella-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/security/cisco-umbrella-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-umbrella-trust-center.yml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/hosts/cisco-umbrella-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-umbrella-hosts.yml
- group: build
  href: https://artifacts.apis.io/cisco-umbrella/integrations/cisco-umbrella-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cisco-umbrella-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/vendors/cisco-umbrella-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-umbrella-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/capabilities/cisco-umbrella-capability-edges.yml
  title: Cisco Umbrella Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-umbrella-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-key-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-key-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-managed-providers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-managed-providers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-providers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-providers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-s3-key-rotation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-s3-key-rotation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-service-providers-console-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-service-providers-console-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-admin-users-roles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-admin-users-roles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-auth-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-auth-token-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-cloudlock-cloudlock-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-cloudlock-cloudlock-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-internal-domains-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-internal-domains-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-internal-networks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-internal-networks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-network-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-network-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-network-tunnels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-network-tunnels-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-networks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-networks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-policies-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-policies-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-roaming-computers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-roaming-computers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-sites-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-sites-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-swg-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-swg-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-tagging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-tagging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-deployments-virtual-appliances-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-deployments-virtual-appliances-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-investigate-investigate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-investigate-investigate-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-policies-application-lists-internet-umb-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-policies-application-lists-internet-umb-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-policies-destination-lists-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-policies-destination-lists-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-reports-api-usage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-reports-api-usage-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-reports-app-discovery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-reports-app-discovery-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-reports-provider-consoles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-reports-provider-consoles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/overlays/cisco-umbrella-reports-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-umbrella-reports-reporting-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/security/cisco-umbrella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-umbrella-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/scopes/cisco-umbrella-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-umbrella-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/authentication/cisco-umbrella-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-umbrella-authentication.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://umbrella.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/cloud-security/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/cloud-security/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/docs/cloud-security/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/cloud-security/umbrella-api-getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.cisco.com/docs/cloud-security/umbrella-api-authentication/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.umbrella.com/
- group: operate
  title: ''
  type: Support
  url: https://community.cisco.com/t5/cloud-edge/bd-p/disc-cloud-edge
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.umbrella.com/
- group: company
  title: ''
  type: Blog
  url: https://umbrella.cisco.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet/cloud-security
- group: commercial
  title: ''
  type: Pricing
  url: https://umbrella.cisco.com/products/packages
- group: start
  title: ''
  type: SignUp
  url: https://signup.umbrella.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustportal.cisco.com/c/r/ctp/trust-portal.html
- group: start
  href: https://artifacts.apis.io/cisco-umbrella/sandbox/cisco-umbrella-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-umbrella-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cisco-umbrella/packages/cisco-umbrella-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-umbrella-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-umbrella/llms/cisco-umbrella-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-umbrella-llms.txt
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/conventions/cisco-umbrella-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-umbrella-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cisco-umbrella/changelog/cisco-umbrella-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-umbrella-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/lifecycle/cisco-umbrella-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-umbrella-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-umbrella/lifecycle/cisco-umbrella-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-umbrella-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/conformance/cisco-umbrella-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-umbrella-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/conformance/cisco-umbrella-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cisco-umbrella-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/errors/cisco-umbrella-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-umbrella-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-umbrella/data-model/cisco-umbrella-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-umbrella-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cisco-umbrella/rate-limits/cisco-umbrella-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-umbrella-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-umbrella/plans/cisco-umbrella-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-umbrella-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/security/cisco-umbrella-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cisco-umbrella-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/security/cisco-umbrella-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-umbrella-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-umbrella/well-known/cisco-umbrella-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-umbrella-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-umbrella/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/CiscoDevNet/cloud-security/tree/master/Umbrella/PostmanExamples
- group: other
  href: https://artifacts.apis.io/cisco-umbrella/privacy/cisco-umbrella-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-umbrella-privacy-policy.yml
created: '2026-08-19'
description: 'Cisco Umbrella, built on the OpenDNS platform Cisco acquired in 2015 and now sold within Cisco Secure Access, is Cisco''s cloud-delivered security service: DNS-layer security, secure web gateway, cloud-delivered firewall, CASB (Cisco Cloudlock) and remote browser isolation. Cisco publishes a full OAuth 2.0 client-credentials REST API at api.umbrella.com, split into five scopes — admin, auth, deployments, investigate, policies and reports — and documents it under the Cloud Security section of Cisco DevNet, where 26 first-party OpenAPI 3.0 documents covering 256 operations are published for download. The surface spans key and user administration, MSP/provider consoles, network and tunnel deployment, roaming computers and virtual appliances, destination and application lists, DNS/web/firewall reporting, app discovery, and the Umbrella Investigate threat-intelligence API.'
finops:
- has_sources: true
  method: derived
  name: Cisco Umbrella Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-umbrella-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-umbrella.png
json_schemas:
- name: AccessRequest
  property_count: 7
  slug: cisco-umbrella-access-request
- name: AccessScope
  property_count: 5
  slug: cisco-umbrella-access-scope
- name: ActivitiesCollection
  property_count: 13
  slug: cisco-umbrella-activities-collection
- name: ActivityAMPRetro
  property_count: 7
  slug: cisco-umbrella-activity-ampretro
- name: ActivityDns
  property_count: 17
  slug: cisco-umbrella-activity-dns
- name: ActivityFirewall
  property_count: 17
  slug: cisco-umbrella-activity-firewall
- name: ActivityIntrusion
  property_count: 16
  slug: cisco-umbrella-activity-intrusion
- name: ActivityProxy
  property_count: 40
  slug: cisco-umbrella-activity-proxy
- name: ApplicationAttributeCategoryList
  property_count: 1
  slug: cisco-umbrella-application-attribute-category-list
- name: ApplicationCategoryList
  property_count: 1
  slug: cisco-umbrella-application-category-list
- name: ApplicationListRequest
  property_count: 4
  slug: cisco-umbrella-application-list-request
- name: ApplicationList
  property_count: 6
  slug: cisco-umbrella-application-list
- name: ApplicationListWithInfo
  property_count: 4
  slug: cisco-umbrella-application-list-with-info
- name: ApplicationLists
  property_count: 2
  slug: cisco-umbrella-application-lists
- name: ApplicationObject
  property_count: 15
  slug: cisco-umbrella-application-object
- name: ApplicationRisk
  property_count: 9
  slug: cisco-umbrella-application-risk
- name: ApplicationUsageResponse
  property_count: 0
  slug: cisco-umbrella-application-usage-response
- name: ApplicationsWithCategories
  property_count: 2
  slug: cisco-umbrella-applications-with-categories
- name: AppsCollection
  property_count: 7
  slug: cisco-umbrella-apps-collection
- name: BandwidthbyHour
  property_count: 5
  slug: cisco-umbrella-bandwidthby-hour
- name: BulkLabelApplications
  property_count: 2
  slug: cisco-umbrella-bulk-label-applications
- name: CategoryByHour
  property_count: 4
  slug: cisco-umbrella-category-by-hour
- name: CategoryWithLegacyId
  property_count: 6
  slug: cisco-umbrella-category-with-legacy-id
- name: CreateContact
  property_count: 15
  slug: cisco-umbrella-create-contact
- name: customerName
  property_count: 0
  slug: cisco-umbrella-customer-name
- name: Customer
  property_count: 3
  slug: cisco-umbrella-customer
- name: DeploymentStatus
  property_count: 3
  slug: cisco-umbrella-deployment-status
- name: DestinationCreateObject
  property_count: 2
  slug: cisco-umbrella-destination-create-object
- name: DestinationIdsList
  property_count: 0
  slug: cisco-umbrella-destination-ids-list
- name: DestinationListCreate
  property_count: 5
  slug: cisco-umbrella-destination-list-create
- name: DestinationListDelete
  property_count: 2
  slug: cisco-umbrella-destination-list-delete
- name: DestinationListPatch
  property_count: 1
  slug: cisco-umbrella-destination-list-patch
- name: DestinationListResponse
  property_count: 2
  slug: cisco-umbrella-destination-list-response
- name: deviceInformation
  property_count: 6
  slug: cisco-umbrella-device-information
- name: DomainCategorization
  property_count: 3
  slug: cisco-umbrella-domain-categorization
- name: DownloadReport
  property_count: 28
  slug: cisco-umbrella-download-report
- name: EntitiesCollection
  property_count: 15
  slug: cisco-umbrella-entities-collection
- name: GetCname
  property_count: 3
  slug: cisco-umbrella-get-cname
- name: GetContact
  property_count: 21
  slug: cisco-umbrella-get-contact
- name: GetCustomer
  property_count: 32
  slug: cisco-umbrella-get-customer
- name: Grids
  property_count: 0
  slug: cisco-umbrella-grids
- name: IdentityDistribution
  property_count: 4
  slug: cisco-umbrella-identity-distribution
- name: Identity
  property_count: 4
  slug: cisco-umbrella-identity
- name: IncidentAggregates
  property_count: 3
  slug: cisco-umbrella-incident-aggregates
- name: IncidentEntity
  property_count: 2
  slug: cisco-umbrella-incident-entity
- name: IncidentsCollection
  property_count: 10
  slug: cisco-umbrella-incidents-collection
- name: InternalDomainObject
  property_count: 8
  slug: cisco-umbrella-internal-domain-object
- name: InternalNetworkObject
  property_count: 12
  slug: cisco-umbrella-internal-network-object
- name: IPCollection
  property_count: 8
  slug: cisco-umbrella-ipcollection
- name: KeyRotation
  property_count: 4
  slug: cisco-umbrella-key-rotation
- name: keys
  property_count: 4
  slug: cisco-umbrella-keys
- name: limit
  property_count: 0
  slug: cisco-umbrella-limit
- name: ListSWGDeviceSettings
  property_count: 0
  slug: cisco-umbrella-list-swgdevice-settings
- name: Logo
  property_count: 9
  slug: cisco-umbrella-logo
- name: MatchRecord
  property_count: 4
  slug: cisco-umbrella-match-record
- name: Meta
  property_count: 0
  slug: cisco-umbrella-meta
- name: modifiedAt
  property_count: 0
  slug: cisco-umbrella-modified-at
- name: moreDataAvailable
  property_count: 0
  slug: cisco-umbrella-more-data-available
- name: name
  property_count: 0
  slug: cisco-umbrella-name
- name: networkCIDRs
  property_count: 0
  slug: cisco-umbrella-network-cidrs
- name: NetworkDeviceCreate
  property_count: 5
  slug: cisco-umbrella-network-device-create
- name: NetworkDeviceEntity
  property_count: 7
  slug: cisco-umbrella-network-device-entity
- name: NetworkDevicePatch
  property_count: 1
  slug: cisco-umbrella-network-device-patch
- name: NetworkObject
  property_count: 8
  slug: cisco-umbrella-network-object
- name: offset
  property_count: 0
  slug: cisco-umbrella-offset
- name: OrgInfo
  property_count: 3
  slug: cisco-umbrella-org-info
- name: OrgInformation
  property_count: 13
  slug: cisco-umbrella-org-information
- name: OrganizationDeploymentStatus
  property_count: 2
  slug: cisco-umbrella-organization-deployment-status
- name: OriginId
  property_count: 0
  slug: cisco-umbrella-origin-id
- name: PaginatedDestinationListsResponse
  property_count: 3
  slug: cisco-umbrella-paginated-destination-lists-response
- name: PaginatedDestinationObjectResponse
  property_count: 3
  slug: cisco-umbrella-paginated-destination-object-response
- name: PoliciesCollection
  property_count: 7
  slug: cisco-umbrella-policies-collection
- name: PolicyList
  property_count: 0
  slug: cisco-umbrella-policy-list
- name: PolicyObject
  property_count: 10
  slug: cisco-umbrella-policy-object
- name: prefixLength
  property_count: 0
  slug: cisco-umbrella-prefix-length
- name: ProtocolIdentityList
  property_count: 1
  slug: cisco-umbrella-protocol-identity-list
- name: ProtocolList
  property_count: 1
  slug: cisco-umbrella-protocol-list
- name: ProtocolObject
  property_count: 8
  slug: cisco-umbrella-protocol-object
- name: ProviderCategoryRequestsByOrganization
  property_count: 2
  slug: cisco-umbrella-provider-category-requests-by-organization
- name: ProviderRequestsbyDestination
  property_count: 3
  slug: cisco-umbrella-provider-requestsby-destination
- name: ProvidersConsole
  property_count: 7
  slug: cisco-umbrella-providers-console
- name: Records
  property_count: 0
  slug: cisco-umbrella-records
- name: RegisteredSWGDeviceSettings
  property_count: 5
  slug: cisco-umbrella-registered-swgdevice-settings
- name: requests
  property_count: 4
  slug: cisco-umbrella-requests
- name: RequestsbyCategory
  property_count: 2
  slug: cisco-umbrella-requestsby-category
- name: RequestsbyHour
  property_count: 5
  slug: cisco-umbrella-requestsby-hour
- name: RequestsbyOrganization
  property_count: 2
  slug: cisco-umbrella-requestsby-organization
- name: responses
  property_count: 4
  slug: cisco-umbrella-responses
- name: RiskScore
  property_count: 2
  slug: cisco-umbrella-risk-score
- name: RoamingComputerObject
  property_count: 15
  slug: cisco-umbrella-roaming-computer-object
- name: RoleObject
  property_count: 3
  slug: cisco-umbrella-role-object
- name: SampleHashBehaviors
  property_count: 5
  slug: cisco-umbrella-sample-hash-behaviors
- name: SampleHashConnections
  property_count: 5
  slug: cisco-umbrella-sample-hash-connections
- name: SampleHashSamples
  property_count: 6
  slug: cisco-umbrella-sample-hash-samples
- name: Sample
  property_count: 10
  slug: cisco-umbrella-sample
- name: seats
  property_count: 0
  slug: cisco-umbrella-seats
- name: SecurityReportsRequest
  property_count: 3
  slug: cisco-umbrella-security-reports-request
- name: serviceType
  property_count: 0
  slug: cisco-umbrella-service-type
- name: SignatureListSummary
  property_count: 3
  slug: cisco-umbrella-signature-list-summary
- name: SiteObject
  property_count: 9
  slug: cisco-umbrella-site-object
- name: Subdomains
  property_count: 0
  slug: cisco-umbrella-subdomains
- name: summary
  property_count: 1
  slug: cisco-umbrella-summary
- name: SummaryWithCategory
  property_count: 2
  slug: cisco-umbrella-summary-with-category
- name: SummaryWithDestination
  property_count: 2
  slug: cisco-umbrella-summary-with-destination
- name: tagInformation
  property_count: 6
  slug: cisco-umbrella-tag-information
- name: taggedDeviceInformation
  property_count: 3
  slug: cisco-umbrella-tagged-device-information
- name: ThreatName
  property_count: 2
  slug: cisco-umbrella-threat-name
- name: ThreatType
  property_count: 2
  slug: cisco-umbrella-threat-type
- name: TimelineItem
  property_count: 4
  slug: cisco-umbrella-timeline-item
- name: Token
  property_count: 3
  slug: cisco-umbrella-token
- name: TopCategory
  property_count: 4
  slug: cisco-umbrella-top-category
- name: TopDestination
  property_count: 7
  slug: cisco-umbrella-top-destination
- name: TopDnsQueryType
  property_count: 2
  slug: cisco-umbrella-top-dns-query-type
- name: TopEventType
  property_count: 2
  slug: cisco-umbrella-top-event-type
- name: TopFile
  property_count: 6
  slug: cisco-umbrella-top-file
- name: TopIdentity
  property_count: 5
  slug: cisco-umbrella-top-identity
- name: TopIP
  property_count: 2
  slug: cisco-umbrella-top-ip
- name: TopThreatTypes
  property_count: 3
  slug: cisco-umbrella-top-threat-types
- name: TopThreats
  property_count: 3
  slug: cisco-umbrella-top-threats
- name: TopURL
  property_count: 4
  slug: cisco-umbrella-top-url
- name: TotalRequest
  property_count: 1
  slug: cisco-umbrella-total-request
- name: totalresults
  property_count: 0
  slug: cisco-umbrella-totalresults
- name: TunnelResourceObject
  property_count: 11
  slug: cisco-umbrella-tunnel-resource-object
- name: TunnelResourceObjectWithSecret
  property_count: 11
  slug: cisco-umbrella-tunnel-resource-object-with-secret
- name: TunnelResourceObjectWithState
  property_count: 11
  slug: cisco-umbrella-tunnel-resource-object-with-state
- name: TunnelStateInformation
  property_count: 15
  slug: cisco-umbrella-tunnel-state-information
- name: UserObject
  property_count: 10
  slug: cisco-umbrella-user-object
- name: value
  property_count: 0
  slug: cisco-umbrella-value
- name: VirtualApplianceObject
  property_count: 11
  slug: cisco-umbrella-virtual-appliance-object
- name: WhoisDomain
  property_count: 73
  slug: cisco-umbrella-whois-domain
- name: WhoisEmailsAndNameservers
  property_count: 2
  slug: cisco-umbrella-whois-emails-and-nameservers
jsonld:
- class_count: 120
  name: Cisco Umbrella Context
  property_count: 306
  slug: cisco-umbrella-context
layout: provider
modified: '2026-08-19'
name: Cisco Umbrella
nav: Providers
network: true
overview: 'Cisco Umbrella publishes 52 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Activities API, Activity API, API Keys API, and 82 more. Tagged areas include Security, DNS, Secure Web Gateway, Cloud Security, and Zero Trust.


  The Cisco Umbrella catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Umbrella''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, support, engineering blog, and 70 more developer resources.'
plans:
- name: Cisco Umbrella Plans Pricing
  plan_count: 0
  slug: cisco-umbrella-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 17
  name: Cisco Umbrella Rate Limits
  slug: cisco-umbrella-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Cisco Umbrella API Rules
  rule_count: 72
  severity_counts:
    error: 46
    hint: 0
    info: 7
    warn: 19
  slug: cisco-umbrella-rules
scopes:
- name: Cisco Umbrella Scopes
  scope_count: 61
  slug: cisco-umbrella-scopes
  summary_line: 61 scopes
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 82.0
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 78.6
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 85
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-umbrella/cisco-umbrella-2026-09-02T145048.png
security:
- kind: authentication
  name: Cisco Umbrella Authentication
  slug: cisco-umbrella-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cisco Umbrella Domain Security
  slug: cisco-umbrella-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Umbrella Vulnerability Disclosure
  slug: cisco-umbrella-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Cisco Umbrella Trust Center
  slug: cisco-umbrella-trust-center
  summary_line: FedRAMP
skill_count: 5
skills:
- name: cisco-umbrella-authenticate
  slug: cisco-umbrella-authenticate
  url: https://artifacts.apis.io/cisco-umbrella/skills/cisco-umbrella-authenticate.md
- name: cisco-umbrella-investigate-a-domain
  slug: cisco-umbrella-investigate-a-domain
  url: https://artifacts.apis.io/cisco-umbrella/skills/cisco-umbrella-investigate-a-domain.md
- name: cisco-umbrella-manage-destination-lists
  slug: cisco-umbrella-manage-destination-lists
  url: https://artifacts.apis.io/cisco-umbrella/skills/cisco-umbrella-manage-destination-lists.md
- name: cisco-umbrella-provision-network-tunnels
  slug: cisco-umbrella-provision-network-tunnels
  url: https://artifacts.apis.io/cisco-umbrella/skills/cisco-umbrella-provision-network-tunnels.md
- name: cisco-umbrella-pull-activity-reports
  slug: cisco-umbrella-pull-activity-reports
  url: https://artifacts.apis.io/cisco-umbrella/skills/cisco-umbrella-pull-activity-reports.md
slug: cisco-umbrella
tags:
- Security
- DNS
- Secure Web Gateway
- Cloud Security
- Zero Trust
- Threat Intelligence
- CASB
- Firewall
- Threat Investigation
- Networking
website: https://www.cisco.com/
---
