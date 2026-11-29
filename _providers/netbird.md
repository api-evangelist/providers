---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 118
  human_in_the_loop: 1
  name: NetBird Agentic Access
  operation_count: 203
  slug: netbird-agentic-access
  summary_line: 203 operations · 118 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: View information about the accounts.
  name: NetBird Accounts API
  phrasing_intents:
  - id: getApiAccounts
    intent: List my accounts
    question: Which NetBird account do I belong to?
  - id: deleteApiAccountsByAccountId
    intent: Delete an account
    question: How do I delete an account and everything in it?
  - id: putApiAccountsByAccountId
    intent: Update an account's settings
    question: How do I change the settings of an account?
  phrasing_ops: 3
  slug: netbird-accounts-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage AWS Marketplace subscriptions.
  name: NetBird AWS Marketplace API
  phrasing_intents:
  - id: postApiIntegrationsBillingAwsMarketplaceActivate
    intent: Activate an AWS Marketplace subscription
    question: How do I activate my AWS Marketplace subscription for a plan tier?
  - id: postApiIntegrationsBillingAwsMarketplaceEnrich
    intent: Link an AWS Marketplace subscription to an account
    question: How do I associate my AWS Marketplace subscription with my AWS account?
  phrasing_ops: 2
  slug: netbird-aws-marketplace-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage checkout sessions for plan subscriptions.
  name: NetBird Checkout API
  phrasing_intents:
  - id: postApiIntegrationsBillingCheckout
    intent: Start a checkout session
    question: How do I start a checkout session for a price?
  phrasing_ops: 1
  slug: netbird-checkout-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about DNS configuration.
  name: NetBird DNS API
  phrasing_intents:
  - id: getApiDnsNameservers
    intent: List DNS nameserver groups
    question: Which DNS nameserver groups are configured for my network?
  - id: postApiDnsNameservers
    intent: Create a DNS nameserver group
    question: How do I add a custom DNS resolver group for certain peers?
  - id: getApiDnsNameserversByNsgroupId
    intent: Get one DNS nameserver group
    question: What nameservers and domains does a specific nameserver group use?
  - id: putApiDnsNameserversByNsgroupId
    intent: Update a DNS nameserver group
    question: How do I change the nameservers or domains of an existing nameserver group?
  - id: deleteApiDnsNameserversByNsgroupId
    intent: Delete a DNS nameserver group
    question: How do I remove a DNS nameserver group I no longer use?
  - id: getApiDnsSettings
    intent: Get DNS settings
    question: What DNS settings are applied to my network?
  - id: putApiDnsSettings
    intent: Update DNS settings
    question: How do I disable DNS management for certain groups?
  phrasing_ops: 7
  slug: netbird-dns-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about custom DNS zones.
  name: NetBird DNS Zones API
  phrasing_intents:
  - id: getApiDnsZones
    intent: List custom DNS zones
    question: Which custom DNS zones have I set up?
  - id: postApiDnsZones
    intent: Create a custom DNS zone
    question: How do I add a custom DNS zone for my peers?
  - id: getApiDnsZonesByZoneId
    intent: Get a DNS zone
    question: What domain and settings does a DNS zone have?
  - id: putApiDnsZonesByZoneId
    intent: Update a DNS zone
    question: How do I rename or change a DNS zone?
  - id: deleteApiDnsZonesByZoneId
    intent: Delete a DNS zone
    question: How do I remove a DNS zone I no longer need?
  - id: getApiDnsZonesByZoneIdRecords
    intent: List DNS records in a zone
    question: What records are in a DNS zone?
  - id: postApiDnsZonesByZoneIdRecords
    intent: Add a DNS record to a zone
    question: How do I add a host record to a DNS zone?
  - id: getApiDnsZonesByZoneIdRecordsByRecordId
    intent: Get a DNS record
    question: What content and TTL does a DNS record have?
  phrasing_ops: 10
  slug: netbird-dns-zones-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage CrowdStrike Falcon EDR integrations.
  name: NetBird EDR Falcon Integrations API
  phrasing_intents:
  - id: createFalconEDRIntegration
    intent: Create an EDR Falcon integration
    question: How do I connect CrowdStrike Falcon to my Zero Trust network?
  - id: getApiIntegrationsEdrFalcon
    intent: Get the EDR Falcon integration
    question: Which Falcon integration is configured for my Zero Trust network?
  - id: updateFalconEDRIntegration
    intent: Update the EDR Falcon integration
    question: How do I change the Falcon integration's client ID or secret?
  - id: deleteApiIntegrationsEdrFalcon
    intent: Delete the EDR Falcon integration
    question: How do I remove the Falcon integration?
  phrasing_ops: 4
  slug: netbird-edr-falcon-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage FleetDM EDR integrations.
  name: NetBird EDR FleetDM Integrations API
  phrasing_intents:
  - id: createFleetDMEDRIntegration
    intent: Create an EDR FleetDM integration
    question: How do I connect FleetDM to EDR for a new group?
  - id: getApiIntegrationsEdrFleetdm
    intent: Get the EDR FleetDM integration
    question: What FleetDM integration settings are configured for EDR?
  - id: updateFleetDMEDRIntegration
    intent: Update the EDR FleetDM integration
    question: How do I change the FleetDM server URL or API token for EDR?
  - id: deleteApiIntegrationsEdrFleetdm
    intent: Delete the EDR FleetDM integration
    question: How do I remove the FleetDM integration from EDR?
  phrasing_ops: 4
  slug: netbird-edr-fleetdm-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage Huntress EDR integrations.
  name: NetBird EDR Huntress Integrations API
  phrasing_intents:
  - id: createHuntressEDRIntegration
    intent: Create an EDR Huntress integration
    question: How do I connect Huntress EDR to my NetBird groups?
  - id: getApiIntegrationsEdrHuntress
    intent: Get the EDR Huntress integration
    question: What API key and groups does my EDR Huntress integration use?
  - id: updateHuntressEDRIntegration
    intent: Update the EDR Huntress integration
    question: How do I rotate the API key on an existing Huntress integration?
  - id: deleteApiIntegrationsEdrHuntress
    intent: Delete the EDR Huntress integration
    question: How do I disconnect Huntress EDR from NetBird?
  phrasing_ops: 4
  slug: netbird-edr-huntress-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage Microsoft Intune EDR integrations.
  name: NetBird EDR Intune Integrations API
  phrasing_intents:
  - id: createEDRIntegration
    intent: Create an EDR Intune integration
    question: How do I connect Intune to EDR for a new tenant?
  - id: getEDRIntegration
    intent: Get the EDR Intune integration
    question: What Intune integration is configured for EDR?
  - id: updateEDRIntegration
    intent: Update the EDR Intune integration
    question: How do I rotate the client secret on the EDR Intune integration?
  - id: deleteIntegration
    intent: Delete the EDR Intune integration
    question: How do I remove the EDR Intune integration?
  phrasing_ops: 4
  slug: netbird-edr-intune-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage EDR compliance bypass for peers.
  name: NetBird EDR Peers API
  phrasing_intents:
  - id: bypassCompliance
    intent: Bypass EDR compliance checks for a peer
    question: Can an admin bypass EDR compliance checks for a non-compliant device?
  - id: revokeBypass
    intent: Revoke a peer's compliance bypass
    question: How do I stop an admin bypass from protecting a device?
  - id: listBypassedPeers
    intent: List peers with compliance bypassed
    question: Which devices currently have EDR compliance bypassed?
  phrasing_ops: 3
  slug: netbird-edr-peers-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage SentinelOne EDR integrations.
  name: NetBird EDR SentinelOne Integrations API
  phrasing_intents:
  - id: createSentinelOneEDRIntegration
    intent: Create a SentinelOne EDR integration
    question: How do I connect SentinelOne EDR so new agents are auto-approved?
  - id: getApiIntegrationsEdrSentinelone
    intent: Get the SentinelOne EDR integration
    question: What API URL and groups does my SentinelOne EDR integration use?
  - id: updateSentinelOneEDRIntegration
    intent: Update the SentinelOne EDR integration
    question: How do I rotate the API token on my SentinelOne EDR integration?
  - id: deleteApiIntegrationsEdrSentinelone
    intent: Delete the SentinelOne EDR integration
    question: How do I remove the SentinelOne EDR integration?
  phrasing_ops: 4
  slug: netbird-edr-sentinelone-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage event streaming integrations.
  name: NetBird Event Streaming Integrations API
  phrasing_intents:
  - id: createIntegration
    intent: Create an event streaming integration
    question: How do I stream NetBird events to Datadog or S3?
  - id: getAllIntegrations
    intent: List event streaming integrations
    question: Which event streaming integrations are set up for my account?
  - id: getIntegration
    intent: Get an event streaming integration
    question: What platform and config does a specific event streaming integration use?
  - id: updateIntegration
    intent: Update an event streaming integration
    question: How do I change the config of an existing event streaming integration?
  - id: deleteIntegration
    intent: Delete an event streaming integration
    question: How do I stop Event Streaming from sending events to a destination I no longer use?
  phrasing_ops: 5
  slug: netbird-event-streaming-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: View information about the account and network events.
  name: NetBird Events API
  phrasing_intents:
  - id: getApiEventsAudit
    intent: List audit events
    question: Who changed what in the network recently?
  - id: getApiEventsNetworkTraffic
    intent: List network traffic events
    question: Which users sent or received traffic on the mesh network?
  - id: getApiEventsProxy
    intent: List reverse proxy access logs
    question: Who is accessing the reverse proxy and from where?
  phrasing_ops: 3
  slug: netbird-events-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: The Geo Locations API from NetBird — 2 operation(s) for geo locations.
  name: NetBird Geo Locations API
  phrasing_intents:
  - id: getApiLocationsCountries
    intent: List countries available for geo locations
    question: Which countries can I set geo location rules for?
  - id: getApiLocationsCountriesByCountryCities
    intent: List cities in a country for geo locations
    question: What cities are available for geo location rules in a given country?
  phrasing_ops: 2
  slug: netbird-geo-locations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about groups.
  name: NetBird Groups API
  phrasing_intents:
  - id: getApiGroups
    intent: List groups
    question: Which groups exist in my NetBird account?
  - id: postApiGroups
    intent: Create a group
    question: How do I create a new group for my peers?
  - id: getApiGroupsByGroupId
    intent: Get a group
    question: What peers and resources are in a particular group?
  - id: putApiGroupsByGroupId
    intent: Replace a group
    question: How do I rename an existing group?
  - id: deleteApiGroupsByGroupId
    intent: Delete a group
    question: How do I delete a group I no longer use?
  phrasing_ops: 5
  slug: netbird-groups-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about identity providers.
  name: NetBird Identity Providers API
  phrasing_intents:
  - id: getApiIdentityProviders
    intent: List identity providers
    question: Which identity providers are configured for my account?
  - id: postApiIdentityProviders
    intent: Add an identity provider
    question: How do I add an OAuth2 identity provider so users can sign in?
  - id: getApiIdentityProvidersByIdpId
    intent: Get an identity provider
    question: What issuer and type does a specific identity provider have?
  - id: putApiIdentityProvidersByIdpId
    intent: Update an identity provider
    question: How do I rotate the client secret on an existing identity provider?
  - id: deleteApiIdentityProvidersByIdpId
    intent: Delete an identity provider
    question: How do I remove an identity provider from my account?
  phrasing_ops: 5
  slug: netbird-identity-providers-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage Azure AD identity provider integrations for user and group sync.
  name: NetBird IDP Azure Integrations API
  phrasing_intents:
  - id: createAzureIntegration
    intent: Create an Azure AD IDP integration
    question: How do I sync my Azure AD groups into NetBird?
  - id: getAllAzureIntegrations
    intent: List Azure AD IDP integrations
    question: Which Azure AD identity provider integrations are set up for my account?
  - id: getAzureIntegration
    intent: Get an Azure AD IDP integration
    question: What tenant and client ID does a specific Azure IDP integration use?
  - id: updateAzureIntegration
    intent: Update an Azure AD IDP integration
    question: How do I change the sync interval of an existing Azure IDP integration?
  - id: deleteAzureIntegration
    intent: Delete an Azure AD IDP integration
    question: How do I remove an Azure AD IDP integration?
  - id: syncAzureIntegration
    intent: Trigger a manual sync of an Azure IDP integration
    question: How do I force a manual sync of my Azure AD groups right now?
  - id: getAzureIntegrationLogs
    intent: Get sync logs for an Azure IDP integration
    question: What went wrong in the last sync of my Azure AD IDP integration?
  phrasing_ops: 7
  slug: netbird-idp-azure-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage Google Workspace identity provider integrations for user and group sync.
  name: NetBird IDP Google Integrations API
  phrasing_intents:
  - id: createGoogleIntegration
    intent: Create a Google Workspace IDP integration
    question: How do I sync my Google Workspace groups into NetBird?
  - id: getAllGoogleIntegrations
    intent: List Google Workspace IDP integrations
    question: Which Google Workspace IDP integrations are set up on my account?
  - id: getGoogleIntegration
    intent: Get a Google IDP integration
    question: What are the settings of one Google Workspace IDP integration?
  - id: updateGoogleIntegration
    intent: Update a Google IDP integration
    question: How do I change the group prefixes synced from Google Workspace?
  - id: deleteGoogleIntegration
    intent: Delete a Google IDP integration
    question: How do I remove a Google Workspace IDP integration?
  - id: syncGoogleIntegration
    intent: Trigger a manual sync of a Google IDP integration
    question: How do I force a Google Workspace sync right now?
  - id: getGoogleIntegrationLogs
    intent: Get sync logs for a Google IDP integration
    question: What happened in the last Google Workspace sync of an integration?
  phrasing_ops: 7
  slug: netbird-idp-google-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage Okta SCIM identity provider integrations for user and group sync.
  name: NetBird IDP Okta SCIM Integrations API
  phrasing_intents:
  - id: createOktaScimIntegration
    intent: Create an Okta SCIM IDP integration
    question: How do I sync my Okta users into NetBird with SCIM?
  - id: getAllOktaScimIntegrations
    intent: List Okta SCIM IDP integrations
    question: Which Okta SCIM integrations exist for my account?
  - id: getOktaScimIntegration
    intent: Get an Okta SCIM IDP integration
    question: What groups and users does a specific Okta SCIM integration sync?
  - id: updateOktaScimIntegration
    intent: Update an Okta SCIM IDP integration
    question: How do I change the group prefixes on an existing Okta SCIM integration?
  - id: deleteOktaScimIntegration
    intent: Delete an Okta SCIM IDP integration
    question: How do I remove an Okta SCIM integration?
  - id: regenerateOktaScimToken
    intent: Regenerate an Okta SCIM token
    question: How do I rotate the SCIM API token for an Okta integration?
  - id: getOktaScimIntegrationLogs
    intent: Get Okta SCIM sync logs
    question: Why did the sync fail for my Okta SCIM integration?
  phrasing_ops: 7
  slug: netbird-idp-okta-scim-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage generic SCIM identity provider integrations for user and group sync.
  name: NetBird IDP SCIM Integrations API
  phrasing_intents:
  - id: createSCIMIntegration
    intent: Create a SCIM identity provider integration
    question: How do I connect my identity provider's SCIM endpoint to NetBird?
  - id: getAllSCIMIntegrations
    intent: List SCIM identity provider integrations
    question: Which SCIM identity provider integrations are configured for my account?
  - id: getSCIMIntegration
    intent: Get a SCIM identity provider integration
    question: What provider and prefix does a specific SCIM integration use?
  - id: updateSCIMIntegration
    intent: Update a SCIM identity provider integration
    question: How do I disable a SCIM integration or change its group prefixes?
  - id: deleteSCIMIntegration
    intent: Delete a SCIM identity provider integration
    question: How do I remove a SCIM integration I no longer use?
  - id: regenerateSCIMToken
    intent: Regenerate a SCIM integration's API token
    question: How do I rotate the SCIM API token for an identity provider integration?
  - id: getSCIMIntegrationLogs
    intent: Get sync logs for a SCIM integration
    question: Why did a user or group fail to sync through my SCIM integration?
  phrasing_ops: 7
  slug: netbird-idp-scim-integrations-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about the ingress peers and ports.
  name: NetBird Ingress Ports API
  phrasing_intents:
  - id: getApiPeersByPeerIdIngressPorts
    intent: List a peer's ingress port allocations
    question: Which ports are forwarded to a peer through ingress?
  - id: postApiPeersByPeerIdIngressPorts
    intent: Create an ingress port allocation
    question: How do I forward ports to a peer through ingress?
  - id: getApiPeersByPeerIdIngressPortsByAllocationId
    intent: Get one ingress port allocation
    question: What ports does a specific ingress allocation forward?
  - id: putApiPeersByPeerIdIngressPortsByAllocationId
    intent: Update an ingress port allocation
    question: How do I change the port ranges on an existing ingress allocation?
  - id: deleteApiPeersByPeerIdIngressPortsByAllocationId
    intent: Delete an ingress port allocation
    question: How do I stop forwarding ports to a peer through ingress?
  - id: getApiIngressPeers
    intent: List ingress peers
    question: Which peers are set up as ingress peers?
  - id: postApiIngressPeers
    intent: Create an ingress peer
    question: How do I make a peer an ingress peer for port forwarding?
  - id: getApiIngressPeersByIngressPeerId
    intent: Get an ingress peer
    question: Is a given ingress peer enabled?
  phrasing_ops: 10
  slug: netbird-ingress-ports-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  conformant_ops: 1
  description: Instance setup and status endpoints for initial configuration.
  name: NetBird Instance API
  phrasing_intents:
  - id: getApiInstance
    intent: Check whether initial setup is required
    question: Has my NetBird instance been set up yet?
  - id: getApiInstanceVersion
    intent: Get the instance version
    question: Which version of the management server am I running?
  - id: postApiSetup
    intent: Create the first admin user
    question: How do I create the initial admin user for my instance?
  phrasing_ops: 3
  slug: netbird-instance-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage and retrieve account invoices.
  name: NetBird Invoice API
  phrasing_intents:
  - id: getApiIntegrationsBillingInvoices
    intent: List paid invoices
    question: Which invoices have I already paid?
  - id: getApiIntegrationsBillingInvoicesByIdPdf
    intent: Get an invoice as a PDF
    question: How do I download an invoice as a PDF?
  - id: getApiIntegrationsBillingInvoicesByIdCsv
    intent: Export an invoice as CSV
    question: Can I export an invoice to CSV for accounting?
  phrasing_ops: 3
  slug: netbird-invoice-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about remote jobs.
  name: NetBird Jobs API
  phrasing_intents:
  - id: getApiPeersByPeerIdJobs
    intent: List a peer's jobs
    question: What jobs are running or queued for a peer?
  - id: postApiPeersByPeerIdJobs
    intent: Queue a job for a peer
    question: How do I send a workload to a peer?
  - id: getApiPeersByPeerIdJobsByJobId
    intent: Get a peer job
    question: What is the status of a specific job on a peer?
  phrasing_ops: 3
  slug: netbird-jobs-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: MSP portal for Tenant management.
  name: NetBird MSP API
  phrasing_intents:
  - id: getApiIntegrationsMspTenants
    intent: List MSP tenants
    question: Which tenants are connected to my MSP account?
  - id: postApiIntegrationsMspTenants
    intent: Create an MSP tenant
    question: How do I add a new tenant account to my MSP?
  - id: putApiIntegrationsMspTenantsById
    intent: Update an MSP tenant
    question: Can I rename an existing MSP tenant?
  - id: postApiIntegrationsMspTenantsByIdUnlink
    intent: Unlink a tenant from the MSP
    question: How do I disconnect a tenant from my MSP account?
  - id: postApiIntegrationsMspTenantsByIdDns
    intent: Verify a tenant's DNS challenge
    question: How do I verify a tenant's domain DNS record?
  - id: postApiIntegrationsMspTenantsByIdSubscription
    intent: Create a subscription for a tenant
    question: How do I create a subscription for a tenant?
  - id: postApiIntegrationsMspTenantsByIdInvite
    intent: Invite an account to be a tenant
    question: How do I invite an existing account to become a tenant?
  - id: putApiIntegrationsMspTenantsByIdInvite
    intent: Accept or decline a tenant invitation
    question: How do I accept an invitation to be a tenant?
  phrasing_ops: 8
  slug: netbird-msp-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: The Networks API from NetBird — 7 operation(s) for networks.
  name: NetBird Networks API
  phrasing_intents:
  - id: getApiNetworks
    intent: List all networks
    question: Which networks exist in my NetBird account?
  - id: postApiNetworks
    intent: Create a network
    question: How do I create a new network?
  - id: getApiNetworksByNetworkId
    intent: Get a network's details
    question: What name and description does a specific network have?
  - id: putApiNetworksByNetworkId
    intent: Rename or replace a network
    question: How do I rename an existing network?
  - id: deleteApiNetworksByNetworkId
    intent: Delete a network
    question: How do I delete a network?
  - id: getApiNetworksByNetworkIdResources
    intent: List a network's resources
    question: Which resources are in a given network?
  - id: postApiNetworksByNetworkIdResources
    intent: Add a resource to a network
    question: How do I add a new resource address to a network?
  - id: getApiNetworksByNetworkIdResourcesByResourceId
    intent: Get a network resource
    question: What address and groups does a specific network resource have?
  phrasing_ops: 16
  slug: netbird-networks-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage notification channels for account event alerts.
  name: NetBird Notifications API
  phrasing_intents:
  - id: listNotificationEventTypes
    intent: List notification event types
    question: Which activity event types can I subscribe to in a notification channel?
  - id: listNotificationChannels
    intent: List notification channels
    question: Which notification channels are configured for my account?
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I get email or webhook notifications when a peer goes offline?
  - id: getNotificationChannel
    intent: Get a notification channel
    question: What target and event types does a specific notification channel use?
  - id: updateNotificationChannel
    intent: Update a notification channel
    question: How do I change which event types an existing notification channel listens to?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I stop receiving notifications by removing a channel?
  phrasing_ops: 6
  slug: netbird-notifications-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about peers.
  name: NetBird Peers API
  phrasing_intents:
  - id: getApiPeers
    intent: List all peers
    question: Which peers are connected to my NetBird network?
  - id: getApiPeersByPeerId
    intent: Get a peer's details
    question: What is the status of a specific peer?
  - id: putApiPeersByPeerId
    intent: Update a peer's settings
    question: How do I rename a peer or change its SSH settings?
  - id: deleteApiPeersByPeerId
    intent: Delete a peer
    question: How do I remove a peer from the network?
  - id: getApiPeersByPeerIdAccessiblePeers
    intent: List peers a peer can connect to
    question: Which peers can a given peer reach in the mesh?
  - id: postApiPeersByPeerIdTemporaryAccess
    intent: Create a temporary access peer
    question: How do I let someone connect to one peer for a limited time?
  phrasing_ops: 6
  slug: netbird-peers-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Retrieve available plans and products.
  name: NetBird Plans API
  phrasing_intents:
  - id: getApiIntegrationsBillingPlans
    intent: List available billing plans
    question: Which billing plans are available for my account?
  phrasing_ops: 1
  slug: netbird-plans-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about policies.
  name: NetBird Policies API
  phrasing_intents:
  - id: getApiPolicies
    intent: List all posture policies
    question: Which posture policies are configured in my NetBird account?
  - id: postApiPolicies
    intent: Create a posture policy
    question: How do I create a new posture policy?
  - id: getApiPoliciesByPolicyId
    intent: Get one posture policy
    question: What rules does a specific policy contain?
  - id: putApiPoliciesByPolicyId
    intent: Update a posture policy
    question: Can I replace a policy's rules?
  - id: deleteApiPoliciesByPolicyId
    intent: Delete a posture policy
    question: How do I remove a policy?
  phrasing_ops: 5
  slug: netbird-policies-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Access customer portal for subscription management.
  name: NetBird Portal API
  phrasing_intents:
  - id: getApiIntegrationsBillingPortal
    intent: Get the customer portal URL
    question: Where do my customers go to pay their invoice?
  phrasing_ops: 1
  slug: netbird-portal-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about posture checks.
  name: NetBird Posture Checks API
  phrasing_intents:
  - id: getApiPostureChecks
    intent: List posture checks
    question: Which posture checks are configured for my network?
  - id: postApiPostureChecks
    intent: Create a posture check
    question: How do I add a new posture check to my network?
  - id: getApiPostureChecksByPostureCheckId
    intent: Get a posture check
    question: What checks does a specific posture check run?
  - id: putApiPostureChecksByPostureCheckId
    intent: Replace a posture check
    question: How do I replace an existing posture check?
  - id: deleteApiPostureChecksByPostureCheckId
    intent: Delete a posture check
    question: How do I remove a posture check?
  phrasing_ops: 5
  slug: netbird-posture-checks-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about routes.
  name: NetBird Routes API
  phrasing_intents:
  - id: getApiRoutes
    intent: List all routing routes
    question: Which routes are configured on my network?
  - id: postApiRoutes
    intent: Create a route to a network or domain
    question: How do I route traffic to a private network CIDR?
  - id: getApiRoutesByRouteId
    intent: Get a route
    question: What network or domains does a specific route cover?
  - id: putApiRoutesByRouteId
    intent: Update a route
    question: How do I change the metric of an existing route?
  - id: deleteApiRoutesByRouteId
    intent: Delete a route
    question: How do I remove a route?
  phrasing_ops: 5
  slug: netbird-routes-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about reverse proxy services.
  name: NetBird Services API
  phrasing_intents:
  - id: getApiReverseProxiesClusters
    intent: List reverse proxy clusters
    question: Which proxy clusters are available and connected?
  - id: getApiReverseProxiesServices
    intent: List reverse proxy services
    question: What reverse proxy services are configured?
  - id: postApiReverseProxiesServices
    intent: Create a reverse proxy service
    question: How do I set up a new reverse proxy service for my domain?
  - id: getApiReverseProxiesServicesByServiceId
    intent: Get a reverse proxy service
    question: What targets and settings does a specific proxy service have?
  - id: putApiReverseProxiesServicesByServiceId
    intent: Update a reverse proxy service
    question: How do I change the targets of an existing proxy service?
  - id: deleteApiReverseProxiesServicesByServiceId
    intent: Delete a reverse proxy service
    question: How do I remove a proxy service I no longer need?
  - id: getApiReverseProxiesDomains
    intent: List custom proxy domains
    question: Which custom domains are set up for proxy services?
  - id: postApiReverseProxiesDomains
    intent: Add a custom domain for proxy services
    question: How do I add a custom domain for my proxy services?
  phrasing_ops: 10
  slug: netbird-services-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about setup keys.
  name: NetBird Setup Keys API
  phrasing_intents:
  - id: getApiSetupKeys
    intent: List setup keys
    question: What setup keys exist for registering new peers?
  - id: postApiSetupKeys
    intent: Create a setup key
    question: How do I generate a one-time setup key for a new peer?
  - id: getApiSetupKeysByKeyId
    intent: Get a setup key
    question: What groups and expiry does a specific setup key assign?
  - id: putApiSetupKeysByKeyId
    intent: Revoke or update a setup key
    question: How do I revoke a setup key so no more peers can use it?
  - id: deleteApiSetupKeysByKeyId
    intent: Delete a setup key
    question: How do I permanently delete a setup key?
  phrasing_ops: 5
  slug: netbird-setup-keys-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Manage and view information about account subscriptions.
  name: NetBird Subscription API
  phrasing_intents:
  - id: getApiIntegrationsBillingSubscription
    intent: Get the current subscription
    question: Which subscription tier am I on?
  - id: putApiIntegrationsBillingSubscription
    intent: Change the subscription tier
    question: How do I upgrade my subscription to a different tier?
  phrasing_ops: 2
  slug: netbird-subscription-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about tokens.
  name: NetBird Tokens API
  phrasing_intents:
  - id: getApiUsersByUserIdTokens
    intent: List a user's API tokens
    question: Which API tokens have I issued to a user?
  - id: postApiUsersByUserIdTokens
    intent: Create an API token for a user
    question: How do I issue a new API token to a user?
  - id: getApiUsersByUserIdTokensByTokenId
    intent: Retrieve one user token
    question: What are the details of a specific token for a user?
  - id: deleteApiUsersByUserIdTokensByTokenId
    intent: Revoke a user's API token
    question: How do I revoke a user's API token?
  phrasing_ops: 4
  slug: netbird-tokens-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Retrieve current usage statistics for the account.
  name: NetBird Usage API
  phrasing_intents:
  - id: getApiIntegrationsBillingUsage
    intent: Get current usage
    question: What is my current usage for billing?
  phrasing_ops: 1
  slug: netbird-usage-api
