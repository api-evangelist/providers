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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 4
  name: DNSFilter Agentic Access
  operation_count: 280
  slug: dnsfilter-agentic-access
  summary_line: 280 operations · 111 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Agent Local User Bulk Deletes API from DNSFilter — 3 operation(s) for agent local user bulk deletes.
  name: DNSFilter Agent Local User Bulk Deletes API
  phrasing_intents:
  - id: V1_Agent_Local_User_Bulk_Deletes-create
    intent: Bulk delete agent local users
    question: How do I delete many local users on agents at once?
  - id: V1_Agent_Local_User_Bulk_Deletes-show
    intent: Get a bulk local user delete
    question: Has my bulk local user delete finished?
  - id: V1_Agent_Local_User_Bulk_Deletes-counts
    intent: Count users in a bulk local user delete
    question: How many users are in a local user bulk delete?
  phrasing_ops: 3
  slug: dnsfilter-agent-local-user-bulk-deletes-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Agent Local Users API from DNSFilter — 4 operation(s) for agent local users.
  name: DNSFilter Agent Local Users API
  phrasing_intents:
  - id: V1_Agent_Local_Users-index
    intent: List agent local users
    question: Which users have agent local accounts in my organization?
  - id: V1_Agent_Local_Users-all
    intent: List all agent local users
    question: How do I get every agent local user across my organization?
  - id: V1_Agent_Local_Users-show
    intent: Get an agent local user
    question: What basic info is stored for one agent local user?
  - id: V1_Agent_Local_Users-update
    intent: Update an agent local user
    question: How do I change an agent local user's settings?
  - id: V1_Agent_Local_Users-destroy
    intent: Delete an agent local user
    question: How do I remove an agent local user?
  - id: V2_Agent_Local_Users-counts
    intent: Count agent local users by policy assignment
    question: How many agent local users have a policy assigned versus not?
  phrasing_ops: 6
  slug: dnsfilter-agent-local-users-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Agent Local Users CSV Export API from DNSFilter — 2 operation(s) for agent local users csv export.
  name: DNSFilter Agent Local Users CSV Export API
  phrasing_intents:
  - id: V2_Agent_Local_Users_CSV_Export-create
    intent: Export agent local users to CSV
    question: How do I export the local users on my agents to a CSV file?
  - id: V2_Agent_Local_Users_CSV_Export-show
    intent: Get an agent local users CSV export
    question: Has my agent local users CSV export finished?
  phrasing_ops: 2
  slug: dnsfilter-agent-local-users-csv-export-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Api Keys API from DNSFilter — 3 operation(s) for api keys.
  name: DNSFilter Api Keys API
  phrasing_intents:
  - id: V1_Api_Keys-create
    intent: Create an API key
    question: How do I generate a new API key?
  - id: V1_Api_Keys-index
    intent: List API keys
    question: Which API keys have I created?
  - id: V1_Api_Keys-show
    intent: Show an API key
    question: What are the details of one API key?
  - id: V1_Api_Keys-destroy
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: V1_Api_Keys-revoke
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working?
  phrasing_ops: 5
  slug: dnsfilter-api-keys-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Application Categories API from DNSFilter — 2 operation(s) for application categories.
  name: DNSFilter Application Categories API
  phrasing_intents:
  - id: V1_Application_Categories-index
    intent: List application categories
    question: Which application categories are available to block or allow?
  - id: V1_Application_Categories-show
    intent: Get an application category
    question: What are the details of one application category?
  phrasing_ops: 2
  slug: dnsfilter-application-categories-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: Get information about available applications for the allow and block lists.
  name: DNSFilter Applications API
  phrasing_intents:
  - id: V1_Applications-index
    intent: List applications
    question: Which applications are available for filtering?
  - id: V1_Applications-all
    intent: List all applications including deleted ones
    question: Can I see applications that were deleted?
  - id: V1_Applications-show
    intent: Get an application's basic info
    question: What basic info is stored for one application?
  phrasing_ops: 3
  slug: dnsfilter-applications-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Billings API from DNSFilter — 2 operation(s) for billings.
  name: DNSFilter Billings API
  phrasing_intents:
  - id: V1_Billings-show
    intent: Show my organization's billing info
    question: What billing information is registered for my organization?
  - id: V1_Billings-create
    intent: Register a payment method for billing
    question: How do I register a new payment method for my organization?
  - id: V1_Billings-address_show
    intent: Show my organization's billing address
    question: What billing address is on file for my organization?
  - id: V1_Billings-address_update
    intent: Update my organization's billing address
    question: How do I change the billing address on file?
  phrasing_ops: 4
  slug: dnsfilter-billings-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Block Pages API from DNSFilter — 3 operation(s) for block pages.
  name: DNSFilter Block Pages API
  phrasing_intents:
  - id: V1_Block_Pages-index
    intent: List block pages
    question: Which block pages are configured for my user?
  - id: V1_Block_Pages-create
    intent: Create a block page
    question: How do I add a custom block page for a blocked site?
  - id: V1_Block_Pages-all
    intent: List all block pages
    question: Can I get every block page my user has, not just the ones I listed?
  - id: V1_Block_Pages-show
    intent: Get a block page
    question: What organization and contact email does a specific block page show?
  - id: V1_Block_Pages-update
    intent: Update a block page
    question: Can I change the organization name shown on an existing block page?
  - id: V1_Block_Pages-destroy
    intent: Delete a block page
    question: How do I remove a block page I no longer use?
  phrasing_ops: 6
  slug: dnsfilter-block-pages-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Categories API from DNSFilter — 3 operation(s) for categories.
  name: DNSFilter Categories API
  phrasing_intents:
  - id: V1_Categories-index
    intent: List categories
    question: What categories are available for filtering?
  - id: V1_Categories-all
    intent: List all categories including internal ones
    question: Which categories are internal and not exposed to customers?
  - id: V1_Categories-show
    intent: Get a category
    question: What is the name and ID of a category?
  phrasing_ops: 3
  slug: dnsfilter-categories-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Collection Users API from DNSFilter — 2 operation(s) for collection users.
  name: DNSFilter Collection Users API
  phrasing_intents:
  - id: V1_Collection_Users-index
    intent: List users in a collection
    question: Which users belong to a given collection?
  - id: V1_Collection_Users-create
    intent: Add a user to a collection
    question: How do I add a new user to a collection?
  - id: V1_Collection_Users-show
    intent: Get a collection user's details
    question: What are the permissions of a user in a collection?
  - id: V1_Collection_Users-destroy
    intent: Remove a user from a collection
    question: How do I delete a user from a collection?
  phrasing_ops: 4
  slug: dnsfilter-collection-users-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Cybersight CSV Exports API from DNSFilter — 2 operation(s) for cybersight csv exports.
  name: DNSFilter Cybersight CSV Exports API
  phrasing_intents:
  - id: V2_Cybersight_CSV_Exports-create
    intent: Track a CSV export of Cybersight report data
    question: Can I create a CSV export of Cybersight activity logs with a start and end date?
  - id: V2_Cybersight_CSV_Exports-show
    intent: Get a CyberSight CSV export
    question: Has my CyberSight CSV export finished?
  phrasing_ops: 2
  slug: dnsfilter-cybersight-csv-exports-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Dictionary Lookups API from DNSFilter — 4 operation(s) for dictionary lookups.
  name: DNSFilter Dictionary Lookups API
  phrasing_intents:
  - id: V1_Dictionary_Lookups-qp_methods
    intent: List Quick Protect methods
    question: What Quick Protect methods are available for filtering?
  - id: V2_Dictionary_Lookups-ai_applications
    intent: List AI applications and websites
    question: Which AI applications and websites are on the blocklist?
  - id: V2_Dictionary_Lookups-cyber_sight_activity_types
    intent: List CyberSight activity types
    question: What activity types does CyberSightReports use?
  - id: V2_Dictionary_Lookups-vpn_settings_state_types
    intent: List VPN settings state types
    question: What VPN settings state types exist?
  phrasing_ops: 4
  slug: dnsfilter-dictionary-lookups-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Distributors API from DNSFilter — 23 operation(s) for distributors.
  name: DNSFilter Distributors API
  phrasing_intents:
  - id: V1_Distributors-health
    intent: Check distributor API reachability
    question: Is the distributor API up and reachable?
  - id: V1_Distributors-distributors_index
    intent: Get distributor and parent organization info
    question: What basic information is stored for my distributor and its parent organization?
  - id: V1_Distributors-distributors_update
    intent: Update distributor support information
    question: How do I update the support contact details for my distributor?
  - id: V1_Distributors-msps_index
    intent: Search MSPs
    question: Which MSPs are in my distributor network?
  - id: V1_Distributors-msps_create
    intent: Create an MSP and its parent organization
    question: How do I create a new MSP and its parent organization?
  - id: V1_Distributors-msps_show
    intent: Get an MSP and its parent organization
    question: What basic information is stored for an MSP and its parent organization?
  - id: V1_Distributors-msps_update
    intent: Update an MSP and its parent organization
    question: How do I update an MSP's parent organization data?
  - id: V1_Distributors-msps_cancel
    intent: Cancel an MSP and its sub-organizations
    question: How do I cancel an MSP and all of its sub-organizations?
  phrasing_ops: 29
  slug: dnsfilter-distributors-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Domain Notes API from DNSFilter — 4 operation(s) for domain notes.
  name: DNSFilter Domain Notes API
  phrasing_intents:
  - id: V1_Domain_Notes-show
    intent: Get notes on a domain
    question: What note is attached to a domain on a policy?
  - id: V1_Domain_Notes-update
    intent: Set a note on a domain
    question: How do I add a note to a domain on a policy?
  - id: V1_Domain_Notes-batch_update
    intent: Set notes on many domains at once
    question: Can I add notes to a list of domains in one request?
  - id: V1_Domain_Notes-destroy
    intent: Delete a note on a domain
    question: How do I remove the note from a single domain?
  - id: V1_Domain_Notes-batch_destroy
    intent: Delete notes on many domains
    question: Can I clear notes from a list of domains?
  phrasing_ops: 5
  slug: dnsfilter-domain-notes-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Domains API from DNSFilter — 3 operation(s) for domains.
  name: DNSFilter Domains API
  phrasing_intents:
  - id: V1_Domains-user_lookup
    intent: Look up a domain's categories
    question: Which categories are assigned to a given domain?
  - id: V1_Domains-bulk_lookup
    intent: Look up categories for many domains at once
    question: Can I get the categories for a whole batch of domains in one request?
  - id: V1_Domains-suggest_threat
    intent: Suggest a threat category for a domain
    question: How do I report a domain as a threat?
  phrasing_ops: 3
  slug: dnsfilter-domains-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Enterprise Connections API from DNSFilter — 2 operation(s) for enterprise connections.
  name: DNSFilter Enterprise Connections API
  phrasing_intents:
  - id: V1_Enterprise_Connections-index
    intent: List enterprise connections
    question: Which enterprise connections exist for my organization?
  - id: V1_Enterprise_Connections-create
    intent: Create an enterprise connection
    question: How do I add a new enterprise connection for my organization?
  - id: V1_Enterprise_Connections-show
    intent: Get an enterprise connection
    question: What are the settings of one enterprise connection?
  - id: V1_Enterprise_Connections-update
    intent: Update an enterprise connection
    question: Can I change the authorized domains on an existing enterprise connection?
  - id: V1_Enterprise_Connections-destroy
    intent: Delete an enterprise connection
    question: How do I remove an enterprise connection?
  phrasing_ops: 5
  slug: dnsfilter-enterprise-connections-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Invoices API from DNSFilter — 3 operation(s) for invoices.
  name: DNSFilter Invoices API
  phrasing_intents:
  - id: V1_Invoices-current
    intent: Get the next month's estimated invoice
    question: What does my estimated invoice look like for next month?
  - id: V1_Invoices-index
    intent: List my organization's invoices
    question: Which invoices does my organization have?
  - id: V1_Invoices-show
    intent: Get one invoice
    question: What are the details of a specific invoice?
  phrasing_ops: 3
  slug: dnsfilter-invoices-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The IP Addresses API from DNSFilter — 5 operation(s) for ip addresses.
  name: DNSFilter IP Addresses API
  phrasing_intents:
  - id: V1_IP_Addresses-index
    intent: List IP addresses
    question: Which IP addresses are associated with my account?
  - id: V1_IP_Addresses-create
    intent: Add an IP address
    question: How do I add a new IP address to my account?
  - id: V1_IP_Addresses-all
    intent: List all IP addresses
    question: Can I get every IP address on my account in one call?
  - id: V1_IP_Addresses-show
    intent: Get an IP address
    question: What basic information is stored for one IP address?
  - id: V1_IP_Addresses-update
    intent: Update an IP address
    question: Can I change the details of an existing IP address?
  - id: V1_IP_Addresses-destroy
    intent: Remove an IP address
    question: How do I remove an IP address from my account?
  - id: V1_IP_Addresses-verify
    intent: Check an IP is not already in use
    question: How do I check that an IP address is not already in the system?
  - id: V1_IP_Addresses-myip
    intent: Get the IP address I'm calling from
    question: What IP address is my request coming from?
  phrasing_ops: 8
  slug: dnsfilter-ip-addresses-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The MAC Addresses API from DNSFilter — 3 operation(s) for mac addresses.
  name: DNSFilter MAC Addresses API
  phrasing_intents:
  - id: V1_MAC_Addresses-index
    intent: List MAC addresses in an organization
    question: Which MAC addresses are registered to my organization?
  - id: V1_MAC_Addresses-create
    intent: Register a MAC address
    question: How do I register a new MAC address for filtering?
  - id: V1_MAC_Addresses-all
    intent: List MAC addresses for a user
    question: Which MAC addresses have been seen on my account?
  - id: V1_MAC_Addresses-show
    intent: Get a MAC address
    question: What is the basic info for one MAC address?
  - id: V1_MAC_Addresses-update
    intent: Update a MAC address
    question: Can I change the details of an existing MAC address?
  - id: V1_MAC_Addresses-destroy
    intent: Delete a MAC address
    question: How do I remove a MAC address from filtering?
  phrasing_ops: 6
  slug: dnsfilter-mac-addresses-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Metrics API from DNSFilter — 2 operation(s) for metrics.
  name: DNSFilter Metrics API
  phrasing_intents:
  - id: V1_Metrics-organization_usage
    intent: Get an organization's usage over a date range
    question: How many devices used DNSFilter for my organization last month?
  - id: V1_Metrics-organization_usage_detailed
    intent: Get detailed usage for an organization
    question: Can I see roaming client counts for my organization's usage?
  phrasing_ops: 2
  slug: dnsfilter-metrics-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Network LAN IPs API from DNSFilter — 2 operation(s) for network lan ips.
  name: DNSFilter Network LAN IPs API
  phrasing_intents:
  - id: V1_Network_LAN_IPs-index
    intent: List a network's LAN IPs
    question: Which LAN IP addresses are assigned to a network?
  - id: V1_Network_LAN_IPs-show
    intent: Get one LAN IP on a network
    question: What details are stored for a single LAN IP on a network?
  - id: V1_Network_LAN_IPs-update
    intent: Update a network LAN IP
    question: How do I change the settings of a LAN IP on a network?
  phrasing_ops: 3
  slug: dnsfilter-network-lan-ips-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Network Subnets API from DNSFilter — 3 operation(s) for network subnets.
  name: DNSFilter Network Subnets API
  phrasing_intents:
  - id: V1_Network_Subnets-all
    intent: List subnets across all networks
    question: Which subnets are configured across my organization's networks?
  - id: V1_Network_Subnets-index
    intent: List subnets of one network
    question: What subnets belong to a particular network?
  - id: V1_Network_Subnets-create
    intent: Add a subnet to a network
    question: How do I add a new subnet to a network?
  - id: V1_Network_Subnets-show
    intent: Get one subnet of a network
    question: What are the details of a single subnet on a network?
  - id: V1_Network_Subnets-update
    intent: Update a subnet on a network
    question: Can I change the settings of an existing network subnet?
  - id: V1_Network_Subnets-destroy
    intent: Delete a subnet from a network
    question: How do I remove a subnet from a network?
  phrasing_ops: 6
  slug: dnsfilter-network-subnets-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Networks API from DNSFilter — 15 operation(s) for networks.
  name: DNSFilter Networks API
  phrasing_intents:
  - id: V1_Networks-index
    intent: List my networks
    question: Which networks am I associated with?
  - id: V1_Networks-create
    intent: Create a network
    question: How do I add a new network to DNSFilter?
  - id: V1_Networks-all
    intent: List all my networks
    question: Can I see every network I have, regardless of status?
  - id: V1_Networks-counts
    intent: Count my networks by status
    question: How many of my networks are in each status?
  - id: V1_Networks-msp
    intent: List a suborganization's networks
    question: How do I list the networks of one suborganization?
  - id: V1_Networks-msp_all
    intent: List all networks of a suborganization
    question: Can I see every network under a suborganization, not just the protected ones?
  - id: V1_Networks-geo
    intent: Get network locations
    question: Which networks are in which countries?
  - id: V1_Networks-lookup
    intent: Find the network by IP
    question: Which network is an IP address assigned to?
  phrasing_ops: 20
  slug: dnsfilter-networks-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Networks CSV Exports API from DNSFilter — 2 operation(s) for networks csv exports.
  name: DNSFilter Networks CSV Exports API
  phrasing_intents:
  - id: V2_Networks_CSV_Exports-create
    intent: Request a CSV export of networks
    question: How do I export the network records as CSV?
  - id: V2_Networks_CSV_Exports-show
    intent: Get a network CSV export record
    question: Has my network CSV export finished?
  phrasing_ops: 2
  slug: dnsfilter-networks-csv-exports-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Organization Users API from DNSFilter — 3 operation(s) for organization users.
  name: DNSFilter Organization Users API
  phrasing_intents:
  - id: V1_Organization_Users-index
    intent: List users in an organization
    question: Who are the users in my DNSFilter organization?
  - id: V1_Organization_Users-create
    intent: Add a user to an organization
    question: How do I add an existing user to my organization by email?
  - id: V1_Organization_Users-show
    intent: Get a user's permissions in an organization
    question: What permissions does a specific user have in my organization?
  - id: V1_Organization_Users-update
    intent: Update a user's permissions in an organization
    question: How do I change a user's permissions in my organization?
  - id: V1_Organization_Users-destroy
    intent: Remove a user from an organization
    question: How do I remove a user from my organization without deleting their account?
  - id: V1_Organization_Users-resend_invite
    intent: Resend a user's organization invite
    question: How do I resend the invite to a user who never accepted it?
  phrasing_ops: 6
  slug: dnsfilter-organization-users-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Organizations API from DNSFilter — 7 operation(s) for organizations.
  name: DNSFilter Organizations API
  phrasing_intents:
  - id: V1_Organizations-index
    intent: List my organizations
    question: Which organizations are associated with my account?
  - id: V1_Organizations-create
    intent: Create an organization
    question: How do I create a new organization for my customers?
  - id: V1_Organizations-all
    intent: List all organizations
    question: Can I get basic info for every organization in my account?
  - id: V1_Organizations-show
    intent: Get an organization's basic info
    question: What basic details are stored for one organization?
  - id: V1_Organizations-update
    intent: Update an organization
    question: How do I change an existing organization's details?
  - id: V1_Organizations-destroy
    intent: Delete an MSP customer
    question: How do I delete an MSP customer organization?
  - id: V1_Organizations-settings
    intent: Get organization settings
    question: What settings are configured for my organizations?
  - id: V1_Organizations-bulk_update
    intent: Bulk update several organizations
    question: How do I update settings across many organizations at once?
  phrasing_ops: 10
  slug: dnsfilter-organizations-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Policies API from DNSFilter — 16 operation(s) for policies.
  name: DNSFilter Policies API
  phrasing_intents:
  - id: V1_Policies-index
    intent: List policies for an organization
    question: Which DNSFilter policies are defined for my organization?
  - id: V1_Policies-create
    intent: Create a policy
    question: How do I create a new DNSFilter policy?
  - id: V1_Policies-all
    intent: List every policy
    question: Can I get the full list of all policies across every organization?
  - id: V1_Policies-show
    intent: Get a policy's basic info
    question: What basic information does a single policy hold?
  - id: V1_Policies-update
    intent: Update a policy
    question: How do I change the settings of an existing policy?
  - id: V1_Policies-destroy
    intent: Delete a policy
    question: How do I delete a policy?
  - id: V1_Policies-application
    intent: Get policies for an application
    question: Which policies apply to a given application?
  - id: V1_Policies-application_update
    intent: Allow and block policies on an application
    question: How do I allow certain policies on an application?
  phrasing_ops: 20
  slug: dnsfilter-policies-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Policies Bulk Actions API from DNSFilter — 4 operation(s) for policies bulk actions.
  name: DNSFilter Policies Bulk Actions API
  phrasing_intents:
  - id: V1_Policies_Bulk_Actions-add_allowlist_domains
    intent: Bulk add domains to allow lists
    question: How do I allowlist many domains across several policies at once?
  - id: V1_Policies_Bulk_Actions-remove_allowlist_domains
    intent: Bulk remove domains from allow lists
    question: Can I unallowlist several domains across multiple policies in one call?
  - id: V1_Policies_Bulk_Actions-add_blocklist_domains
    intent: Bulk add domains to block lists
    question: How do I blocklist many domains across several policies in one request?
  - id: V1_Policies_Bulk_Actions-remove_blocklist_domains
    intent: Bulk remove domains from block lists
    question: Can I unblocklist several domains across multiple policies at once?
  phrasing_ops: 4
  slug: dnsfilter-policies-bulk-actions-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Policy IPs API from DNSFilter — 2 operation(s) for policy ips.
  name: DNSFilter Policy IPs API
  phrasing_intents:
  - id: V1_Policy_IPs-index
    intent: List policy IPs
    question: Which IP addresses are in my policy IPs list?
  - id: V1_Policy_IPs-show
    intent: Get a policy IP
    question: How do I look up one policy IP by ID?
  phrasing_ops: 2
  slug: dnsfilter-policy-ips-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The PSA Integrations API from DNSFilter — 1 operation(s) for psa integrations.
  name: DNSFilter PSA Integrations API
  phrasing_intents:
  - id: V1_PSA_Integrations-redirect_link
    intent: Get a link to start a PSA integration
    question: How do I get a link for a partner service provider integration?
  phrasing_ops: 1
  slug: dnsfilter-psa-integrations-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Scheduled Policies API from DNSFilter — 3 operation(s) for scheduled policies.
  name: DNSFilter Scheduled Policies API
  phrasing_intents:
  - id: V1_Scheduled_Policies-index
    intent: List my scheduled policies
    question: Which scheduled policies are set up for my user?
  - id: V1_Scheduled_Policies-create
    intent: Create a scheduled policy
    question: How do I create a scheduled policy that blocks sites at certain times?
  - id: V1_Scheduled_Policies-all
    intent: List every scheduled policy
    question: Can I get all scheduled policies across every organization?
  - id: V1_Scheduled_Policies-show
    intent: Get a scheduled policy
    question: What block times are set in a particular scheduled policy?
  - id: V1_Scheduled_Policies-update
    intent: Update a scheduled policy
    question: Can I change the block times in a scheduled policy?
  - id: V1_Scheduled_Policies-destroy
    intent: Delete a scheduled policy
    question: How do I remove a scheduled policy?
  phrasing_ops: 6
  slug: dnsfilter-scheduled-policies-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Scheduled Report Previews API from DNSFilter — 2 operation(s) for scheduled report previews.
  name: DNSFilter Scheduled Report Previews API
  phrasing_intents:
  - id: V1_Scheduled_Report_Previews-show
    intent: Preview a scheduled report
    question: Can I see a preview of a scheduled report before it runs?
  - id: V1_Scheduled_Report_Previews-create
    intent: Preview a scheduled report
    question: How do I trigger a preview of a scheduled report?
  phrasing_ops: 2
  slug: dnsfilter-scheduled-report-previews-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Scheduled Reports API from DNSFilter — 2 operation(s) for scheduled reports.
  name: DNSFilter Scheduled Reports API
  phrasing_intents:
  - id: V1_Scheduled_Reports-index
    intent: List scheduled reports
    question: Which scheduled reports are set up for my organization?
  - id: V1_Scheduled_Reports-create
    intent: Create a scheduled report
    question: How do I schedule a report to run automatically?
  - id: V1_Scheduled_Reports-show
    intent: Get a scheduled report
    question: What are the settings of one scheduled report?
  - id: V1_Scheduled_Reports-update
    intent: Update a scheduled report
    question: Can I change the schedule of an existing report?
  - id: V1_Scheduled_Reports-destroy
    intent: Delete a scheduled report
    question: How do I stop a scheduled report from running?
  phrasing_ops: 5
  slug: dnsfilter-scheduled-reports-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Traffic Reports API from DNSFilter — 53 operation(s) for traffic reports.
  name: DNSFilter Traffic Reports API
  phrasing_intents:
  - id: V1_Traffic_Reports-total_requests
    intent: Total requests for sites over time
    question: How many requests did my organization make to blocked sites over a period?
  - id: V1_Traffic_Reports-total_requests_geo
    intent: Total requests for heatmap
    question: How many requests did each organization make in a period, for the heatmap?
  - id: V1_Traffic_Reports-total_requests_organizations
    intent: Total requests per organization
    question: How many requests did each organization make over a period?
  - id: V1_Traffic_Reports-total_requests_agents
    intent: Total requests per roaming client
    question: How many requests did each roaming client make over a period?
  - id: V1_Traffic_Reports-total_requests_users
    intent: Total requests per user
    question: How many requests did each user make over a period?
  - id: V1_Traffic_Reports-total_requests_collections
    intent: Total requests per collection
    question: How many requests did each collection get over a period?
  - id: V1_Traffic_Reports-total_threats
    intent: Total threats for sites over time
    question: How many threats did my organization face over a period?
  - id: V1_Traffic_Reports-total_threats_organizations
    intent: Total threats per organization
    question: How many threats did each organization face over a period?
  phrasing_ops: 53
  slug: dnsfilter-traffic-reports-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Trials API from DNSFilter — 1 operation(s) for trials.
  name: DNSFilter Trials API
  phrasing_intents:
  - id: V1_Trials-create
    intent: Start a trial for an organization
    question: How do I start a free trial for a new organization?
  phrasing_ops: 1
  slug: dnsfilter-trials-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agent Bulk Deletes API from DNSFilter — 3 operation(s) for user agent bulk deletes.
  name: DNSFilter User Agent Bulk Deletes API
  phrasing_intents:
  - id: V1_User_Agent_Bulk_Deletes-create
    intent: Bulk delete user agents
    question: How do I uninstall many user agents in one bulk delete?
  - id: V1_User_Agent_Bulk_Deletes-show
    intent: Get a bulk delete request
    question: Has my bulk delete of user agents finished?
  - id: V1_User_Agent_Bulk_Deletes-counts
    intent: Count user agents to bulk delete
    question: How many user agents would a bulk delete affect?
  phrasing_ops: 3
  slug: dnsfilter-user-agent-bulk-deletes-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agent Bulk Updates API from DNSFilter — 4 operation(s) for user agent bulk updates.
  name: DNSFilter User Agent Bulk Updates API
  phrasing_intents:
  - id: V1_User_Agent_Bulk_Updates-create
    intent: Bulk update user agents
    question: How do I push a policy change to many user agents at once?
  - id: V1_User_Agent_Bulk_Updates-show
    intent: Get a bulk update
    question: What changes does a particular bulk update apply?
  - id: V1_User_Agent_Bulk_Updates-has_mixed
    intent: Check if bulk update targets are mixed
    question: Are the user agents in my bulk update mixed between active and disabled?
  - id: V1_User_Agent_Bulk_Updates-counts
    intent: Count user agents for a bulk update
    question: How many user agents would a bulk update affect?
  phrasing_ops: 4
  slug: dnsfilter-user-agent-bulk-updates-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agent Cleanups API from DNSFilter — 2 operation(s) for user agent cleanups.
  name: DNSFilter User Agent Cleanups API
  phrasing_intents:
  - id: V1_User_Agent_Cleanups-create
    intent: Track bulk deletion of user agents
    question: How do I schedule a bulk cleanup of user agents that have been inactive for a set number of days?
  - id: V1_User_Agent_Cleanups-show
    intent: Get a user agent cleanup
    question: What organizations and inactivity threshold does a user agent cleanup track?
  - id: V1_User_Agent_Cleanups-update
    intent: Start or change a user agent cleanup
    question: How do I start a user agent cleanup that is already set up?
  phrasing_ops: 3
  slug: dnsfilter-user-agent-cleanups-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agent CSV Exports API from DNSFilter — 2 operation(s) for user agent csv exports.
  name: DNSFilter User Agent CSV Exports API
  phrasing_intents:
  - id: V1_User_Agent_CSV_Exports-create
    intent: Export user agent lists to CSV
    question: How do I export user agent data for a set of networks?
  - id: V1_User_Agent_CSV_Exports-show
    intent: Get a user agent CSV export
    question: Has my user agent CSV export finished?
  phrasing_ops: 2
  slug: dnsfilter-user-agent-csv-exports-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agent Releases API from DNSFilter — 2 operation(s) for user agent releases.
  name: DNSFilter User Agent Releases API
  phrasing_intents:
  - id: V1_User_Agent_Releases-index
    intent: List latest user agent releases
    question: What is the latest version of the DNSFilter user agent for each agent type and architecture?
  - id: V1_User_Agent_Releases-relay
    intent: List latest relay releases
    question: Which relay release is latest for each architecture and release channel?
  phrasing_ops: 2
  slug: dnsfilter-user-agent-releases-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User Agents API from DNSFilter — 9 operation(s) for user agents.
  name: DNSFilter User Agents API
  phrasing_intents:
  - id: V1_User_Agents-index
    intent: List user agents
    question: Which devices are online and protected versus unprotected?
  - id: V1_User_Agents-all
    intent: List all user agents
    question: Can I get every agent record in one list?
  - id: V1_User_Agents-counts
    intent: Count user agents by status
    question: How many agents are active versus disabled?
  - id: V1_User_Agents-show
    intent: Show a user agent
    question: What version and state is a specific agent?
  - id: V1_User_Agents-update
    intent: Update a user agent
    question: Can I change an agent's settings?
  - id: V1_User_Agents-destroy
    intent: Uninstall a user agent
    question: Can I uninstall an agent and clear its registry?
  - id: V1_User_Agents-tags
    intent: List tags used by agents
    question: Which tags are used across my agents?
  - id: V1_User_Agents-dequeue_uninstall
    intent: Remove an agent from the uninstall queue
    question: Can I pull an agent out of the uninstall queue?
  phrasing_ops: 11
  slug: dnsfilter-user-agents-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The User (Current) API from DNSFilter — 1 operation(s) for user (current).
  name: DNSFilter User (Current) API
  phrasing_intents:
  - id: V1_User_(Current)-show
    intent: Get the current user
    question: Who am I logged in as?
  - id: V1_User_(Current)-update
    intent: Update the current user
    question: Can I change my own user settings?
  phrasing_ops: 2
  slug: dnsfilter-user-current-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: Manage UI settings for the current user related to Organizations
  name: DNSFilter User Organization UI Settings API
  phrasing_intents:
  - id: V2_User_Organization_UI_Settings-suppress_license_warning
    intent: Suppress the license warning
    question: How do I clear the license warning for my organization?
  phrasing_ops: 1
  slug: dnsfilter-user-organization-ui-settings-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: Manage UI settings for the current user.
  name: DNSFilter User UI Settings API
  phrasing_intents:
  - id: V2_User_UI_Settings-show
    intent: Get my UI settings
    question: What UI theme and license warning settings do I currently have?
  - id: V2_User_UI_Settings-update
    intent: Update my UI settings
    question: How do I switch my UI theme to dark mode?
  phrasing_ops: 2
  slug: dnsfilter-user-ui-settings-api
