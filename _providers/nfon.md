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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 225
  human_in_the_loop: 7
  name: Nfon Agentic Access
  operation_count: 496
  slug: nfon-agentic-access
  summary_line: 496 operations · 225 acting · 7 human-in-the-loop
api_count: 3
apis:
- baseURL: https://portal-api.nfon.net:8090/api
  baseurl_source: declared
  description: Legacy PBX configuration API (Basic Auth / API key) for viewing and modifying PBX-related configuration. Being deprecated in favour of the PBX Configuration API; maintained only for critical fixes. Pu
  name: NFON Service Portal API (legacy)
  slug: nfon-service-portal-api-legacy
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Accounts API from Nfon — 4 operation(s) for accounts.
  name: Nfon Accounts API
  phrasing_intents:
  - id: get_2
    intent: Get a site in an account
    question: How do I look up one site within an account?
  - id: put
    intent: Update a site in an account
    question: How do I change the settings of a site in an account?
  - id: post
    intent: Create an account
    question: How do I create a new account?
  - id: get
    intent: Get an account
    question: How do I look up an account by its Salesforce ID?
  - id: get_1
    intent: List sites in an account
    question: Which sites belong to an account?
  - id: post_1
    intent: Create sites under an account
    question: How do I allocate PBX sites to a salesforce account?
  phrasing_ops: 6
  slug: nfon-accounts-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The address API from Nfon — 1 operation(s) for address.
  name: Nfon Address API
  phrasing_intents:
  - id: lookupAddressOnkz
    intent: Find the German area code for an address
    question: What ONKZ does a German address have?
  phrasing_ops: 1
  slug: nfon-address-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Everything about authentication
  name: Nfon Authentication API
  phrasing_intents:
  - id: createToken
    intent: Log in with username and password
    question: How do I get an access token using my username and password?
  - id: refreshAccessToken
    intent: Refresh the authentication token
    question: How do I get a fresh access token after mine expired?
  - id: publicKeyWellKnown
    intent: Get the public keys for JWT validation
    question: Where do I get the public keys to verify JWT signatures?
  phrasing_ops: 3
  slug: nfon-authentication-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Blacklist profile management
  name: Nfon Blacklist Profiles API
  phrasing_intents:
  - id: get_208
    intent: Get a PBX blacklist profile
    question: What does a specific PBX blacklist profile contain?
  phrasing_ops: 1
  slug: nfon-blacklist-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: CLIP screened prefix management for SIPTrunk customers
  name: Nfon Clip Screened Prefixes API
  phrasing_intents:
  - id: createClipScreenedPrefix
    intent: Add a CLIP screened prefix
    question: How do I screen incoming caller ID for a tenant?
  - id: deleteClipScreenedPrefix
    intent: Remove a CLIP screened prefix
    question: How do I stop screening a caller ID prefix for a tenant?
  phrasing_ops: 2
  slug: nfon-clip-screened-prefixes-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Contract Types API from Nfon — 2 operation(s) for contract types.
  name: Nfon Contract Types API
  phrasing_intents:
  - id: get_3
    intent: List PBX contract types
    question: Which contract types can I use for PBX configuration?
  - id: get_4
    intent: Get a PBX contract type
    question: What does a specific contract type include?
  phrasing_ops: 2
  slug: nfon-contract-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Announcements API from Nfon — 2 operation(s) for customer announcements.
  name: Nfon Customer Announcements API
  phrasing_intents:
  - id: simplePut
    intent: Update an announcement
    question: How do I change the text of an announcement?
  - id: delete
    intent: Delete an announcement
    question: How do I remove an announcement?
  - id: getContent
    intent: Get an announcement
    question: How do I read the text of an announcement?
  - id: get_19
    intent: List announcements for a tenant
    question: What announcements are configured for a tenant?
  - id: post_2
    intent: Create an announcement
    question: How do I add a new announcement with text?
  phrasing_ops: 5
  slug: nfon-customer-announcements-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Conference API from Nfon — 4 operation(s) for customer conference.
  name: Nfon Customer Conference API
  phrasing_intents:
  - id: get_27
    intent: List conference services for a tenant
    question: Which conference services are configured for a tenant?
  - id: post_3
    intent: Add conference services to a tenant
    question: How do I add a conference service number to a tenant?
  - id: put_5
    intent: Update a conference service number
    question: How do I change an existing conference service number?
  - id: delete_1
    intent: Delete a conference service number
    question: How do I remove a conference service number?
  - id: get_28
    intent: Get a conference service number
    question: What are the details of one conference service number?
  - id: delete_2
    intent: Unassign an inbound trunk number from a conference service
    question: How do I unassign a DID from a conference service?
  - id: get_30
    intent: Get an inbound trunk number on a conference service
    question: Which inbound trunk number is assigned to a conference service?
  - id: get_29
    intent: List inbound trunk numbers on a conference service
    question: Which inbound trunk numbers are assigned to a conference service?
  phrasing_ops: 9
  slug: nfon-customer-conference-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Contracts API from Nfon — 2 operation(s) for customer contracts.
  name: Nfon Customer Contracts API
  phrasing_intents:
  - id: get_31
    intent: List a tenant's contracts
    question: What contracts are held by a customer?
  - id: post_5
    intent: Create a contract for a tenant
    question: How do I add a new contract to a customer's account?
  - id: put_6
    intent: Update a tenant contract
    question: How do I change an existing contract held by a customer?
  - id: delete_3
    intent: Delete a tenant contract
    question: How do I remove a contract from a customer's account?
  - id: get_32
    intent: Get a tenant contract
    question: What does one contract held by a customer contain?
  phrasing_ops: 5
  slug: nfon-customer-contracts-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Device Types API from Nfon — 4 operation(s) for customer device types.
  name: Nfon Customer Device Types API
  phrasing_intents:
  - id: get_45
    intent: List device types for a tenant
    question: Which device types are available for my tenant?
  - id: get_48
    intent: Get a device type
    question: What are the settings of one device type?
  - id: get_49
    intent: List firmware releases for a device type
    question: Which firmware versions exist for a device type?
  - id: get_50
    intent: Get a firmware release for a device type
    question: What does a specific firmware release for a device type contain?
  phrasing_ops: 4
  slug: nfon-customer-device-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Devices API from Nfon — 20 operation(s) for customer devices.
  name: Nfon Customer Devices API
  phrasing_intents:
  - id: get_40
    intent: List license keys for a device base
    question: Which license keys are assigned to a device base?
  - id: post_11
    intent: Add license keys to a device base
    question: How do I assign new license keys to a base device?
  - id: put_16
    intent: Update a device
    question: How do I change a device's configuration?
  - id: delete_12
    intent: Delete a device
    question: How do I remove a device from a tenant?
  - id: get_47
    intent: Get a device
    question: What is configured on a device?
  - id: put_13
    intent: Update a device's site options
    question: How do I change a device's site options?
  - id: delete_8
    intent: Delete a device's site options
    question: How do I clear the site options on a device?
  - id: get_44
    intent: Get a device's site options
    question: What site options are set on a device?
  phrasing_ops: 35
  slug: nfon-customer-devices-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer DIDs API from Nfon — 4 operation(s) for customer dids.
  name: Nfon Customer DIDs API
  phrasing_intents:
  - id: get_52
    intent: List a tenant's DID numbers
    question: Which DID numbers are assigned to my tenant?
  - id: get_53
    intent: Get one DID number
    question: What is the configuration of a specific DID number?
  - id: get_54
    intent: Get a DID's destination
    question: Where is a particular DID number routed to?
  - id: put_14
    intent: Set a DID's destination
    question: How do I route incoming calls on a DID number?
  - id: get_51
    intent: List available DID destinations
    question: Which destinations can I route a DID number to?
  phrasing_ops: 5
  slug: nfon-customer-dids-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Extensions API from Nfon — 38 operation(s) for customer extensions.
  name: Nfon Customer Extensions API
  phrasing_intents:
  - id: get_66
    intent: List an extension's call forwarding settings
    question: How do I see the global call forwarding settings for each extension?
  - id: post_15
    intent: Link phone extensions to a tenant
    question: How do I add a new phone extension to a tenant?
  - id: get_64
    intent: List internal outgoing numbers for an extension
    question: Which internal numbers can an extension dial out to?
  - id: get_78
    intent: List an extension's call forwards
    question: Where is an extension's call forwarding set up?
  - id: put_24
    intent: Set an extension's call forwards
    question: How do I change where an extension forwards calls?
  - id: get_70
    intent: Get an extension's global call forwarding settings
    question: What global call forwarding does an extension use?
  - id: put_18
    intent: Set an extension's global call forwarding settings
    question: How do I change an extension's global call forwarding?
  - id: get_71
    intent: Get one global call forward by type
    question: Can I look up just one type of global call forward on an extension?
  phrasing_ops: 67
  slug: nfon-customer-extensions-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Frontdesk API from Nfon — 6 operation(s) for customer frontdesk.
  name: Nfon Customer Frontdesk API
  phrasing_intents:
  - id: updateTargetByTargetId
    intent: Update a front desk target
    question: Can I change the links or data on an existing front desk target?
  - id: deleteTarget
    intent: Delete a front desk target
    question: How do I remove a front desk target?
  - id: getTargetByTargetId
    intent: Get a front desk target
    question: How do I look up one front desk target by its service number?
  - id: get_99
    intent: List inbound trunk numbers for a front desk service
    question: Which inbound trunk numbers are assigned to a front desk service?
  - id: post_28
    intent: Add an inbound trunk number to a front desk service
    question: How do I add a new inbound trunk number to a front desk service?
  - id: getAllTargets
    intent: List all front desk targets for a service
    question: What front desk targets exist on a front desk service?
  - id: createFrontdeskTarget
    intent: Create a front desk target
    question: How do I add a new front desk target to a service?
  - id: put_31
    intent: Update a front desk service
    question: Can I change the links or data on a front desk service?
  phrasing_ops: 14
  slug: nfon-customer-frontdesk-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Groups API from Nfon — 8 operation(s) for customer groups.
  name: Nfon Customer Groups API
  phrasing_intents:
  - id: get_176
    intent: Get available destinations for an answering group
    question: Which targets can an answering group ring before timeout?
  - id: get_105
    intent: List members of a group service
    question: Who is on a particular group service?
  - id: post_31
    intent: Add members to a group service
    question: How do I add extensions to a group service?
  - id: list
    intent: List inbound trunk numbers for a group service
    question: Which DID numbers are routed to a group service?
  - id: post_30
    intent: Add inbound trunk numbers to a group service
    question: How do I route new DID numbers to a group service?
  - id: put_32
    intent: Update a group service
    question: How do I change the settings of a group service?
  - id: delete_28
    intent: Delete a group service
    question: How do I remove a group service?
  - id: get_102
    intent: Get a group service
    question: What are the settings of a group service?
  phrasing_ops: 17
  slug: nfon-customer-groups-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer IP Whitelist API from Nfon — 2 operation(s) for customer ip whitelist.
  name: Nfon Customer IP Whitelist API
  phrasing_intents:
  - id: get_110
    intent: List a tenant's IP whitelist
    question: Which IP addresses are allowed for a tenant's PBX?
  - id: post_34
    intent: Add IPs to a tenant's IP whitelist
    question: How do I allow a new IP address on a tenant's PBX?
  - id: delete_33
    intent: Remove an IP whitelist entry
    question: How do I block an IP address on a tenant's PBX?
  - id: get_111
    intent: Get one IP whitelist entry
    question: What does a single IP whitelist entry contain?
  phrasing_ops: 4
  slug: nfon-customer-ip-whitelist-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer IVR API from Nfon — 11 operation(s) for customer ivr.
  name: Nfon Customer IVR API
  phrasing_intents:
  - id: get_112
    intent: Get the 112 emergency announcement
    question: Which announcement plays when a caller dials 112 on my IVR?
  - id: get_113
    intent: Get IVR service settings
    question: What IVR service settings does my tenant have?
  - id: post_35
    intent: Create an IVR service
    question: How do I create a new IVR service for a tenant?
  - id: get_177
    intent: List IVR destinations on timeout
    question: Which destinations ring when an IVR times out?
  - id: get_120
    intent: List IVR service destinations
    question: What destinations can callers reach on my IVR service?
  - id: put_35
    intent: Update an IVR service
    question: How do I change the announcement on an existing IVR service?
  - id: delete_34
    intent: Delete an IVR service
    question: How do I remove an IVR service?
  - id: get_114
    intent: Get an IVR service
    question: What announcement and settings does a specific IVR service have?
  phrasing_ops: 21
  slug: nfon-customer-ivr-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Lync API from Nfon — 5 operation(s) for customer lync.
  name: Nfon Customer Lync API
  phrasing_intents:
  - id: get_122
    intent: Get a Lync gateway
    question: What is configured on a Lync gateway for my tenant?
  - id: put_37
    intent: Update a Lync gateway
    question: How do I change the settings of a Lync gateway?
  - id: get_123
    intent: List Lync sites
    question: Which Lync sites exist in my tenant?
  - id: post_39
    intent: Create a Lync site
    question: How do I add a new Lync site to my tenant?
  - id: put_38
    intent: Update a Lync site
    question: How do I rename or reconfigure a Lync site?
  - id: delete_37
    intent: Delete a Lync site
    question: How do I remove a Lync site from my tenant?
  - id: get_124
    intent: Get a Lync site
    question: What settings does one Lync site have?
  - id: getUsages
    intent: See what uses a Lync site
    question: Which other resources depend on a Lync site?
  phrasing_ops: 10
  slug: nfon-customer-lync-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Phone Books API from Nfon — 5 operation(s) for customer phone books.
  name: Nfon Customer Phone Books API
  phrasing_intents:
  - id: put_40
    intent: Replace a tenant phone book
    question: How do I overwrite a tenant's phone book?
  - id: delete_39
    intent: Delete a tenant phone book
    question: Can I delete a tenant's phone book?
  - id: get_129
    intent: Get a tenant phone book
    question: What does a tenant's phone book contain?
  - id: post_41
    intent: Add phone book entries to a tenant
    question: How do I add several phone book entries for an extension in a tenant?
  - id: delete_40
    intent: Revoke all visibility of a phone book
    question: Can I revoke every extension's visibility of a phone book?
  - id: get_131
    intent: List a phone book's visibilities
    question: Which extensions can see a tenant phone book?
  - id: get_130
    intent: List extensions that can see a phone book
    question: Which extensions have visibility of a tenant phone book?
  - id: delete_41
    intent: Revoke one extension's visibility of a phone book
    question: Can I stop one extension from seeing a tenant phone book?
  phrasing_ops: 12
  slug: nfon-customer-phone-books-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Queues API from Nfon — 12 operation(s) for customer queues.
  name: Nfon Customer Queues API
  phrasing_intents:
  - id: get_146
    intent: List destinations for rejected calls in queues
    question: Which destinations can a queue reject to?
  - id: get_142
    intent: List general announcements for queues
    question: What general announcements are available for a tenant's queue service?
  - id: get_143
    intent: List music on hold announcements for queues
    question: Which music on hold messages can a queue play?
  - id: get_150
    intent: List members of a queue service
    question: Who are the agents on a queue service?
  - id: post_46
    intent: Add members to a queue service
    question: How do I add extensions to a queue service?
  - id: put_45
    intent: Update a member of a queue service
    question: How do I change an existing queue member?
  - id: delete_46
    intent: Remove a member from a queue service
    question: How do I take an extension off a queue?
  - id: get_151
    intent: Get a member of a queue service
    question: Is a particular extension a member of a queue?
  phrasing_ops: 23
  slug: nfon-customer-queues-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Routers API from Nfon — 2 operation(s) for customer routers.
  name: Nfon Customer Routers API
  phrasing_intents:
  - id: get_156
    intent: List PBX routers for a tenant
    question: Which PBX routers are configured for a tenant?
  - id: post_48
    intent: Create a PBX router for a tenant
    question: How do I add a new PBX router to a tenant?
  - id: put_47
    intent: Update a PBX router
    question: How do I change the settings of an existing PBX router?
  - id: delete_48
    intent: Delete a PBX router
    question: How do I remove a PBX router from a tenant?
  - id: get_157
    intent: Get a PBX router
    question: What are the details of one PBX router?
  phrasing_ops: 5
  slug: nfon-customer-routers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Sites API from Nfon — 3 operation(s) for customer sites.
  name: Nfon Customer Sites API
  phrasing_intents:
  - id: get_158
    intent: List sites for a tenant
    question: Which sites are configured for a tenant?
  - id: get_159
    intent: Get one site
    question: What are the details of a single site?
  - id: get_160
    intent: Get a site's options
    question: What options are configured for a site?
  - id: put_48
    intent: Update a site's options
    question: How do I change the options on a site?
  phrasing_ops: 4
  slug: nfon-customer-sites-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Skills API from Nfon — 12 operation(s) for customer skills.
  name: Nfon Customer Skills API
  phrasing_intents:
  - id: get_138
    intent: List skill service targets for a tenant
    question: Which skill services can I use as call targets in a tenant?
  - id: post_44
    intent: Create skill service targets in a tenant
    question: How do I add a skill service as a call target in a tenant?
  - id: delete_45
    intent: Remove an inbound trunk number from a skill service
    question: How do I take a trunk number off a skill service?
  - id: get_141
    intent: Get one inbound trunk number on a skill service
    question: What trunk number is assigned to a specific DID on a skill service?
  - id: put_46
    intent: Update a member of a skill service
    question: How do I change the settings of one skill service member?
  - id: delete_47
    intent: Remove a member from a skill service
    question: How do I take an extension off a skill service?
  - id: get_153
    intent: Get a member of a skill service
    question: Which extension is a member of a skill service?
  - id: get_147
    intent: List destinations when a skill service rejects calls
    question: Where do calls go when a skill service rejects them?
  phrasing_ops: 23
  slug: nfon-customer-skills-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Speed Dials API from Nfon — 2 operation(s) for customer speed dials.
  name: Nfon Customer Speed Dials API
  phrasing_intents:
  - id: get_162
    intent: List a tenant's speed dials
    question: What speed dials are set up for a tenant?
  - id: post_49
    intent: Add speed dials to a tenant
    question: How do I add several speed dials to a tenant at once?
  - id: put_49
    intent: Replace a speed dial entry
    question: Can I overwrite a single PBX speed dial entry?
  - id: delete_49
    intent: Delete a speed dial entry
    question: How do I remove one speed dial entry from a tenant?
  - id: get_163
    intent: Get one speed dial entry
    question: What number and name does a specific speed dial entry have?
  phrasing_ops: 5
  slug: nfon-customer-speed-dials-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Targets API from Nfon — 29 operation(s) for customer targets.
  name: Nfon Customer Targets API
  phrasing_intents:
  - id: get_95
    intent: Get inbound trunk numbers for a fax extension
    question: Which inbound trunk numbers are routed to a virtual fax extension?
  - id: post_26
    intent: Add inbound trunk numbers to a fax extension
    question: How do I route new inbound trunk numbers to a fax extension?
  - id: get_88
    intent: Get the routing prefix for a tenant
    question: What is the tenant-wide routing prefix?
  - id: post_23
    intent: Set the routing prefix for a tenant
    question: How do I change the tenant-wide routing prefix?
  - id: put_27
    intent: Set the routing prefix for one extension
    question: How do I override the tenant routing prefix for one extension?
  - id: delete_22
    intent: Remove the routing prefix override for an extension
    question: How do I stop overriding the tenant routing prefix for one extension?
  - id: get_89
    intent: Get the routing prefix for one extension
    question: What routing prefix does a specific extension use?
  - id: get_61
    intent: List devices on an extension's routing prefix
    question: Which devices are on an extension's routing prefix?
  phrasing_ops: 44
  slug: nfon-customer-targets-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Time Controls API from Nfon — 5 operation(s) for customer time controls.
  name: Nfon Customer Time Controls API
  phrasing_intents:
  - id: get_185
    intent: List time control services for a tenant
    question: Which time control services are configured for a tenant?
  - id: post_50
    intent: Create time control services for a tenant
    question: How do I add a time control service to a tenant?
  - id: get_184
    intent: List available destinations for time control services
    question: Which destinations can I route time control services to?
  - id: put_54
    intent: Update a time control service
    question: How do I change the settings of an existing time control service?
  - id: delete_54
    intent: Delete a time control service
    question: How do I remove a time control service from a tenant?
  - id: get_186
    intent: Get a time control service
    question: What does a specific time control service on a tenant look like?
  - id: get_187
    intent: List inbound trunk numbers for a time control service
    question: Which inbound trunk numbers are assigned to a time control service?
  - id: post_51
    intent: Assign inbound trunk numbers to a time control service
    question: How do I route inbound calls to a time control service using trunk numbers?
  phrasing_ops: 10
  slug: nfon-customer-time-controls-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Trunks API from Nfon — 4 operation(s) for customer trunks.
  name: Nfon Customer Trunks API
  phrasing_intents:
  - id: get_190
    intent: List trunks for a tenant
    question: Which trunks are configured for my tenant?
  - id: get_191
    intent: Get a trunk's configuration
    question: What is configured on one trunk of a tenant?
  - id: put_55
    intent: Update a trunk's configuration
    question: How do I change the settings of a trunk?
  - id: get_189
    intent: List drop extensions for a trunk
    question: Which drop extensions are free on a trunk?
  - id: getAvailableExtensions
    intent: List extensions available to a trunk
    question: Which extensions can a trunk pick up?
  phrasing_ops: 5
  slug: nfon-customer-trunks-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Customer Voice Recording API from Nfon — 2 operation(s) for customer voice recording.
  name: Nfon Customer Voice Recording API
  phrasing_intents:
  - id: get_194
    intent: Get a tenant's voice recording profile
    question: How do I read one voice recording profile for a tenant?
  - id: get_193
    intent: List a tenant's voice recording profiles
    question: Which voice recording profiles are configured for a tenant?
  phrasing_ops: 2
  slug: nfon-customer-voice-recording-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Customer management
  name: Nfon Customers API
  phrasing_intents:
  - id: get_26
    intent: List a customer's codec profiles
    question: Which audio codec profiles are configured for a customer?
  - id: get_11
    intent: Get a customer's default system integrator
    question: Which system integrator is set as the default for a customer?
  - id: put_1
    intent: Set a customer's default system integrator
    question: How do I set the default system integrator for a customer?
  - id: get_13
    intent: Get a customer's details
    question: What are the details of a customer, including SIP server and PBX group?
  - id: put_33
    intent: Update an integration tenant's status
    question: How do I change the status of an integration tenant to VALID, INVALID or PENDING?
  - id: delete_31
    intent: Delete a customer integration
    question: How do I remove an integration from a customer?
  - id: get_107
    intent: Get a customer integration
    question: What are the details of one integration a customer has?
  - id: get_108
    intent: List targets of a customer integration
    question: Which targets does a customer integration have?
  phrasing_ops: 52
  slug: nfon-customers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Device IDs API from Nfon — 1 operation(s) for device ids.
  name: Nfon Device IDs API
  phrasing_intents:
  - id: get_195
    intent: Get the device ID list
    question: What device IDs are configured for my PBX tenants?
  - id: post_52
    intent: Link devices to PBX tenants
    question: How do I link a new device ID to a PBX tenant?
  phrasing_ops: 2
  slug: nfon-device-ids-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Device Types API from Nfon — 4 operation(s) for device types.
  name: Nfon Device Types API
  phrasing_intents:
  - id: get_196
    intent: List device types
    question: Which device types are available for PBX configuration?
  - id: get_197
    intent: Get a device type
    question: What does a specific device type support?
  - id: get_198
    intent: List firmware releases for a device type
    question: Which firmware releases exist for a device type?
  - id: get_199
    intent: Get a firmware release for a device type
    question: What firmware release is available for a device type?
  phrasing_ops: 4
  slug: nfon-device-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Devices API from Nfon — 5 operation(s) for devices.
  name: Nfon Devices API
  phrasing_intents:
  - id: get_200
    intent: List devices
    question: Which phones are registered in my PBX?
  - id: post_53
    intent: Validate device IDs
    question: Can I check a batch of device IDs before importing?
  - id: bulkExportDevices
    intent: Export devices as CSV or Excel
    question: How do I export all devices for a tenant?
  - id: submitDeviceBulkImport
    intent: Import devices in bulk
    question: How do I bulk import phones into a tenant?
  - id: validateDeviceBulkImport
    intent: Validate devices before bulk import
    question: Can I check device data for errors before importing?
  - id: getJobStatus
    intent: Check a bulk import job
    question: Has my device import finished?
  phrasing_ops: 6
  slug: nfon-devices-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Direct Calls API from Nfon — 2 operation(s) for direct calls.
  name: Nfon Direct Calls API
  phrasing_intents:
  - id: get_202
    intent: Get a direct call number
    question: Which direct call number is configured for a given extension?
  - id: get_201
    intent: List direct call numbers
    question: What direct call numbers are configured on my account?
  phrasing_ops: 2
  slug: nfon-direct-calls-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Bulk import and export operations
  name: Nfon Import Export API
  phrasing_intents:
  - id: bulkExportVirtualFaxExtensions
    intent: Export a tenant's virtual fax extensions
    question: Can I export all virtual fax extensions for a tenant to a CSV or Excel file?
  - id: bulkImportVirtualFaxExtensions
    intent: Import virtual fax extensions in bulk
    question: How do I bulk import virtual fax extensions into a tenant?
  - id: bulkExportPhoneBooks
    intent: Export a tenant's phone book as CSV or Excel
    question: Can I export all phone book entries for a tenant to a spreadsheet?
  - id: bulkImportPhoneBooks
    intent: Import phone book entries in bulk
    question: How do I bulk import phone book entries into a tenant?
  - id: listJobs
    intent: List a tenant's asynchronous jobs
    question: Which asynchronous jobs have run on a tenant, and what are their statuses?
  - id: bulkExportPhoneExtensions
    intent: Export a tenant's phone extensions
    question: Can I export all phone extensions for a tenant as a spreadsheet?
  - id: bulkImportPhoneExtensions
    intent: Import phone extensions in bulk
    question: How do I bulk import phone extensions into a tenant?
  - id: bulkExportSpeedDials
    intent: Export a tenant's speed dials
    question: Can I export all speed dials for a tenant as a spreadsheet?
  phrasing_ops: 9
  slug: nfon-import-export-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Integration Types API from Nfon — 2 operation(s) for integration types.
  name: Nfon Integration Types API
  phrasing_intents:
  - id: get_203
    intent: List PBX integration types
    question: Which PBX integration types are available?
  - id: post_54
    intent: Create a PBX integration type
    question: How do I add a new PBX integration type?
  - id: put_56
    intent: Update a PBX integration type
    question: How do I change an existing PBX integration type?
  - id: delete_56
    intent: Delete a PBX integration type
    question: How do I remove a PBX integration type?
  - id: get_204
    intent: Get a PBX integration type
    question: What are the details of one PBX integration type?
  phrasing_ops: 5
  slug: nfon-integration-types-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Unified license management operations
  name: Nfon Licenses API
  phrasing_intents:
  - id: getUserLicenses
    intent: List licenses assigned to a user
    question: Which licenses are assigned to a specific user in my tenant?
  - id: getLicenseTypes
    intent: List available license types
    question: What license types are available for my PBX?
  - id: createTenantLicenses
    intent: Create licenses for a tenant
    question: How do I add new licenses to my tenant?
  - id: deleteTenantLicenses
    intent: Delete licenses from a tenant
    question: How do I remove licenses from my tenant?
  - id: getTenantLicenses
    intent: List a tenant's licenses
    question: What licenses does my tenant have?
  - id: assignLicenses
    intent: Assign licenses to users or extensions
    question: How do I assign available licenses to users or extensions?
  - id: unassignLicenses
    intent: Unassign licenses from users or extensions
    question: How do I free up licenses assigned to users or extensions?
  - id: getTenantLicenseUsage
    intent: Get a tenant's license usage
    question: How much of my tenant's licenses are in use?
  phrasing_ops: 8
  slug: nfon-licenses-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Operator management
  name: Nfon Operators API
  phrasing_intents:
  - id: get_206
    intent: Get an operator
    question: What are the details of a specific operator?
  - id: put_57
    intent: Update an operator
    question: Can I change an operator's settings after it is created?
  - id: get_213
    intent: List an operator's rating profiles
    question: Which rating profiles are assigned to an operator?
  - id: post_55
    intent: Assign a rating profile to an operator
    question: How do I give an operator a new rating profile?
  - id: get_212
    intent: List available rating profiles for an operator
    question: Which rating profiles are still available to assign to an operator?
  - id: get_209
    intent: List an operator's tenants
    question: Which tenants belong to a given operator?
  - id: get_217
    intent: List an operator's system integrators
    question: Which system integrators are linked to an operator?
  - id: get_207
    intent: List an operator's blacklist profiles
    question: Which blacklist profiles are configured for an operator?
  phrasing_ops: 11
  slug: nfon-operators-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: PBX group management
  name: Nfon PBX Groups API
  phrasing_intents:
  - id: get_211
    intent: Get a PBX group for an operator
    question: Which PBX groups does a given operator have?
  - id: get_219
    intent: Get a PBX group
    question: What is configured on a PBX group?
  - id: get_218
    intent: List PBX groups
    question: Which PBX groups exist?
  phrasing_ops: 3
  slug: nfon-pbx-groups-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Data for phone extensions
  name: Nfon phone extensions API
  phrasing_intents:
  - id: getPhoneExtensionData
    intent: Get phone extension data for my tenant
    question: What does each phone extension in my tenant's PBX look like?
  - id: getState
    intent: Get presence and line states of extensions
    question: Is a particular extension on the line or away?
  - id: originate
    intent: Dial a call from an extension
    question: How do I dial a number from an extension?
  - id: stream
    intent: Stream real-time call state events
    question: Can I get call state changes in real time?
  - id: cancel
    intent: Cancel an in-progress call
    question: How do I cancel a call that's still ringing?
  phrasing_ops: 5
  slug: nfon-phone-extensions-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The queue-profiles API from Nfon — 5 operation(s) for queue-profiles.
  name: Nfon Queue Profiles API
  phrasing_intents:
  - id: getTenantQueueProfiles
    intent: List queue profiles for an extension
    question: Which queue profiles are assigned to a specific extension in my tenant?
  - id: activateExtensionQueueProfile
    intent: Activate a queue profile on an extension
    question: How do I make an extension use a particular queue profile?
  - id: logoutFromAllQueues
    intent: Log an extension out of all queues
    question: How do I remove an extension from every queue it belongs to?
  - id: getExtensionQueueProfiles
    intent: List queue profiles for a tenant
    question: What queue profiles exist across my tenant?
  - id: createTenantQueueProfile
    intent: Create a queue profile
    question: How do I create a new queue profile for my tenant?
  - id: deleteTenantQueueProfile
    intent: Delete a queue profile
    question: How do I delete a queue profile from my tenant?
  - id: updateTenantQueueProfile
    intent: Update a queue profile
    question: How do I change the color or service numbers of an existing queue profile?
  phrasing_ops: 7
  slug: nfon-queue-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Rating profile management
  name: Nfon Rating Profiles API
  phrasing_intents:
  - id: delete_57
    intent: Delete a PBX rating profile
    question: How do I remove a rating profile from a PBX operator?
  - id: get_214
    intent: Get a PBX rating profile
    question: Which rating profile is assigned to a PBX operator?
  phrasing_ops: 2
  slug: nfon-rating-profiles-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Call Records Management
  name: Nfon Records API
  phrasing_intents:
  - id: getRecords
    intent: List call history records
    question: How do I see all the call records for one extension?
  - id: deleteRecords
    intent: Delete multiple call records
    question: How do I delete several call records at once?
  - id: getRecordsByUuid
    intent: Get a call record
    question: How do I look up one call record by its UUID?
  - id: deleteRecordsByUuid
    intent: Delete a single call record
    question: How do I delete one call record by its UUID?
  phrasing_ops: 4
  slug: nfon-records-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Find references to identifiers (extensions and service codes)
  name: Nfon References API
  phrasing_intents:
  - id: findReferences
    intent: Find where an extension is referenced
    question: Where is a given extension number used in my tenant?
  phrasing_ops: 1
  slug: nfon-references-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Manage SIP server infrastructure
  name: Nfon SIP Servers API
  phrasing_intents:
  - id: get_220
    intent: List SIP servers
    question: Which SIP servers are configured in my nfon PBX?
  - id: post_56
    intent: Create a SIP server
    question: How do I add a new SIP server to my PBX?
  - id: put_58
    intent: Update a SIP server
    question: Can I change the name or IP of an existing SIP server?
  - id: delete_58
    intent: Delete a SIP server
    question: How do I remove a SIP server from my PBX?
  - id: get_221
    intent: Get a SIP server
    question: What are the details of one SIP server?
  phrasing_ops: 5
  slug: nfon-sip-servers-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Site management operations
  name: Nfon Sites API
  phrasing_intents:
  - id: replaceSite
    intent: Replace an old site with a new one
    question: How do I swap one site for another site in the PBX configuration?
  - id: deleteSite
    intent: Delete a site
    question: How do I delete a site by its Salesforce ID?
  - id: updateSite
    intent: Update a site's address and country
    question: How do I change a site's country, zip code or city?
  - id: createSite
    intent: Create a new site
    question: How do I create a new site with a name, address and country?
  phrasing_ops: 4
  slug: nfon-sites-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Softswitch management
  name: Nfon Softswitches API
  phrasing_intents:
  - id: get_216
    intent: Get a softswitch
    question: What are the details of one softswitch?
  - id: get_215
    intent: List an operator's softswitches
    question: Which softswitches does an operator have?
  - id: listSoftswitches
    intent: List all available softswitches
    question: What softswitches are available to create?
  phrasing_ops: 3
  slug: nfon-softswitches-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The System Integrators API from Nfon — 3 operation(s) for system integrators.
  name: Nfon System Integrators API
  phrasing_intents:
  - id: get_223
    intent: List tenants of a system integrator
    question: Which tenants does a system integrator have?
  - id: get_222
    intent: Get a system integrator
    question: What are the details of a system integrator?
  - id: put_59
    intent: Update a system integrator
    question: How do I change a system integrator's details?
  - id: createSystemIntegrator
    intent: Create a system integrator
    question: How do I create a new system integrator?
  phrasing_ops: 4
  slug: nfon-system-integrators-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Tenants API from Nfon — 9 operation(s) for tenants.
  name: Nfon Tenants API
  phrasing_intents:
  - id: get_224
    intent: Get the audit log of a tenant
    question: How do I see the audit trail for a customer's account?
  - id: get_225
    intent: Get a tenant's audit type
    question: What type of audit is configured for a tenant?
  - id: updateTenant
    intent: Update a customer's tenant record
    question: How do I change a customer's contract duration or system integrator?
  - id: createBillingExtensions
    intent: Create billing phone extensions
    question: How do I add spare phone extensions for billing?
  - id: unlockTenant
    intent: Unlock a locked tenant
    question: How do I unlock a customer account that was locked?
  - id: createTenant
    intent: Create a new customer tenant
    question: How do I create a new customer account with a password?
  - id: stopTenantTrialPeriod
    intent: End a customer's trial period
    question: How do I end a customer's trial period early?
  - id: purgeTenant
    intent: Purge a customer and all their data
    question: How do I permanently delete a customer and everything tied to them?
  phrasing_ops: 9
  slug: nfon-tenants-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: The Timezones API from Nfon — 2 operation(s) for timezones.
  name: Nfon Timezones API
  phrasing_intents:
  - id: get_226
    intent: List timezones
    question: Which timezones can I set on my PBX?
  - id: get_227
    intent: Get a timezone
    question: What does a specific timezone name contain?
  phrasing_ops: 2
  slug: nfon-timezones-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Trial template operations
  name: Nfon Trial Templates API
  phrasing_intents:
  - id: createTenantTrialTemplate
    intent: Create a trial template for a PBX tenant
    question: How do I create a trial template for a PBX tenant?
  phrasing_ops: 1
  slug: nfon-trial-templates-api