- baseURL: https://api.netbird.io
  baseurl_source: declared
  description: Interact with and view information about users.
  name: NetBird Users API
  phrasing_intents:
  - id: getApiUsers
    intent: List users
    question: Who are the users in my NetBird account?
  - id: postApiUsers
    intent: Create a service user or invite a regular user
    question: How do I create a service user?
  - id: putApiUsersByUserId
    intent: Update a user
    question: How do I change a user's role?
  - id: deleteApiUsersByUserId
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: postApiUsersByUserIdInvite
    intent: Resend a user's invitation
    question: How do I resend an invitation to a user?
  - id: postApiUsersByUserIdApprove
    intent: Approve a pending user
    question: How do I approve a user waiting for approval?
  - id: deleteApiUsersByUserIdReject
    intent: Reject a pending user
    question: How do I reject a user who hasn't been approved yet?
  - id: putApiUsersByUserIdPassword
    intent: Change a user's password
    question: How do I change a user's password?
  phrasing_ops: 15
  slug: netbird-users-api
artifact_total: 87
collections:
- collection_type: open
  name: NetBird REST Accounts API
  slug: open-netbird-accounts-api
- collection_type: open
  name: NetBird REST Accounts AWS Marketplace API
  slug: open-netbird-aws-marketplace-api