- baseURL: https://api.dnsfilter.com
  baseurl_source: declared
  description: The Users API from DNSFilter — 4 operation(s) for users.
  name: DNSFilter Users API
  phrasing_intents:
  - id: V1_Users-index
    intent: List users
    question: Which users exist in my DNSFilter account?
  - id: V1_Users-all
    intent: Export all users
    question: Can I export every user in my account at once?
  - id: V1_Users-show
    intent: Get a user
    question: What basic info is stored for one user?
  - id: V1_Users-change_password
    intent: Change my own password
    question: How do I reset the password for the user I am logged in as?
  phrasing_ops: 4
  slug: dnsfilter-users-api
artifact_total: 100
collections:
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes API
  slug: open-dnsfilter-agent-local-user-bulk-deletes-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Agent Local Users API
  slug: open-dnsfilter-agent-local-users-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Agent Local Users CSV Export API
  slug: open-dnsfilter-agent-local-users-csv-export-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Api Keys API
  slug: open-dnsfilter-api-keys-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Application Categories API
  slug: open-dnsfilter-application-categories-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Applications API
  slug: open-dnsfilter-applications-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Billings API
  slug: open-dnsfilter-billings-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Block Pages API
  slug: open-dnsfilter-block-pages-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Categories API
  slug: open-dnsfilter-categories-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Collection Users API
  slug: open-dnsfilter-collection-users-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Cybersight CSV Exports API
  slug: open-dnsfilter-cybersight-csv-exports-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Dictionary Lookups API
  slug: open-dnsfilter-dictionary-lookups-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Distributors API
  slug: open-dnsfilter-distributors-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Domain Notes API
  slug: open-dnsfilter-domain-notes-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Domains API
  slug: open-dnsfilter-domains-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Enterprise Connections API
  slug: open-dnsfilter-enterprise-connections-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Invoices API
  slug: open-dnsfilter-invoices-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes IP Addresses API
  slug: open-dnsfilter-ip-addresses-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes MAC Addresses API
  slug: open-dnsfilter-mac-addresses-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Metrics API
  slug: open-dnsfilter-metrics-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Network LAN IPs API
  slug: open-dnsfilter-network-lan-ips-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Network Subnets API
  slug: open-dnsfilter-network-subnets-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Networks API
  slug: open-dnsfilter-networks-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Networks CSV Exports API
  slug: open-dnsfilter-networks-csv-exports-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Organization Users API
  slug: open-dnsfilter-organization-users-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Organizations API
  slug: open-dnsfilter-organizations-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Policies API
  slug: open-dnsfilter-policies-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Policies Bulk Actions API
  slug: open-dnsfilter-policies-bulk-actions-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Policy IPs API
  slug: open-dnsfilter-policy-ips-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes PSA Integrations API
  slug: open-dnsfilter-psa-integrations-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Scheduled Policies API
  slug: open-dnsfilter-scheduled-policies-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Scheduled Reports API
  slug: open-dnsfilter-scheduled-reports-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Traffic Reports API
  slug: open-dnsfilter-traffic-reports-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Trials API
  slug: open-dnsfilter-trials-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agent Bulk Deletes API
  slug: open-dnsfilter-user-agent-bulk-deletes-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agent Bulk Updates API
  slug: open-dnsfilter-user-agent-bulk-updates-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agent Cleanups API
  slug: open-dnsfilter-user-agent-cleanups-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agent CSV Exports API
  slug: open-dnsfilter-user-agent-csv-exports-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agent Releases API
  slug: open-dnsfilter-user-agent-releases-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Agents API
  slug: open-dnsfilter-user-agents-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User (Current) API
  slug: open-dnsfilter-user-current-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User Organization UI Settings API
  slug: open-dnsfilter-user-organization-ui-settings-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes User UI Settings API
  slug: open-dnsfilter-user-ui-settings-api
