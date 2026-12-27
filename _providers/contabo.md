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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 6
  name: Contabo Agentic Access
  operation_count: 158
  slug: contabo-agentic-access
  summary_line: 158 operations · 83 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Check Collection Templates API from Contabo — 2 operation(s) for check collection templates.
  name: Contabo Check Collection Templates API
  phrasing_intents:
  - id: listExtCheckCollectionTemplates
    intent: List check collection templates
    question: Which check collection templates exist for a given object type?
  - id: getExtCheckCollectionTemplate
    intent: Get a check collection template
    question: How do I view one check collection template by id?
  phrasing_ops: 2
  slug: contabo-check-collection-templates-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Check Collections API from Contabo — 2 operation(s) for check collections.
  name: Contabo Check Collections API
  phrasing_intents:
  - id: listExtCheckCollections
    intent: List check collections
    question: Which check collections have been run on a server or domain?
  - id: startExtCheckCollection
    intent: Start a check collection
    question: How do I run a health check on a server or domain?
  - id: getExtCheckCollection
    intent: Get a check collection
    question: What is the status of a check collection?
  - id: cancelExtCheckCollection
    intent: Cancel a check collection
    question: How do I stop a check collection that is still running?
  phrasing_ops: 4
  slug: contabo-check-collections-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Checks API from Contabo — 2 operation(s) for checks.
  name: Contabo Checks API
  phrasing_intents:
  - id: listExtChecks
    intent: List troubleshooting checks
    question: Which troubleshooting checks have been run on my server?
  - id: startExtCheck
    intent: Start a troubleshooting check
    question: How do I run a troubleshooting check on a server?
  - id: getExtCheck
    intent: Get a troubleshooting check
    question: What is the status of a troubleshooting check?
  - id: cancelExtCheck
    intent: Cancel a troubleshooting check
    question: How do I cancel a troubleshooting check?
  phrasing_ops: 4
  slug: contabo-checks-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: DNS API allows you to create and manage dns for your instances (Cloud VPS/VDS).
  name: Contabo DNS API
  phrasing_intents:
  - id: retrievePtrRecord
    intent: Get a reverse DNS pointer for an IP
    question: What hostname does a given IP point to in reverse DNS?
  - id: updatePtrRecord
    intent: Change a reverse DNS pointer
    question: How do I change the hostname a reverse DNS pointer points to?
  - id: deletePtrRecord
    intent: Delete a reverse DNS pointer
    question: Can I remove a reverse DNS pointer from an IP?
  - id: createPtrRecord
    intent: Add a reverse DNS pointer
    question: How do I add a reverse DNS pointer to an IP?
  - id: retrievePtrRecordsList
    intent: List reverse DNS pointers
    question: Which IPs have reverse DNS pointers configured?
  - id: retrieveDnsZonesList
    intent: List DNS zones
    question: What DNS zones exist for my account?
  - id: createDnsZone
    intent: Create a DNS zone
    question: How do I create a new DNS zone?
  - id: retrieveDnsZone
    intent: Get a DNS zone
    question: What are the details of a DNS zone?
  phrasing_ops: 14
  slug: contabo-dns-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: DNS API allows you to create and manage dns for your instances (Cloud VPS/VDS).
  name: Contabo DNS Audits API
  phrasing_intents:
  - id: retrieveDnsAuditsList
    intent: List DNS zone change history
    question: Who changed my DNS zones and when?
  - id: retrieveRecordAuditsList
    intent: List DNS record change history
    question: Who changed a specific DNS record and when?
  phrasing_ops: 2
  slug: contabo-dns-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Domains API allows you to create and manage Domains.
  name: Contabo Domains API
  phrasing_intents:
  - id: validateDomainAvailability
    intent: Check whether a domain name is available
    question: Is the domain name I want still available for registration?
  - id: listDomains
    intent: List my registered domains
    question: Which domains are registered under my account?
  - id: orderDomain
    intent: Register or transfer a domain
    question: How do I register a new domain through the API?
  - id: listPendingActions
    intent: List domains with a pending transfer-out ACK/NACK
    question: Which of my domains have an outbound transfer waiting for me to acknowledge?
  - id: suggestDomains
    intent: Suggest available domains
    question: What similar domain names are available for a keyword?
  - id: retrieveDomain
    intent: Get details of one domain
    question: What are the nameservers and handles of a specific domain?
  - id: updateDomain
    intent: Change a domain's nameservers or handles
    question: How do I change the nameservers on a domain?
  - id: cancelDomain
    intent: Cancel a domain registration
    question: How do I cancel a domain I registered by mistake?
  phrasing_ops: 12
  slug: contabo-domains-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Domains Audits API from Contabo — 1 operation(s) for domains audits.
  name: Contabo Domains Audits API
  phrasing_intents:
  - id: retrieveDomainsAuditsList
    intent: List domain change history
    question: Who changed my domains and when?
  phrasing_ops: 1
  slug: contabo-domains-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  conformant_ops: 1
  description: Firewall API allows you to create and manage firewalls for your instances (Cloud VPS/VDS). Each instance protected by customizable inbound firewall rules requires a paid firewall add-on. Rules allow i
  name: Contabo Firewalls API
  phrasing_intents:
  - id: createFirewall
    intent: Create a firewall
    question: How do I create a firewall with a set of rules?
  - id: retrieveFirewallList
    intent: List all firewalls
    question: Which firewalls are defined on my account?
  - id: deleteFirewall
    intent: Delete a firewall
    question: How do I delete a firewall?
  - id: retrieveFirewall
    intent: Get a firewall
    question: What rules does a specific firewall have?
  - id: patchFirewall
    intent: Update a firewall's name or status
    question: How do I rename a firewall?
  - id: putFirewall
    intent: Set a firewall's rules
    question: How do I change the inbound rules of an existing firewall?
  - id: assignInstanceFirewall
    intent: Attach an instance to a firewall
    question: How do I put an instance behind a firewall?
  - id: unassignInstanceFirewall
    intent: Detach an instance from a firewall
    question: How do I take an instance out of a firewall?
  phrasing_ops: 9
  slug: contabo-firewalls-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Firewalls Audits API from Contabo — 1 operation(s) for firewalls audits.
  name: Contabo Firewalls Audits API
  phrasing_intents:
  - id: retrieveFirewallAuditsList
    intent: List firewall change history
    question: Who changed my firewall rules and when?
  phrasing_ops: 1
  slug: contabo-firewalls-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Domains API allows you to create and manage Domains.
  name: Contabo Handles API
  phrasing_intents:
  - id: listHandles
    intent: List domain handles
    question: Which handles do I have registered for domain management?
  - id: createHandle
    intent: Create a domain handle
    question: How do I register a person as a contact handle for my domains?
  - id: retrieveHandle
    intent: Get a domain handle
    question: What details are stored on one of my handles?
  - id: removeHandle
    intent: Remove a domain handle
    question: How do I delete a handle I no longer use?
  - id: updateHandle
    intent: Update a domain handle
    question: How do I change the email or phone on an existing handle?
  - id: setDefaultHandle
    intent: Set a handle as default
    question: How do I make one handle the default for my domains?
  phrasing_ops: 6
  slug: contabo-handles-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Handles Audits API from Contabo — 1 operation(s) for handles audits.
  name: Contabo Handles Audits API
  phrasing_intents:
  - id: retrieveHandlesAuditsList
    intent: List handle change history
    question: Who changed my handles and when?
  phrasing_ops: 1
  slug: contabo-handles-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Images API
  phrasing_intents:
  - id: retrieveImageList
    intent: List standard and custom images
    question: Which standard and custom images are available to me?
  - id: createCustomImage
    intent: Upload a custom image
    question: How do I upload my own ISO image for use with my servers?
  - id: retrieveImage
    intent: Get a custom image's details
    question: Has my uploaded custom image finished downloading?
  - id: updateImage
    intent: Rename a custom image
    question: Can I rename a custom image I uploaded?
  - id: deleteImage
    intent: Delete a custom image
    question: Can I remove a custom image I uploaded?
  - id: retrieveCustomImagesStats
    intent: Show custom image storage usage
    question: How many custom images have I uploaded and how much disk space do they use?
  phrasing_ops: 6
  slug: contabo-images-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Images Audits API
  phrasing_intents:
  - id: retrieveImageAuditsList
    intent: List custom image audit history
    question: Who changed my custom images and when?
  phrasing_ops: 1
  slug: contabo-images-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Instance Actions API
  phrasing_intents:
  - id: start
    intent: Power on a stopped compute instance
    question: How do I turn on a compute instance that is off?
  - id: restart
    intent: Restart a running compute instance
    question: How do I reboot a compute instance that is already running?
  - id: stop
    intent: Power off a compute instance
    question: How do I shut down a compute instance by powering it off?
  - id: shutdown
    intent: Shut down a compute instance cleanly
    question: How do I shut down a compute instance so the operating system shuts down cleanly?
  - id: rescue
    intent: Boot a compute instance into rescue mode
    question: How do I boot a compute instance into rescue mode to fix a broken operating system?
  - id: resetPasswordAction
    intent: Reset the password of a compute instance
    question: How do I reset the root password of a compute instance?
  phrasing_ops: 6
  slug: contabo-instance-actions-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Instance Actions Audits API
  phrasing_intents:
  - id: retrieveInstancesActionsAuditsList
    intent: List API actions taken on instances
    question: Who changed my instances through the API and when?
  phrasing_ops: 1
  slug: contabo-instance-actions-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Instances API
  phrasing_intents:
  - id: retrieveInstancesList
    intent: List my cloud instances
    question: Which cloud instances do I have running?
  - id: createInstance
    intent: Create a new cloud instance
    question: How do I spin up a new VPS in a specific region?
  - id: checkSetNewHost
    intent: Check an instance can be moved to another host
    question: Can I move my instance to a different host before relocating it?
  - id: requestRegionChange
    intent: Request a region change for an instance
    question: How do I move an instance to a different region?
  - id: retrieveInstance
    intent: Get a cloud instance's details
    question: What are the current attributes of one instance?
  - id: patchInstance
    intent: Rename a cloud instance
    question: Can I change the display name of an instance?
  - id: reinstallInstance
    intent: Reinstall a cloud instance with a new image
    question: How do I reinstall an instance with a fresh OS image?
  - id: retrieveAvailableInstanceProducts
    intent: List products an instance can be upgraded to
    question: Which instance products can I upgrade my current instance to?
  phrasing_ops: 10
  slug: contabo-instances-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Compute Management API allows you to manage compute resources (e.g. creation, deletion, starting, stopping) as well as managing snapshots and custom images. It also supports [cloud-init](https://c
  name: Contabo Instances Audits API
  phrasing_intents:
  - id: retrieveInstancesAuditsList
    intent: List audit history for instances
    question: Who changed my instances and when?
  phrasing_ops: 1
  slug: contabo-instances-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Instances Products API from Contabo — 1 operation(s) for instances products.
  name: Contabo Instances Products API
  phrasing_intents:
  - id: retrieveAvailableInstanceProducts
    intent: List products an instance can be upgraded to
    question: Which products can I upgrade my instance to?
  phrasing_ops: 1
  slug: contabo-instances-products-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Manage S3 compatible Object Storage. With the Object Storage API you can create Object Storage in different locations. Please note that you can only have one Object Storage per location. Furthermore y
  name: Contabo Object Storages API
  phrasing_intents:
  - id: retrieveObjectStorageList
    intent: List object storages
    question: Which object storages do I have in my account?
  - id: createObjectStorage
    intent: Create an object storage
    question: How do I buy a new object storage?
  - id: retrieveDataCenterList
    intent: List data centers and regions
    question: Which data centers and regions are available for object storage?
  - id: retrieveObjectStorage
    intent: Get an object storage
    question: What are the details of one object storage?
  - id: updateObjectStorage
    intent: Rename an object storage
    question: Can I rename an object storage?
  - id: upgradeObjectStorage
    intent: Resize or reconfigure object storage
    question: How do I resize my object storage?
  - id: retrieveObjectStoragesStats
    intent: Get object storage usage statistics
    question: How much space is my object storage using?
  - id: CancelObjectStorage
    intent: Cancel an object storage
    question: How do I cancel an object storage?
  phrasing_ops: 8
  slug: contabo-object-storages-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Manage S3 compatible Object Storage. With the Object Storage API you can create Object Storage in different locations. Please note that you can only have one Object Storage per location. Furthermore y
  name: Contabo Object Storages Audits API
  phrasing_intents:
  - id: retrieveObjectStorageAuditsList
    intent: List object storage audit history
    question: Who changed my object storage and when?
  phrasing_ops: 1
  slug: contabo-object-storages-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: 'Private Networking API allows you to create and manage Private Networks / Virtual Private Vloud (VPC) for your instances (Cloud VPS/VDS). Private Network / VPC allows private and direct communication '
  name: Contabo Private Networks API
  phrasing_intents:
  - id: retrievePrivateNetworkList
    intent: List private networks
    question: Which private networks exist in my account?
  - id: createPrivateNetwork
    intent: Create a private network
    question: How do I create a private network for my instances?
  - id: patchPrivateNetwork
    intent: Rename or redescribe a private network
    question: Can I rename an existing private network?
  - id: retrievePrivateNetwork
    intent: Get a private network
    question: What are the attributes of a specific private network?
  - id: deletePrivateNetwork
    intent: Delete a private network
    question: How do I delete a private network I no longer need?
  - id: assignInstancePrivateNetwork
    intent: Add an instance to a private network
    question: How do I put an instance into a private network?
  - id: unassignInstancePrivateNetwork
    intent: Remove an instance from a private network
    question: How do I take an instance out of a private network?
  phrasing_ops: 7
  slug: contabo-private-networks-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: 'Private Networking API allows you to create and manage Private Networks / Virtual Private Vloud (VPC) for your instances (Cloud VPS/VDS). Private Network / VPC allows private and direct communication '
  name: Contabo Private Networks Audits API
  phrasing_intents:
  - id: retrievePrivateNetworkAuditsList
    intent: List private network audit history
    question: Who changed my private networks and when?
  phrasing_ops: 1
  slug: contabo-private-networks-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Remedies API from Contabo — 2 operation(s) for remedies.
  name: Contabo Remedies API
  phrasing_intents:
  - id: listExtRemedies
    intent: List troubleshooting remedies
    question: What automated fixes are available for my server?
  - id: startExtRemedy
    intent: Start a troubleshooting remedy
    question: How do I kick off an automated fix for a problem?
  - id: getExtRemedy
    intent: Get a troubleshooting remedy
    question: What is the status of a remedy I started?
  - id: cancelExtRemedy
    intent: Cancel a troubleshooting remedy
    question: How do I stop an automated fix that's in progress?
  phrasing_ops: 4
  slug: contabo-remedies-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  conformant_ops: 1
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo Roles API
  phrasing_intents:
  - id: retrieveRoleList
    intent: List roles
    question: Which roles have been defined in my account?
  - id: createRole
    intent: Create a role
    question: How do I create a role that can access every API endpoint?
  - id: retrieveRole
    intent: Get a role
    question: What permissions does a specific role have?
  - id: updateRole
    intent: Update a role
    question: How do I rename an existing role?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role?
  - id: retrieveApiPermissionsList
    intent: List API permissions for roles
    question: Which API endpoints and actions can a role be given?
  phrasing_ops: 6
  slug: contabo-roles-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo Roles Audits API
  phrasing_intents:
  - id: retrieveRoleAuditsList
    intent: List role change history
    question: Who changed a role and when?
  phrasing_ops: 1
  slug: contabo-roles-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Secret Management API allows you to store and manage your passwords and ssh-keys. Usage of the Secret Management API is purely optional. As a convenience feature e.g. it allows you to reuse SSH-ke
  name: Contabo Secrets API
  phrasing_intents:
  - id: retrieveSecretList
    intent: List secrets
    question: Which secrets are stored in my account?
  - id: createSecret
    intent: Create a secret
    question: How do I store a password or SSH key securely?
  - id: retrieveSecret
    intent: Get a secret
    question: What value is stored in a specific secret?
  - id: updateSecret
    intent: Update a secret
    question: Can I change the value of an existing secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret from my account?
  phrasing_ops: 5
  slug: contabo-secrets-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Secret Management API allows you to store and manage your passwords and ssh-keys. Usage of the Secret Management API is purely optional. As a convenience feature e.g. it allows you to reuse SSH-ke
  name: Contabo Secrets Audits API
  phrasing_intents:
  - id: retrieveSecretAuditsList
    intent: List audit history for secrets
    question: Who changed my secrets and when?
  phrasing_ops: 1
  slug: contabo-secrets-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Snapshots API from Contabo — 3 operation(s) for snapshots.
  name: Contabo Snapshots API
  phrasing_intents:
  - id: retrieveSnapshotList
    intent: List snapshots of a compute instance
    question: Which snapshots exist for my compute instance?
  - id: createSnapshot
    intent: Create a snapshot of a compute instance
    question: How do I take a backup snapshot of my compute instance?
  - id: retrieveSnapshot
    intent: Get one instance snapshot
    question: What are the details of a specific snapshot?
  - id: updateSnapshot
    intent: Rename or redescribe a snapshot
    question: Can I rename an existing snapshot?
  - id: deleteSnapshot
    intent: Delete an instance snapshot
    question: How do I remove an old snapshot from my instance?
  - id: rollbackSnapshot
    intent: Roll back an instance to a snapshot
    question: How do I restore my instance from a snapshot?
  phrasing_ops: 6
  slug: contabo-snapshots-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Snapshots Audits API from Contabo — 1 operation(s) for snapshots audits.
  name: Contabo Snapshots Audits API
  phrasing_intents:
  - id: retrieveSnapshotsAuditsList
    intent: List snapshots audit history
    question: Who changed my snapshots and when?
  phrasing_ops: 1
  slug: contabo-snapshots-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Tags are Customer-defined labels which can be attached to any resource in your account. Tag API represent simple CRUD functions and allow you to manage your tags. Use tags to group your resources. For
  name: Contabo Tag Assignments API
  phrasing_intents:
  - id: retrieveAssignmentList
    intent: List resources tagged with a tag
    question: Which virtual machines, images or object storage buckets carry a given tag?
  - id: retrieveAssignment
    intent: Get one tag assignment
    question: What tag is attached to a specific resource?
  - id: createAssignment
    intent: Tag a resource with a tag
    question: How do I tag a virtual machine or image so I can group it?
  - id: deleteAssignment
    intent: Untag a resource
    question: How do I remove a tag from a resource?
  phrasing_ops: 4
  slug: contabo-tag-assignments-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Tags are Customer-defined labels which can be attached to any resource in your account. Tag API represent simple CRUD functions and allow you to manage your tags. Use tags to group your resources. For
  name: Contabo Tag Assignments Audits API
  phrasing_intents:
  - id: retrieveAssignmentsAuditsList
    intent: List tag assignment history
    question: Who changed which tag on which resource and when?
  phrasing_ops: 1
  slug: contabo-tag-assignments-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Tags are Customer-defined labels which can be attached to any resource in your account. Tag API represent simple CRUD functions and allow you to manage your tags. Use tags to group your resources. For
  name: Contabo Tags API
  phrasing_intents:
  - id: retrieveTagList
    intent: List tags on my account
    question: Which tags are defined on my account?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag with a color?
  - id: retrieveTag
    intent: Get a tag's details
    question: What color and description does a specific tag have?
  - id: updateTag
    intent: Update a tag
    question: Can I change the color of an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: Can I delete a tag that is still assigned to resources?
  phrasing_ops: 5
  slug: contabo-tags-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Tags are Customer-defined labels which can be attached to any resource in your account. Tag API represent simple CRUD functions and allow you to manage your tags. Use tags to group your resources. For
  name: Contabo Tags Audits API
  phrasing_intents:
  - id: retrieveTagAuditsList
    intent: List tag assignment changes
    question: Who changed which tag on a resource and when?
  phrasing_ops: 1
  slug: contabo-tags-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo User Accounts API
  phrasing_intents:
  - id: switchAccount
    intent: Switch to another user account
    question: How do I switch my current user account to a different customer?
  - id: makeDefaultAccount
    intent: Set a user account as default
    question: How do I make a particular user account my default account?
  - id: listUserAccounts
    intent: List my user accounts
    question: Which user accounts do I have access to?
  phrasing_ops: 3
  slug: contabo-user-accounts-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo Users API
  phrasing_intents:
  - id: retrieveUserList
    intent: List users
    question: How do I find all the users in my account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: retrieveUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user
    question: How do I disable a user without deleting them?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: resetPassword
    intent: Send a reset password email
    question: How do I send a password reset email to a user?
  - id: resendEmailVerification
    intent: Resend a user's email verification
    question: How do I resend the email verification to a user?
  - id: generateSsoToken
    intent: Generate a one-time SSO token
    question: Can I get a one-time SSO token for the account I'm logged in with?
  phrasing_ops: 12
  slug: contabo-users-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo Users Audits API
  phrasing_intents:
  - id: retrieveUserAuditsList
    intent: List user account audit history
    question: Who changed a user's account settings and when?
  phrasing_ops: 1
  slug: contabo-users-audits-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: Give access to all api endpoints and resources or manage to which endpoints and resources individual users might have access to. Permissions are organized in roles. Users can have roles assigned. Role
  name: Contabo Users Object Storage Credentials API
  phrasing_intents:
  - id: listObjectStorageCredentials
    intent: List a user's S3 object storage credentials
    question: Which S3 access keys are set up for my user account?
  - id: getObjectStorageCredentials
    intent: Get one S3 object storage credential
    question: What access key and secret are stored for one object storage credential?
  - id: regenerateObjectStorageCredentials
    intent: Regenerate an object storage secret key
    question: How do I rotate the secret key of an S3 object storage credential?
  phrasing_ops: 3
  slug: contabo-users-object-storage-credentials-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: VIP (Virtual IPs) API manages virtual IP adresses including ´additional´ and ´floating´ IPv4 Adresses. Virtual IPs are payed add-ons (Additional IP) which can be freely assigned to Cloud VPS/VDS or Ba
  name: Contabo VIP API
  phrasing_intents:
  - id: retrieveVipList
    intent: List VIPs on my account
    question: Which VIPs do I have on my account?
  - id: retrieveVip
    intent: Get a VIP's attributes
    question: What are the attributes of a specific VIP?
  - id: assignIp
    intent: Assign a VIP to a server
    question: How do I assign a VIP to a VPS, VDS or bare metal server?
  - id: unassignIp
    intent: Unassign a VIP from a server
    question: How do I detach a VIP from a server?
  phrasing_ops: 4
  slug: contabo-vip-api
- baseURL: https://api.contabo.com
  baseurl_source: declared
  description: The Vip Audits API from Contabo — 1 operation(s) for vip audits.
  name: Contabo Vip Audits API
  phrasing_intents:
  - id: retrieveVipAuditsList
    intent: List VIP change history
    question: Who changed my VIPs and when?
  phrasing_ops: 1
  slug: contabo-vip-audits-api
artifact_total: 116
common:
- group: other
  href: https://artifacts.apis.io/contabo/capabilities/contabo-capability-edges.yml
  title: Contabo Business Capability Map
  type: CapabilityMap
  url: capabilities/contabo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contabo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/contabo/agentic-access/contabo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contabo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/contabo/plans/contabo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contabo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contabo/rules/contabo-rules.yml
  title: ''
  type: Spectral
  url: rules/contabo-rules.yml
- group: design
  href: https://artifacts.apis.io/contabo/json-ld/contabo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contabo-context.jsonld
- group: design
  href: https://artifacts.apis.io/contabo/vocabulary/contabo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contabo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contabo/data-model/contabo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contabo-data-model.yml
- group: build
  href: https://artifacts.apis.io/contabo/cli/contabo-cli.yml
  title: ''
  type: CLI
  url: cli/contabo-cli.yml
- group: design
  href: https://artifacts.apis.io/contabo/conventions/contabo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contabo-conventions.yml
- group: design
  href: https://artifacts.apis.io/contabo/errors/contabo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contabo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contabo/conformance/contabo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contabo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/contabo/llms/contabo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contabo-llms.txt
- group: other
  href: https://artifacts.apis.io/contabo/hosts/contabo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contabo-hosts.yml
- group: other
  href: https://artifacts.apis.io/contabo/vendors/contabo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contabo-vendors.yml
- group: build
  href: https://artifacts.apis.io/contabo/packages/contabo-packages.yml
  title: ''
  type: SDKs
  url: packages/contabo-packages.yml
- group: build
  href: https://artifacts.apis.io/contabo/packages/contabo-packages.yml
  title: ''
  type: Packages
  url: packages/contabo-packages.yml
- group: auth
  href: https://artifacts.apis.io/contabo/authentication/contabo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contabo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contabo/security/contabo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contabo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contabo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contabo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.contabo.com/
- group: company
  title: ''
  type: Blog
  url: https://contabo.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.contabo.com/docs/references/api-documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://contabo.com/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contabo.com/en/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://contabo.com/en/register/email/
- group: operate
  title: ''
  type: Support
  url: https://help.contabo.com/en/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contabo.com/en/legal/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contabo
- group: start
  title: ''
  type: DeveloperPortal
  url: https://contabo.com/en/contabo-api/
- group: commercial
  href: https://artifacts.apis.io/contabo/terms/contabo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contabo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contabo/privacy/contabo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contabo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contabo/eligibility/contabo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contabo-eligibility.yml
created: '2026-10-13'
description: Contabo GmbH is a German hosting provider offering VPS, VDS, dedicated and GPU servers, S3-compatible object storage, private networking, DNS and domains. The Contabo API (https://api.contabo.com, OpenAPI 3.0.3, 157 operations) manages compute instances, snapshots, images, object storage, private networks, secrets, users, roles and tags using OAuth2 password-grant bearer tokens from auth.contabo.com; Contabo also ships the cntb CLI and a Terraform provider.
finops:
- has_sources: true
  method: derived
  name: Contabo Finops
  primary_unit: subscription
  service_category: ''
  slug: contabo-finops
  template: false
image: https://cdn.contabo.com/og_fair-priced_EN-1.webp
json_schemas:
- name: AssignInstanceFirewallResponse
  property_count: 1
  slug: contabo-assign-instance-firewall-response
- name: AssignInstancePrivateNetworkResponse
  property_count: 1
  slug: contabo-assign-instance-private-network-response
- name: BaseCheckCollectionCreateRequest
  property_count: 3
  slug: contabo-base-check-collection-create-request
- name: BaseCheckCreateRequest
  property_count: 4
  slug: contabo-base-check-create-request
- name: CancelDomainRequest
  property_count: 3
  slug: contabo-cancel-domain-request
- name: CancelRequest
  property_count: 1
  slug: contabo-cancel-request
- name: CreateCustomImageRequest
  property_count: 5
  slug: contabo-create-custom-image-request
- name: CreateCustomImageResponse
  property_count: 2
  slug: contabo-create-custom-image-response
- name: CreateDnsZoneRecordRequest
  property_count: 9
  slug: contabo-create-dns-zone-record-request
- name: CreateFirewallRequest
  property_count: 4
  slug: contabo-create-firewall-request
- name: CreateFirewallResponse
  property_count: 2
  slug: contabo-create-firewall-response
- name: CreateInstanceRequest
  property_count: 12
  slug: contabo-create-instance-request
- name: CreateObjectStorageRequest
  property_count: 4
  slug: contabo-create-object-storage-request
- name: CreatePrivateNetworkRequest
  property_count: 3
  slug: contabo-create-private-network-request
- name: CreatePtrRecordRequest
  property_count: 3
  slug: contabo-create-ptr-record-request
- name: CreateUserRequest
  property_count: 8
  slug: contabo-create-user-request
- name: CustomImagesStatsResponse
  property_count: 2
  slug: contabo-custom-images-stats-response
- name: DomainAuditResponse
  property_count: 3
  slug: contabo-domain-audit-response
- name: DomainAuthCodeRegenerateResponse
  property_count: 2
  slug: contabo-domain-auth-code-regenerate-response
- name: DomainCreateRequest
  property_count: 6
  slug: contabo-domain-create-request
- name: DomainPendingActionsListResponse
  property_count: 2
  slug: contabo-domain-pending-actions-list-response
- name: DomainSuggestionsListResponse
  property_count: 2
  slug: contabo-domain-suggestions-list-response
- name: DomainsListResponse
  property_count: 3
  slug: contabo-domains-list-response
- name: ExtCheckCollectionTemplatesGetResponse
  property_count: 2
  slug: contabo-ext-check-collection-templates-get-response
- name: ExtCheckCollectionTemplatesListResponse
  property_count: 3
  slug: contabo-ext-check-collection-templates-list-response
- name: ExtCheckCollectionsGetResponse
  property_count: 2
  slug: contabo-ext-check-collections-get-response
- name: ExtCheckCollectionsListResponse
  property_count: 3
  slug: contabo-ext-check-collections-list-response
- name: ExtChecksGetResponse
  property_count: 2
  slug: contabo-ext-checks-get-response
- name: ExtChecksListResponse
  property_count: 3
  slug: contabo-ext-checks-list-response
- name: FindImageResponse
  property_count: 2
  slug: contabo-find-image-response
- name: HandleAuditResponse
  property_count: 3
  slug: contabo-handle-audit-response
- name: HandleCreateRequest
  property_count: 16
  slug: contabo-handle-create-request
- name: HandlePatchRequest
  property_count: 12
  slug: contabo-handle-patch-request
- name: ImageAuditResponse
  property_count: 3
  slug: contabo-image-audit-response
- name: InstanceRescueActionResponse
  property_count: 2
  slug: contabo-instance-rescue-action-response
- name: InstanceResetPasswordActionResponse
  property_count: 2
  slug: contabo-instance-reset-password-action-response
- name: InstanceRestartActionResponse
  property_count: 2
  slug: contabo-instance-restart-action-response
- name: InstanceShutdownActionResponse
  property_count: 2
  slug: contabo-instance-shutdown-action-response
- name: InstancesActionsRescueRequest
  property_count: 3
  slug: contabo-instances-actions-rescue-request
- name: InstancesResetPasswordActionsRequest
  property_count: 3
  slug: contabo-instances-reset-password-actions-request
- name: ListDataCenterResponse
  property_count: 3
  slug: contabo-list-data-center-response
- name: ListDnsZoneRecordsResponse
  property_count: 3
  slug: contabo-list-dns-zone-records-response
- name: ListDnsZonesResponse
  property_count: 3
  slug: contabo-list-dns-zones-response
- name: ListFirewallAuditResponse
  property_count: 3
  slug: contabo-list-firewall-audit-response
- name: ListFirewallResponse
  property_count: 3
  slug: contabo-list-firewall-response
- name: ListImageResponse
  property_count: 3
  slug: contabo-list-image-response
- name: ListInstanceProductsResponse
  property_count: 2
  slug: contabo-list-instance-products-response
- name: ListInstancesActionsAuditResponse
  property_count: 3
  slug: contabo-list-instances-actions-audit-response
- name: ListInstancesAuditResponse
  property_count: 3
  slug: contabo-list-instances-audit-response
- name: ListObjectStorageAuditResponse
  property_count: 3
  slug: contabo-list-object-storage-audit-response
- name: ListObjectStorageResponse
  property_count: 3
  slug: contabo-list-object-storage-response
- name: ListPrivateNetworkResponse
  property_count: 3
  slug: contabo-list-private-network-response
- name: ListPtrRecordsResponse
  property_count: 3
  slug: contabo-list-ptr-records-response
- name: ObjectStoragesStatsResponse
  property_count: 2
  slug: contabo-object-storages-stats-response
- name: PatchFirewallRequest
  property_count: 3
  slug: contabo-patch-firewall-request
- name: PatchPrivateNetworkRequest
  property_count: 2
  slug: contabo-patch-private-network-request
- name: RecordAuditResponse
  property_count: 3
  slug: contabo-record-audit-response
- name: ReinstallInstanceRequest
  property_count: 6
  slug: contabo-reinstall-instance-request
- name: UnassignInstanceFirewallResponse
  property_count: 1
  slug: contabo-unassign-instance-firewall-response
- name: UnassignInstancePrivateNetworkResponse
  property_count: 1
  slug: contabo-unassign-instance-private-network-response
- name: UpdateCustomImageResponse
  property_count: 2
  slug: contabo-update-custom-image-response
- name: UpdateDnsZoneRecordRequest
  property_count: 8
  slug: contabo-update-dns-zone-record-request
- name: UpdateUserRequest
  property_count: 7
  slug: contabo-update-user-request
- name: UpgradeObjectStorageRequest
  property_count: 2
  slug: contabo-upgrade-object-storage-request
- name: UpgradeObjectStorageResponse
  property_count: 2
  slug: contabo-upgrade-object-storage-response
- name: ZoneAuditResponse
  property_count: 3
  slug: contabo-zone-audit-response
jsonld:
- class_count: 120
  name: Contabo Context
  property_count: 109
  slug: contabo-context
layout: provider
modified: '2026-10-13'
name: Contabo
nav: Providers
network: true
overview: 'Contabo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Check Collection Templates API, Check Collections API, Checks API, and 36 more. Tagged areas include Company, Cloud Hosting, VPS, Object Storage, and Infrastructure.


  The Contabo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contabo''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: Contabo Plans Pricing
  plan_count: 6
  slug: contabo-plans-pricing
- name: Contabo Price Estimates
  plan_count: 0
  slug: contabo-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Contabo Rate Limits
  slug: contabo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Contabo API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 3
  slug: contabo-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.51
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contabo/contabo-2026-11-03T125157.png
security:
- kind: authentication
  name: Contabo Authentication
  slug: contabo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Contabo Domain Security
  slug: contabo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: contabo-manage-instance-lifecycle
  slug: contabo-manage-instance-lifecycle
  url: https://artifacts.apis.io/contabo/skills/contabo-manage-instance-lifecycle.md
- name: contabo-snapshot-and-rollback
  slug: contabo-snapshot-and-rollback
  url: https://artifacts.apis.io/contabo/skills/contabo-snapshot-and-rollback.md
slug: contabo
tags:
- Company
- Cloud Hosting
- VPS
- Object Storage
- Infrastructure
- Dedicated Servers
- DNS
website: https://contabo.com
---