- collection_type: open
  name: NetBird REST Accounts Checkout API
  slug: open-netbird-checkout-api
- collection_type: open
  name: NetBird REST Accounts DNS API
  slug: open-netbird-dns-api
- collection_type: open
  name: NetBird REST Accounts DNS Zones API
  slug: open-netbird-dns-zones-api
- collection_type: open
  name: NetBird REST Accounts EDR Falcon Integrations API
  slug: open-netbird-edr-falcon-integrations-api
- collection_type: open
  name: NetBird REST Accounts EDR FleetDM Integrations API
  slug: open-netbird-edr-fleetdm-integrations-api
- collection_type: open
  name: NetBird REST Accounts EDR Huntress Integrations API
  slug: open-netbird-edr-huntress-integrations-api
- collection_type: open
  name: NetBird REST Accounts EDR Intune Integrations API
  slug: open-netbird-edr-intune-integrations-api
- collection_type: open
  name: NetBird REST Accounts EDR Peers API
  slug: open-netbird-edr-peers-api
- collection_type: open
  name: NetBird REST Accounts EDR SentinelOne Integrations API
  slug: open-netbird-edr-sentinelone-integrations-api
- collection_type: open
  name: NetBird REST Accounts Event Streaming Integrations API
  slug: open-netbird-event-streaming-integrations-api