- collection_type: open
  name: DNSFilter Agent Local User Bulk Deletes Users API
  slug: open-dnsfilter-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dnsfilter.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dnsfilter.com/blog/rss.xml
- group: operate
  href: https://artifacts.apis.io/dnsfilter/rate-limits/dnsfilter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dnsfilter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dnsfilter/plans/dnsfilter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dnsfilter-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dnsfilter/capabilities/dnsfilter-capability-edges.yml
  title: DNSFilter Business Capability Map
  type: CapabilityMap
  url: capabilities/dnsfilter-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dnsfilter/agentic-access/dnsfilter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dnsfilter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dnsfilter/authentication/dnsfilter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dnsfilter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dnsfilter/security/dnsfilter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dnsfilter-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/dnsfilter/openapi/_original/dnsfilter-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/dnsfilter-openapi-original.json
- group: build
  href: https://artifacts.apis.io/dnsfilter/packages/dnsfilter-packages.yml
  title: ''
  type: Packages
  url: packages/dnsfilter-packages.yml
- group: agent
  href: https://artifacts.apis.io/dnsfilter/mcp/dnsfilter-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dnsfilter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dnsfilter/llms/dnsfilter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dnsfilter-llms.txt
- group: other
  href: https://artifacts.apis.io/dnsfilter/overlays/dnsfilter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dnsfilter-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dnsfilter/conformance/dnsfilter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dnsfilter-conformance.yml