- baseURL: https://api.nfon.net/configuration/v1
  baseurl_source: declared
  description: Trunk management operations
  name: Nfon Trunks API
  phrasing_intents:
  - id: deleteTenantTrunk
    intent: Delete a tenant's trunk
    question: How do I remove a trunk from a tenant?
  - id: updateTenantTrunk
    intent: Update a tenant trunk
    question: How do I change the inbound and outbound call settings on a tenant trunk?
  - id: createTenantTrunk
    intent: Create a tenant trunk
    question: How do I add a new trunk to a tenant?
  phrasing_ops: 3
  slug: nfon-trunks-api
artifact_total: 114
collections:
- collection_type: postman
  name: __Official Service Portal API Collection
  slug: postman-nfon-service-portal-api
- collection_type: open
  name: NFON Call History Accounts API
  slug: open-nfon-accounts-api
- collection_type: open
  name: NFON Call History Accounts address API
  slug: open-nfon-address-api
- collection_type: open
  name: NFON Call History Accounts authentication API
  slug: open-nfon-authentication-api
- collection_type: open
  name: NFON Call History Accounts Blacklist Profiles API
  slug: open-nfon-blacklist-profiles-api
- collection_type: open
  name: NFON Call History Accounts clip-screened-prefixes API
  slug: open-nfon-clip-screened-prefixes-api