- collection_type: open
  name: NetBird REST Accounts Events API
  slug: open-netbird-events-api
- collection_type: open
  name: NetBird REST Accounts Geo Locations API
  slug: open-netbird-geo-locations-api
- collection_type: open
  name: NetBird REST Accounts Groups API
  slug: open-netbird-groups-api
- collection_type: open
  name: NetBird REST Accounts Identity Providers API
  slug: open-netbird-identity-providers-api
- collection_type: open
  name: NetBird REST Accounts IDP Azure Integrations API
  slug: open-netbird-idp-azure-integrations-api
- collection_type: open
  name: NetBird REST Accounts IDP Google Integrations API
  slug: open-netbird-idp-google-integrations-api
- collection_type: open
  name: NetBird REST Accounts IDP Okta SCIM Integrations API
  slug: open-netbird-idp-okta-scim-integrations-api
- collection_type: open
  name: NetBird REST Accounts IDP SCIM Integrations API
  slug: open-netbird-idp-scim-integrations-api
- collection_type: open
  name: NetBird REST Accounts Ingress Ports API
  slug: open-netbird-ingress-ports-api
- collection_type: open
  name: NetBird REST Accounts Instance API
  slug: open-netbird-instance-api
- collection_type: open
  name: NetBird REST Accounts Invoice API
  slug: open-netbird-invoice-api