- group: design
  href: https://artifacts.apis.io/dnsfilter/errors/dnsfilter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dnsfilter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dnsfilter/lifecycle/dnsfilter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dnsfilter-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dnsfilter.com
- group: design
  href: https://artifacts.apis.io/dnsfilter/conventions/dnsfilter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dnsfilter-conventions.yml
- group: design
  href: https://artifacts.apis.io/dnsfilter/data-model/dnsfilter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dnsfilter-data-model.yml
- group: agent
  href: https://artifacts.apis.io/dnsfilter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.dnsfilter.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.dnsfilter.com
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.dnsfilter.com
- group: operate
  title: ''
  type: Support
  url: https://dnsfilter.com/contact
- group: company
  title: ''
  type: Blog
  url: https://dnsfilter.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dnsfilter
- group: operate
  title: ''
  type: Roadmap
  url: https://dnsfilter.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://dnsfilter.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dnsfilter.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.dnsfilter.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dnsfilter.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dnsfilter.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://dnsfilter.com/
- group: commercial
  href: https://artifacts.apis.io/dnsfilter/terms/dnsfilter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dnsfilter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dnsfilter/privacy/dnsfilter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dnsfilter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dnsfilter/eligibility/dnsfilter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dnsfilter-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dnsfilter/data-license/dnsfilter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dnsfilter-data-license.yml