- collection_type: open
  name: NFON Call History Accounts Contract Types API
  slug: open-nfon-contract-types-api
- collection_type: open
  name: NFON Call History Accounts Customer Announcements API
  slug: open-nfon-customer-announcements-api
- collection_type: open
  name: NFON Call History Accounts Customer Conference API
  slug: open-nfon-customer-conference-api
- collection_type: open
  name: NFON Call History Accounts Customer Contracts API
  slug: open-nfon-customer-contracts-api
- collection_type: open
  name: NFON Call History Accounts Customer Device Types API
  slug: open-nfon-customer-device-types-api
- collection_type: open
  name: NFON Call History Accounts Customer Devices API
  slug: open-nfon-customer-devices-api
- collection_type: open
  name: NFON Call History Accounts Customer DIDs API
  slug: open-nfon-customer-dids-api
- collection_type: open
  name: NFON Call History Accounts Customer Extensions API
  slug: open-nfon-customer-extensions-api
- collection_type: open
  name: NFON Call History Accounts Customer Frontdesk API
  slug: open-nfon-customer-frontdesk-api
- collection_type: open
  name: NFON Call History Accounts Customer Groups API
  slug: open-nfon-customer-groups-api
- collection_type: open
  name: NFON Call History Accounts Customer IP Whitelist API
  slug: open-nfon-customer-ip-whitelist-api