- collection_type: open
  name: NetBird REST Accounts Jobs API
  slug: open-netbird-jobs-api
- collection_type: open
  name: NetBird REST Accounts MSP API
  slug: open-netbird-msp-api
- collection_type: open
  name: NetBird REST Accounts Networks API
  slug: open-netbird-networks-api
- collection_type: open
  name: NetBird REST Accounts Notifications API
  slug: open-netbird-notifications-api
- collection_type: open
  name: NetBird REST Accounts Peers API
  slug: open-netbird-peers-api
- collection_type: open
  name: NetBird REST Accounts Plans API
  slug: open-netbird-plans-api
- collection_type: open
  name: NetBird REST Accounts Policies API
  slug: open-netbird-policies-api
- collection_type: open
  name: NetBird REST Accounts Portal API
  slug: open-netbird-portal-api
- collection_type: open
  name: NetBird REST Accounts Posture Checks API
  slug: open-netbird-posture-checks-api
- collection_type: open
  name: NetBird REST Accounts Routes API
  slug: open-netbird-routes-api
- collection_type: open
  name: NetBird REST Accounts Services API
  slug: open-netbird-services-api
- collection_type: open
  name: NetBird REST Accounts Setup Keys API
  slug: open-netbird-setup-keys-api
- collection_type: open
  name: NetBird REST Accounts Subscription API
  slug: open-netbird-subscription-api