created: '2026-07-17'
description: DNSFilter is an AI-powered DNS security and content-filtering platform that protects organizations from cyber threats and unwanted content at the DNS layer. Its machine-learning engine blocks malicious domains — phishing, malware, ransomware, and botnet command-and-control — often before they appear in third-party threat feeds, and enforces content policies across 40+ categories with application-level (AppAware) controls, roaming clients for off-network devices, and user-behavior analytics (CyberSight). DNSFilter serves SMBs, enterprises, MSPs, schools, healthcare, and government over a dual Anycast network with DNSSEC validation. The DNSFilter management REST API (api.dnsfilter.com) programmatically manages organizations, networks/sites, filtering policies, block pages, applications, categories, API keys, and traffic/threat reporting — authenticated with an API key in the Authorization header.
finops:
- has_sources: true
  method: derived
  name: DNSFilter Finops
  primary_unit: license (annual)
  service_category: ''
  slug: dnsfilter-finops
  template: false
image: https://www.dnsfilter.com/hubfs/dnsfilterfeaturedimages1.webp
layout: provider
modified: '2026-10-06'
name: DNSFilter
nav: Providers
network: true
overview: 'DNSFilter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Agent Local User Bulk Deletes API, Agent Local Users API, Agent Local Users CSV Export API, and 42 more. Tagged areas include Company, DNS, Security, Content Filtering, and Threat Protection.


  The DNSFilter catalog on APIs.io includes 1 Spectral governance ruleset.


  DNSFilter''s developer surface includes engineering blog, authentication, documentation, API reference, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: DNSFilter Plans Pricing
  plan_count: 7
  slug: dnsfilter-plans-pricing