- collection_type: open
  name: NFON Call History Accounts Customer IVR API
  slug: open-nfon-customer-ivr-api
- collection_type: open
  name: NFON Call History Accounts Customer Lync API
  slug: open-nfon-customer-lync-api
- collection_type: open
  name: NFON Call History Accounts Customer Phone Books API
  slug: open-nfon-customer-phone-books-api
- collection_type: open
  name: NFON Call History Accounts Customer Queues API
  slug: open-nfon-customer-queues-api
- collection_type: open
  name: NFON Call History Accounts Customer Routers API
  slug: open-nfon-customer-routers-api
- collection_type: open
  name: NFON Call History Accounts Customer Sites API
  slug: open-nfon-customer-sites-api
- collection_type: open
  name: NFON Call History Accounts Customer Skills API
  slug: open-nfon-customer-skills-api
- collection_type: open
  name: NFON Call History Accounts Customer Speed Dials API
  slug: open-nfon-customer-speed-dials-api
- collection_type: open
  name: NFON Call History Accounts Customer Targets API
  slug: open-nfon-customer-targets-api
- collection_type: open
  name: NFON Call History Accounts Customer Time Controls API
  slug: open-nfon-customer-time-controls-api
- collection_type: open
  name: NFON Call History Accounts Customer Trunks API
  slug: open-nfon-customer-trunks-api