- collection_type: open
  name: NetBird REST Accounts Tokens API
  slug: open-netbird-tokens-api
- collection_type: open
  name: NetBird REST Accounts Usage API
  slug: open-netbird-usage-api
- collection_type: open
  name: NetBird REST Accounts Users API
  slug: open-netbird-users-api
- collection_type: open
  name: NetBird REST API
  slug: open-netbird
common:
- group: operate
  href: https://artifacts.apis.io/netbird/rate-limits/netbird-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netbird-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netbird/finops/netbird-finops.yml
  title: ''
  type: FinOps
  url: finops/netbird-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://netbird.io/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://netbird.io/pricing
- group: commercial
  href: https://artifacts.apis.io/netbird/plans/netbird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netbird-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/netbird/capabilities/netbird-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/netbird-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/netbird/agentic-access/netbird-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netbird-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netbird/security/netbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbird-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/netbird/authentication/netbird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netbird-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netbirdio
- group: company
  title: ''
  type: Website
  url: https://netbird.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netbird.io/
- group: docs
  title: ''
  type: API Documentation
  url: https://docs.netbird.io/api
- group: build
  title: ''
  type: GitHub
  url: https://github.com/netbirdio/netbird
- group: company
  title: ''
  type: Blog
  url: https://netbird.io/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.netbird.io/llms.txt