- name: DNSFilter Price Estimates
  plan_count: 0
  slug: dnsfilter-price-estimates
random_paper: 11
rate_limits:
- limit_count: 1
  name: DNSFilter Rate Limits
  slug: dnsfilter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: DNSFilter API Rules
  rule_count: 62
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 17
  slug: dnsfilter-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.52
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dnsfilter/dnsfilter-2026-07-25T212151.png
security:
- kind: authentication
  name: DNSFilter Authentication
  slug: dnsfilter-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DNSFilter Domain Security
  slug: dnsfilter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create a filtering policy and assign it to a network
  slug: dnsfilter-create-policy-and-assign-network
  url: https://artifacts.apis.io/dnsfilter/skills/dnsfilter-create-policy-and-assign-network.md
- name: Manage DNSFilter API keys
  slug: dnsfilter-manage-api-keys
  url: https://artifacts.apis.io/dnsfilter/skills/dnsfilter-manage-api-keys.md
- name: Pull DNSFilter traffic and threat reports
  slug: dnsfilter-pull-traffic-and-threat-reports
  url: https://artifacts.apis.io/dnsfilter/skills/dnsfilter-pull-traffic-and-threat-reports.md
slug: dnsfilter
tags:
- Company
- DNS
- Security
- Content Filtering
- Threat Protection
- Cybersecurity
- Networking
- MSP
website: https://dnsfilter.com/
---