- collection_type: open
  name: NFON Call History Accounts Customer Voice Recording API
  slug: open-nfon-customer-voice-recording-api
- collection_type: open
  name: NFON Call History Accounts Customers API
  slug: open-nfon-customers-api
- collection_type: open
  name: NFON Call History Accounts Device IDs API
  slug: open-nfon-device-ids-api
- collection_type: open
  name: NFON Call History Accounts Device Types API
  slug: open-nfon-device-types-api
- collection_type: open
  name: NFON Call History Accounts Devices API
  slug: open-nfon-devices-api
- collection_type: open
  name: NFON Call History Accounts Direct Calls API
  slug: open-nfon-direct-calls-api
- collection_type: open
  name: NFON Call History Accounts import-export API
  slug: open-nfon-import-export-api
- collection_type: open
  name: NFON Call History Accounts Integration Types API
  slug: open-nfon-integration-types-api
- collection_type: open
  name: NFON Call History Accounts licenses API
  slug: open-nfon-licenses-api
- collection_type: open
  name: NFON Call History Accounts Operators API
  slug: open-nfon-operators-api
- collection_type: open
  name: NFON Call History Accounts PBX Groups API
  slug: open-nfon-pbx-groups-api
- collection_type: open
  name: NFON Call History Accounts phone extensions API
  slug: open-nfon-phone-extensions-api