created: '2025-02-09'
description: NetBird is an Open-Source Zero Trust Networking platform that allows you to create secure private networks for your organization or home. We designed NetBird to be simple and fast, requiring near-zero configuration effort and leaving behind the hassle of opening ports, complex firewall rules, VPN gateways, etc.
finops:
- has_sources: false
  method: generated
  name: NetBird Finops
  primary_unit: request
  service_category: API
  slug: netbird-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netbird.png
layout: provider
modified: '2026-10-06'
name: NetBird
nav: Providers
network: true
overview: 'NetBird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Accounts API, AWS Marketplace API, Checkout API, and 36 more. Tagged areas include Networking, VPN, Zero Trust, Open Source, and Wire Guard.


  The NetBird catalog on APIs.io includes 1 Spectral governance ruleset.


  NetBird''s developer surface includes pricing, authentication, documentation, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: NetBird Plans Pricing
  plan_count: 4
  slug: netbird-plans-pricing
- name: NetBird Price Estimates
  plan_count: 0
  slug: netbird-price-estimates
random_paper: 16
rate_limits:
- limit_count: 5
  name: NetBird Rate Limits
  slug: netbird-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: NetBird API Rules
  rule_count: 61
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 13
  slug: netbird-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 61.3
    developer_ergonomics: 31.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netbird/netbird-2026-06-20T190148.png
security:
- kind: authentication
  name: NetBird Authentication
  slug: netbird-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NetBird Domain Security
  slug: netbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netbird
tags:
- Networking
- VPN
- Zero Trust
- Open Source
- Wire Guard
- Security
website: https://netbird.io/
---