- collection_type: open
  name: NFON Call History Accounts queue-profiles API
  slug: open-nfon-queue-profiles-api
- collection_type: open
  name: NFON Call History Accounts Rating Profiles API
  slug: open-nfon-rating-profiles-api
- collection_type: open
  name: NFON Call History Accounts records API
  slug: open-nfon-records-api
- collection_type: open
  name: NFON Call History Accounts references API
  slug: open-nfon-references-api
- collection_type: open
  name: NFON Call History Accounts SIP Servers API
  slug: open-nfon-sip-servers-api
- collection_type: open
  name: NFON Call History Accounts sites API
  slug: open-nfon-sites-api
- collection_type: open
  name: NFON Call History Accounts Softswitches API
  slug: open-nfon-softswitches-api
- collection_type: open
  name: NFON Call History Accounts System Integrators API
  slug: open-nfon-system-integrators-api
- collection_type: open
  name: NFON Call History Accounts Tenants API
  slug: open-nfon-tenants-api
- collection_type: open
  name: NFON Call History Accounts Timezones API
  slug: open-nfon-timezones-api
- collection_type: open
  name: NFON Call History Accounts trial-templates API
  slug: open-nfon-trial-templates-api
- collection_type: open
  name: NFON Call History Accounts trunks API
  slug: open-nfon-trunks-api
common:
- group: commercial
  href: https://artifacts.apis.io/nfon/plans/nfon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nfon-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nfon.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.nfon.com/
- group: other
  href: https://artifacts.apis.io/nfon/capabilities/nfon-capability-edges.yml
  title: Nfon Business Capability Map
  type: CapabilityMap
  url: capabilities/nfon-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nfon/security/nfon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nfon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nfon/agentic-access/nfon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nfon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nfon/authentication/nfon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nfon-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nfon.com/en/integrations/api
- group: docs
  title: ''
  type: Documentation
  url: https://api.nfon.net/configuration/
- group: docs
  title: ''
  type: APIReference
  url: https://nfon-ag.github.io/CTI-API/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NFON-AG
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nfon.com
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/NFON-AG/PBX-Configuration-APIs/blob/main/api-gateway-migration-guide.md
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nfon.com/en/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.nfon.com/en/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nfon.com/en/legal/gtc-sla/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nfon.com/en/legal/data-protection
- group: start
  title: ''
  type: Login
  url: https://start.cloudya.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://partners.nfon.com/
- group: build
  href: https://artifacts.apis.io/nfon/postman/nfon-service-portal-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/nfon-service-portal-api.postman_collection.json
- group: design
  href: https://artifacts.apis.io/nfon/errors/nfon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nfon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nfon/conformance/nfon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nfon-conformance.yml
- group: design
  href: https://artifacts.apis.io/nfon/lifecycle/nfon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nfon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nfon/conventions/nfon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nfon-conventions.yml
- group: design
  href: https://artifacts.apis.io/nfon/data-model/nfon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nfon-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nfon/mcp/nfon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nfon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nfon/llms/nfon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nfon-llms.txt
- group: build
  href: https://artifacts.apis.io/nfon/packages/nfon-packages.yml
  title: ''
  type: Packages
  url: packages/nfon-packages.yml
- group: agent
  href: https://artifacts.apis.io/nfon/well-known/nfon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nfon-well-known.yml
- group: operate
  href: https://artifacts.apis.io/nfon/changelog/nfon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nfon-changelog.yml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-pbx-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-pbx-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-cti-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-cti-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nfon/overlays/nfon-call-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nfon-call-history-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-cti-originate-and-cancel-call.md
  title: ''
  type: AgentSkill
  url: skills/nfon-cti-originate-and-cancel-call.md
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-call-history-retrieve-records.md
  title: ''
  type: AgentSkill
  url: skills/nfon-call-history-retrieve-records.md
- group: agent
  href: https://artifacts.apis.io/nfon/skills/nfon-pbx-provision-extension.md
  title: ''
  type: AgentSkill
  url: skills/nfon-pbx-provision-extension.md
- group: other
  href: https://artifacts.apis.io/nfon/privacy/nfon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nfon-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nfon/deprecation/nfon-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nfon-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/nfon/compliance/nfon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nfon-compliance.yml
created: '2026-07-17'
description: 'NFON AG is a European provider of cloud telephony and unified communications (UCaaS/CPaaS), headquartered in Munich and serving businesses across 15+ European countries. Its Cloudya cloud phone system and related products deliver business voice, video, contact centre and AI-assisted communication. For developers and integration partners, NFON publishes a set of RESTful JSON APIs hosted from the NFON-AG GitHub organisation: the flagship PBX Configuration API (OAuth 2.0, ~480 operations for provisioning tenants, extensions, devices, queues, groups, IVRs, phone books, licences and more — the successor to the legacy Service Portal API), the CTI API (server-to-server call control and Server-Sent-Event call/state streaming), and the Call History API offered under "Login with NFON" (OAuth 2.0 Authorization Code + PKCE) for retrieving, streaming and deleting call records with transcriptions and summaries. Use of the APIs is free of charge; access is provisioned by contacting integration@nfon.com.'
finops:
- has_sources: true
  method: derived
  name: Nfon Finops
  primary_unit: connection
  service_category: ''
  slug: nfon-finops
  template: false
image: https://a.storyblok.com/f/290788/2624x1428/c0ccf89b71/homepage-hero-home.png
layout: provider
modified: '2026-10-06'
name: Nfon
nav: Providers
network: true
overview: 'Nfon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Service Portal API (legacy), Accounts API, Address API, and 49 more. Tagged areas include Company, Telecommunications, Cloud Telephony, UCaaS, and CPaaS.


  The Nfon catalog on APIs.io includes 1 Spectral governance ruleset.


  Nfon''s developer surface includes engineering blog, authentication, documentation, API reference, support, changelog, and 33 more developer resources.'
plans:
- name: Nfon Plans Pricing
  plan_count: 24
  slug: nfon-plans-pricing
- name: Nfon Price Estimates
  plan_count: 0
  slug: nfon-price-estimates
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Nfon API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 15
  slug: nfon-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 47.1
    discoverability: 78.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 5.9
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nfon/nfon-2026-08-07T185227.png
security:
- kind: authentication
  name: Nfon Authentication
  slug: nfon-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Nfon Domain Security
  slug: nfon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Retrieve and stream NFON call history records
  slug: nfon-call-history-retrieve-records
  url: https://artifacts.apis.io/nfon/skills/nfon-call-history-retrieve-records.md
- name: Originate and cancel a call with the NFON CTI API
  slug: nfon-cti-originate-and-cancel-call
  url: https://artifacts.apis.io/nfon/skills/nfon-cti-originate-and-cancel-call.md
- name: Provision a phone extension via the NFON PBX Configuration API
  slug: nfon-pbx-provision-extension
  url: https://artifacts.apis.io/nfon/skills/nfon-pbx-provision-extension.md
slug: nfon
tags:
- Company
- Telecommunications
- Cloud Telephony
- UCaaS
- CPaaS
- VoIP
- CTI
- Call History
- PBX
- Communications
- SIP
- Germany
website: https://www.nfon.com/
---
