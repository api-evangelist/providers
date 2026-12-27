---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 870
  human_in_the_loop: 26
  name: STACKIT Agentic Access
  operation_count: 1589
  slug: stackit-agentic-access
  summary_line: 1589 operations · 870 acting · 26 human-in-the-loop
api_count: 143
apis:
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Availability Zones API from STACKIT — 1 operation(s) for availability zones.
  name: STACKIT Availability Zones API
  phrasing_intents:
  - id: ListAvailabilityZones
    intent: List availability zones
    question: Which availability zones are available for my project?
  phrasing_ops: 1
  slug: stackit-availability-zones-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 3
  description: The Categories API from STACKIT — 3 operation(s) for categories.
  name: STACKIT Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product categories
    question: What product categories are available?
  - id: getCategory
    intent: Get a product category
    question: How do I look up one product category by its ID?
  - id: listCategoryProducts
    intent: List products in a category
    question: Which products belong to a given category?
  phrasing_ops: 3
  slug: stackit-categories-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  conformant_ops: 2
  description: The Command Templates API from STACKIT — 2 operation(s) for command templates.
  name: STACKIT Command Templates API
  phrasing_intents:
  - id: ListCommandTemplates
    intent: List command templates (v1)
    question: What command templates are available for a given OS type?
  - id: getV2CommandTemplates
    intent: List command templates
    question: Which pre-built commands can I run on my instances?
  phrasing_ops: 2
  slug: stackit-command-templates-api
- baseURL: https://stackit-marketplace.api.stackit.cloud
  baseurl_source: contract
  description: The Consumers API from STACKIT — 5 operation(s) for consumers.
  name: STACKIT Consumers API
  phrasing_intents:
  - id: consumers-subscriptions-list-by-organization
    intent: List an organization's subscriptions
    question: Which products has my organization subscribed to?
  - id: consumers-subscriptions-list-by-project
    intent: List a project's subscriptions
    question: What subscriptions exist in a given project?
  - id: consumers-subscriptions-create
    intent: Subscribe a project to a product
    question: How do I subscribe a project to a product?
  - id: consumers-subscriptions-cancel
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  - id: consumers-subscriptions-get
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: consumers-subscriptions-redirects-get
    intent: Get a subscription's redirect
    question: Where is a subscription's redirect pointing to?
  - id: consumers-subscriptions-terminate
    intent: Terminate a subscription early
    question: How do I end a subscription before its term?
  phrasing_ops: 7
  slug: stackit-consumers-api
- baseURL: https://cost.api.stackit.cloud
  baseurl_source: contract
  description: The Costs API from STACKIT — 3 operation(s) for costs.
  name: STACKIT Costs API
  phrasing_intents:
  - id: ListCostsForCustomer
    intent: Get total costs for all projects
    question: How much did my customer account spend across all projects?
  - id: ListCostsForReseller
    intent: Get costs for all sub-customers
    question: How do I see costs for every sub-customer under my reseller account?
  - id: GetCostsForProject
    intent: Get costs for one project
    question: What did a single project cost over a period?
  phrasing_ops: 3
  slug: stackit-costs-api
- baseURL: https://resource-manager.api.stackit.cloud
  baseurl_source: contract
  description: The Folders API from STACKIT — 7 operation(s) for folders.
  name: STACKIT Folders API
  phrasing_intents:
  - id: ListFolders
    intent: List folders a user belongs to
    question: Which folders am I a member of?
  - id: CreateFolder
    intent: Create a folder
    question: How do I create a folder inside an organization or another folder?
  - id: DeleteFolder
    intent: Delete a folder
    question: How do I delete a folder?
  - id: GetFolderDetails
    intent: Get a folder's details
    question: What are the details of a folder, including its parent hierarchy?
  - id: PartialUpdateFolder
    intent: Rename or move a folder
    question: Can I rename a folder or move it under a different parent?
  - id: DeleteFolderLabels
    intent: Remove labels from a folder
    question: How do I remove labels from a folder?
  - id: delete-folder-telemetry-link
    intent: Delete a folder's telemetry link
    question: How do I remove the Telemetry Link from a folder?
  - id: get-folder-telemetry-link
    intent: Get a folder's telemetry link
    question: What telemetry link is configured for a folder in a region?
  phrasing_ops: 14
  slug: stackit-folders-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Keypairs API from STACKIT — 4 operation(s) for keypairs.
  name: STACKIT Keypairs API
  phrasing_intents:
  - id: ListKeyPairs
    intent: List SSH keypairs (v1)
    question: Which SSH keypairs have I uploaded to my account?
  - id: CreateKeyPair
    intent: Import an SSH public key (v1)
    question: How do I upload a public SSH key to my account?
  - id: DeleteKeyPair
    intent: Delete an SSH keypair (v1)
    question: Can I remove an old SSH keypair from my account?
  - id: GetKeyPair
    intent: Get an SSH keypair (v1)
    question: What fingerprint and type does one of my keypairs have?
  - id: UpdateKeyPair
    intent: Update labels on an SSH keypair (v1)
    question: Can I retag an existing keypair without re-importing it?
  - id: getV2Keypairs
    intent: List SSH keypairs (v2)
    question: Which SSH keypairs exist in the v2 API?
  - id: postV2Keypairs
    intent: Import an SSH public key (v2)
    question: How do I upload a public SSH key with the v2 API?
  - id: deleteV2KeypairsByKeypairName
    intent: Delete an SSH keypair (v2)
    question: Can I remove a keypair with the v2 API?
  phrasing_ops: 10
  slug: stackit-keypairs-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 1
  description: The Marketing API from STACKIT — 1 operation(s) for marketing.
  name: STACKIT Marketing API
  phrasing_intents:
  - id: listMarketingData
    intent: List marketing materials for products
    question: Can I get the marketing materials for one product in a given language?
  phrasing_ops: 1
  slug: stackit-marketing-api
- baseURL: https://authorization.api.stackit.cloud
  baseurl_source: contract
  description: The Members API from STACKIT — 3 operation(s) for members.
  name: STACKIT Members API
  phrasing_intents:
  - id: AddMembers
    intent: Add members to a resource
    question: How do I add several people to a project or service with roles?
  - id: RemoveMembers
    intent: Remove members from a resource
    question: How do I take roles away from people on a resource?
  - id: ListMembers
    intent: List members of a resource
    question: Who has access to a given resource?
  phrasing_ops: 3
  slug: stackit-members-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Networks API from STACKIT — 2 operation(s) for networks.
  name: STACKIT Networks API
  phrasing_intents:
  - id: ListPublicIPRanges
    intent: List public IP ranges (v1)
    question: Which public IP ranges does STACKIT use for its network?
  - id: getV2NetworksPublicIpRanges
    intent: List public IP ranges (v2)
    question: What are the public IP ranges in the v2 network API?
  phrasing_ops: 2
  slug: stackit-networks-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Organizations API from STACKIT — 29 operation(s) for organizations.
  name: STACKIT Organizations API
  phrasing_intents:
  - id: ListNetworkAreas
    intent: List network areas in an organization (v1)
    question: Which network areas exist in my organization?
  - id: CreateNetworkArea
    intent: Create a network area (v1)
    question: How do I create a new network area in an organization?
  - id: DeleteNetworkArea
    intent: Delete a network area (v1)
    question: How do I delete a v1 network area?
  - id: GetNetworkArea
    intent: Get a network area (v1)
    question: What are the details of a v1 network area?
  - id: PartialUpdateNetworkArea
    intent: Update a network area (v1)
    question: Can I rename a v1 network area?
  - id: ListNetworkAreaRanges
    intent: List network ranges in a network area
    question: Which subnets are defined in a network area?
  - id: CreateNetworkAreaRange
    intent: Add an IP range to a network area (v1)
    question: How do I add an IPv4 range to a v1 network area?
  - id: DeleteNetworkAreaRange
    intent: Delete a network range (v1)
    question: How do I delete a v1 network range?
  phrasing_ops: 59
  slug: stackit-organizations-api
- baseURL: https://authorization.api.stackit.cloud
  baseurl_source: contract
  description: The Permissions API from STACKIT — 1 operation(s) for permissions.
  name: STACKIT Permissions API
  phrasing_intents:
  - id: ListPermissions
    intent: List available permissions
    question: Which permissions can I assign to roles?
  phrasing_ops: 1
  slug: stackit-permissions-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: The Plans API from STACKIT — 1 operation(s) for plans.
  name: STACKIT Plans API
  phrasing_intents:
  - id: ListPlans
    intent: List load balancer service plans
    question: Which load balancer service plans are available for my project?
  phrasing_ops: 1
  slug: stackit-plans-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 1
  description: The Products API from STACKIT — 5 operation(s) for products.
  name: STACKIT Products API
  phrasing_intents:
  - id: listProducts
    intent: List all products
    question: Which products are available to the public?
  - id: getProduct
    intent: Get a product by ID
    question: How do I look up one product's details?
  - id: getProductMarketingData
    intent: Get a product's marketing data
    question: Where do I get the marketing description of a product?
  - id: listProductSKUs
    intent: List a product's SKUs
    question: What SKUs does a product offer?
  - id: listProductSTAXSKUs
    intent: List a product's STACKIT:X SKUs
    question: Which STACKIT:X SKUs does a product have?
  phrasing_ops: 5
  slug: stackit-products-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Project API from STACKIT — 22 operation(s) for project.
  name: STACKIT Project API
  phrasing_intents:
  - id: DisableService
    intent: Delete a project
    question: How do I delete a project?
  - id: GetServiceStatus
    intent: Get a project's details
    question: What are the details of a STACKIT project?
  - id: EnableService
    intent: Create a project
    question: How do I create a new project?
  - id: UpdateService
    intent: Update a project's labels
    question: How do I change the labels on a project?
  - id: CreateAccessKey
    intent: Create an access key for a project
    question: How do I generate an access key for my project?
  - id: DeleteAccessKey
    intent: Delete an access key from a project
    question: How do I revoke an access key from my project?
  - id: ListAccessKeys
    intent: List a project's access keys
    question: Which access keys exist for my project?
  - id: DeleteBucket
    intent: Delete a bucket from a project
    question: How do I delete a bucket from my project?
  phrasing_ops: 42
  slug: stackit-project-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Projects API from STACKIT — 461 operation(s) for projects.
  name: STACKIT Projects API
  slug: stackit-projects-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Provider Options API from STACKIT — 1 operation(s) for provider options.
  name: STACKIT Provider Options API
  phrasing_intents:
  - id: ListProviderOptions
    intent: List supported Kubernetes versions and machine types
    question: Which Kubernetes versions can I choose when creating a cluster?
  phrasing_ops: 1
  slug: stackit-provider-options-api
- baseURL: https://alb.api.stackit.cloud
  baseurl_source: declared
  description: The Regions API from STACKIT — 9 operation(s) for regions.
  name: STACKIT Regions API
  phrasing_intents:
  - id: ListPlans
    intent: List service plans for a region
    question: Which service plans are available in a region?
  - id: ListAvailabilityZones
    intent: List availability zones in a region
    question: What availability zones exist in a region?
  - id: GetChatModel
    intent: Get details of a chat model
    question: What are the details of a specific chat model?
  - id: GetEmbeddingModel
    intent: Get details of an embedding model
    question: What are the details of a specific embedding model?
  - id: ListModels
    intent: List shared models in a region
    question: Which shared models are available in a region?
  - id: DisableLock
    intent: Remove a project's lock
    question: How do I clean up a project's lock so it can be deleted?
  - id: GetLock
    intent: Get a project's lock status
    question: Is a project locked against accidental deletion?
  - id: EnableLock
    intent: Lock a project
    question: How do I prevent accidental deletion of a project?
  phrasing_ops: 11
  slug: stackit-regions-api
- baseURL: https://sfs.api.stackit.cloud
  baseurl_source: contract
  description: The ResourcePoolPerformanceClasses API from STACKIT — 1 operation(s) for resourcepoolperformanceclasses.
  name: STACKIT Resource Pool Performance Classes API
  phrasing_intents:
  - id: ListPerformanceClasses
    intent: List resource pool performance classes
    question: Which performance classes can I use for a resource pool?
  phrasing_ops: 1
  slug: stackit-resourcepoolperformanceclasses-api
- baseURL: https://authorization.api.stackit.cloud
  baseurl_source: contract
  description: The Roles API from STACKIT — 2 operation(s) for roles.
  name: STACKIT Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List roles and permissions on a resource
    question: Which roles and permissions are assigned to a project or user?
  - id: AddRole
    intent: Add a custom role to a resource
    question: How do I add a new role with specific permissions to a project?
  - id: DeleteRole
    intent: Delete a custom role from a resource
    question: How do I remove a custom role from a project?
  - id: GetRole
    intent: Get a custom role on a resource
    question: What permissions does a specific custom role grant?
  - id: UpdateRole
    intent: Update a custom role on a resource
    question: How do I change the permissions of an existing custom role?
  phrasing_ops: 5
  slug: stackit-roles-api
- baseURL: https://service-account.api.stackit.cloud
  baseurl_source: contract
  description: The Service Accounts API from STACKIT — 1 operation(s) for service accounts.
  name: STACKIT Service Accounts API
  phrasing_intents:
  - id: GetJWKS
    intent: Get a service account's public key set
    question: Where do I get the public keys for a service account to verify its tokens?
  phrasing_ops: 1
  slug: stackit-service-accounts-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 0
  description: The Skus API from STACKIT — 3 operation(s) for skus.
  name: STACKIT Skus API
  phrasing_intents:
  - id: listSKUs
    intent: List all public SKUs
    question: Which SKUs are available for public purchase?
  - id: searchSKUs
    intent: Search SKUs with a JSON body
    question: How do I find a storage SKU by its storage class and region?
  - id: getSKU
    intent: Get a SKU by ID
    question: What are the details of one SKU?
  phrasing_ops: 3
  slug: stackit-skus-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 0
  description: The Stackitx API from STACKIT — 2 operation(s) for stackitx.
  name: STACKIT Stackitx API
  phrasing_intents:
  - id: listSTAXSKUs
    intent: List STACKIT:X SKUs
    question: Which STACKIT:X SKUs are available to buy?
  - id: getSTAXSKU
    intent: Get a STACKIT:X SKU
    question: What does one STACKIT:X SKU offer?
  phrasing_ops: 2
  slug: stackit-stackitx-api
- baseURL: https://service-account.api.stackit.cloud
  baseurl_source: contract
  description: The Token API from STACKIT — 1 operation(s) for token.
  name: STACKIT Token API
  phrasing_intents:
  - id: CreateShortLivedAccessToken
    intent: Request a short-lived API access token
    question: How do I get a short-lived access token for the API?
  phrasing_ops: 1
  slug: stackit-token-api
- baseURL: https://authorization.api.stackit.cloud
  baseurl_source: contract
  description: The Users API from STACKIT — 2 operation(s) for users.
  name: STACKIT Users API
  phrasing_intents:
  - id: ListUserMemberships
    intent: List a user's memberships
    question: Which projects, folders and organizations is a user a member of?
  - id: ListUserPermissions
    intent: List a user's permissions
    question: What permissions does a user have across my resources?
  phrasing_ops: 2
  slug: stackit-users-api
- baseURL: https://alb-waf.api.stackit.cloud
  baseurl_source: contract
  description: The V1alpha API from STACKIT — 51 operation(s) for v1alpha.
  name: STACKIT V1alpha API
  phrasing_intents:
  - id: ListCoreRuleSets
    intent: List core rule sets in a region
    question: Which core rule sets are configured for WAF in my project?
  - id: DeleteCoreRuleSet
    intent: Delete a core rule set
    question: Can I delete a core rule set that a WAF still references?
  - id: GetCoreRuleSet
    intent: Get a core rule set
    question: What rules does a specific core rule set contain?
  - id: GetQuota
    intent: Check WAF resource quotas
    question: What WAF resource quotas are set for my project?
  - id: ListRules
    intent: List rule configurations
    question: Which rule configurations exist in my project?
  - id: DeleteRules
    intent: Delete a rule configuration
    question: Can I delete a rule that a WAF still references?
  - id: GetRules
    intent: Get a rule configuration
    question: What does a particular rule configuration contain?
  - id: ListWAF
    intent: List WAF configurations
    question: Which WAF configurations exist in my project?
  phrasing_ops: 92
  slug: stackit-v1alpha-api
- baseURL: https://vpn.api.stackit.cloud
  baseurl_source: contract
  description: The V1alpha1 API from STACKIT — 8 operation(s) for v1alpha1.
  name: STACKIT V1alpha1 API
  phrasing_intents:
  - id: ListGateways
    intent: List VPN gateways in a region
    question: Which VPN gateways exist in my project's region?
  - id: CreateGateway
    intent: Create a VPN gateway
    question: How do I provision a new IPsec VPN gateway?
  - id: DeleteGateway
    intent: Delete a VPN gateway
    question: How do I remove a VPN gateway and all its connections?
  - id: GetGateway
    intent: Get a VPN gateway's details
    question: What are the configuration details of one VPN gateway?
  - id: UpdateGateway
    intent: Update a VPN gateway's configuration
    question: Can I change the availability zones of an existing gateway?
  - id: ListGatewayConnections
    intent: List connections on a VPN gateway
    question: Which tunnels are attached to a particular gateway?
  - id: CreateGatewayConnection
    intent: Create a tunnel on a VPN gateway
    question: How do I add a new IPsec tunnel to an existing gateway?
  - id: DeleteGatewayConnection
    intent: Delete a tunnel from a VPN gateway
    question: How do I detach a tunnel from an existing gateway?
  phrasing_ops: 14
  slug: stackit-v1alpha1-api
- baseURL: https://alb-waf.api.stackit.cloud
  baseurl_source: contract
  description: The V1beta API from STACKIT — 69 operation(s) for v1beta.
  name: STACKIT V1beta API
  slug: stackit-v1beta-api
- baseURL: https://edge.api.stackit.cloud
  baseurl_source: contract
  description: The V1beta1 API from STACKIT — 17 operation(s) for v1beta1.
  name: STACKIT V1beta1 API
  phrasing_intents:
  - id: list-compatible-kubernetes-releases
    intent: List Kubernetes releases compatible with a Talos version
    question: Which Kubernetes versions work with a given Talos release?
  - id: list-plans-project
    intent: List service plans available to a project
    question: What service plans can I choose from for my project?
  - id: ListInstances
    intent: List instances in a project and region
    question: What instances exist in my project within a region?
  - id: CreateInstance
    intent: Create an instance in a project and region
    question: How do I create a new instance in my project?
  - id: delete-instance
    intent: Delete an instance
    question: How do I delete an instance I no longer need?
  - id: get-instance
    intent: Get an instance's details
    question: What are the details of a specific instance?
  - id: update-instance
    intent: Update an instance by ID
    question: How do I change the plan or description of an edge instance using its full ID?
  - id: get-kubeconfig-by-instance-id
    intent: Get a kubeconfig for an instance
    question: How do I get a kubeconfig to access an instance's cluster?
  phrasing_ops: 28
  slug: stackit-v1beta1-api
- baseURL: https://iaas.api.stackit.cloud
  baseurl_source: contract
  description: The V2alpha1 API from STACKIT — 22 operation(s) for v2alpha1.
  name: STACKIT V2alpha1 API
  phrasing_intents:
  - id: ListRoutingTablesOfArea
    intent: List routing tables in a network area
    question: Which routing tables exist in my network area?
  - id: AddRoutingTableToArea
    intent: Create a routing table in a network area
    question: How do I add a new routing table to a network area?
  - id: DeleteRoutingTableFromArea
    intent: Delete a routing table from a network area
    question: How do I remove a routing table from a network area?
  - id: GetRoutingTableOfArea
    intent: Get a routing table in a network area
    question: What are the settings of one routing table in a network area?
  - id: UpdateRoutingTableOfArea
    intent: Update a routing table in a network area
    question: Can I change the dynamic routes on a network area routing table?
  - id: ListAllRoutesOfRoutingTable
    intent: List all routes in a routing table
    question: What routes does a routing table contain, including system and dynamic ones?
  - id: ListNetworksOfRoutingTable
    intent: List networks in a routing table
    question: Which networks are attached to a routing table?
  - id: ListRoutesOfRoutingTable
    intent: List routes in a routing table
    question: What routes are defined in a network area's routing table?
  phrasing_ops: 46
  slug: stackit-v2alpha1-api
- baseURL: https://run-command.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 1
  description: The V2beta API from STACKIT — 4 operation(s) for v2beta.
  name: STACKIT V2beta API
  phrasing_intents:
  - id: ListCommandTemplates
    intent: List command templates
    question: What command templates are available for a server?
  - id: GetCommandTemplate
    intent: Get a command template
    question: What does a specific command template contain?
  - id: ListCommands
    intent: List commands sent to a server
    question: Which commands have been sent to a server?
  - id: CreateCommand
    intent: Send a command to a server
    question: How do I run a command on a server?
  - id: GetCommand
    intent: Get a command sent to a server
    question: What are the details of a command I sent?
  phrasing_ops: 5
  slug: stackit-v2beta-api
- baseURL: https://iaas.api.stackit.cloud
  baseurl_source: contract
  description: The V2beta1 API from STACKIT — 72 operation(s) for v2beta1.
  name: STACKIT V2beta1 API
  slug: stackit-v2beta1-api
- baseURL: https://pim.api.stackit.cloud
  baseurl_source: contract
  conformant_ops: 0
  description: The V3alpha1 API from STACKIT — 32 operation(s) for v3alpha1.
  name: STACKIT V3alpha1 API
  phrasing_intents:
  - id: ListCategories
    intent: List product categories
    question: What product categories are available to list?
  - id: GetCategory
    intent: Get a product category
    question: How do I look up one product category by ID?
  - id: ListMarketingData
    intent: List marketing materials for all products
    question: Where can I find marketing materials for every product?
  - id: ListProducts
    intent: List products
    question: Which products are available to list?
  - id: GetProduct
    intent: Look up a product by its ID
    question: How do I look up a product when I know its ID?
  - id: GetMarketingData
    intent: Get marketing data for a product
    question: How do I get the marketing data for one product?
  - id: ListSKUs
    intent: List SKUs
    question: Which SKUs are available to list?
  - id: GetSKU
    intent: Get an SKU
    question: How do I look up one SKU by ID?
  phrasing_ops: 45
  slug: stackit-v3alpha1-api
- baseURL: https://postgres-flex-service.api.stackit.cloud
  baseurl_source: contract
  description: The V3beta1 API from STACKIT — 22 operation(s) for v3beta1.
  name: STACKIT V3beta1 API
  phrasing_intents:
  - id: ListFlavors
    intent: List available database flavors
    question: Which database flavors can I choose from in a region?
  - id: ListInstances
    intent: List database instances in a region
    question: Which PostgreSQL instances exist in my project?
  - id: CreateInstance
    intent: Create a PostgreSQL instance
    question: How do I spin up a new PostgreSQL database instance?
  - id: DeleteInstance
    intent: Delete a PostgreSQL instance
    question: How do I delete a database instance?
  - id: GetInstance
    intent: Get a database instance
    question: What are the details of one PostgreSQL instance?
  - id: PartialUpdateInstance
    intent: Change some settings on a PostgreSQL instance
    question: Can I change just the backup schedule on an instance without replacing it?
  - id: UpdateInstance
    intent: Replace a PostgreSQL instance's settings
    question: How do I change the version or storage on an existing instance?
  - id: ListBackups
    intent: List backups of a database instance
    question: What backups exist for my PostgreSQL instance?
  phrasing_ops: 35
  slug: stackit-v3beta1-api
- baseURL: https://mssql-flex-service.api.stackit.cloud
  baseurl_source: contract
  description: The V3beta2 API from STACKIT — 20 operation(s) for v3beta2.
  name: STACKIT V3beta2 API
  phrasing_intents:
  - id: ListFlavors
    intent: List SQL Server flavors available in a region
    question: Which SQL Server instance flavors can I choose from in a region?
  - id: ListInstances
    intent: List SQL Server instances in a region
    question: Which SQL Server instances exist in my project and region?
  - id: CreateInstance
    intent: Create a SQL Server instance
    question: How do I spin up a new SQL Server database instance?
  - id: DeleteInstance
    intent: Delete a SQL Server instance
    question: How do I delete a SQL Server instance I no longer need?
  - id: GetInstance
    intent: Get a SQL Server instance
    question: How do I look up the details of one SQL Server instance?
  - id: PartialUpdateInstance
    intent: Change some settings on a SQL Server instance
    question: Can I change just the backup schedule or storage on an existing instance?
  - id: UpdateInstance
    intent: Replace a SQL Server instance's settings
    question: How do I change the SQL Server version or storage on an existing instance?
  - id: ListBackups
    intent: List backups of a SQL Server instance
    question: What backups exist for my SQL Server instance?
  phrasing_ops: 28
  slug: stackit-v3beta2-api
- baseURL: https://stackit-marketplace.api.stackit.cloud
  baseurl_source: contract
  description: The Vendors API from STACKIT — 6 operation(s) for vendors.
  name: STACKIT Vendors API
  phrasing_intents:
  - id: vendors-subscriptions-list-by-organization
    intent: List an organization's subscriptions
    question: Which subscriptions does an organization have across all its projects?
  - id: ResolveCustomer
    intent: Resolve a customer from a token
    question: How do I exchange an opaque token for a customer's subscription details?
  - id: vendors-subscriptions-list-by-project
    intent: List a project's subscriptions
    question: What subscriptions does a project have?
  - id: vendors-subscriptions-get
    intent: Get a subscription
    question: How do I look up one subscription by ID?
  - id: ApproveSubscription
    intent: Approve a pending subscription
    question: How do I approve a pending subscription?
  - id: vendors-subscriptions-reject
    intent: Reject a subscription
    question: How do I reject a subscription that is still pending?
  phrasing_ops: 6
  slug: stackit-vendors-api
artifact_total: 233
common:
- group: agent
  href: https://artifacts.apis.io/stackit/agentic-access/stackit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackit-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stackit/plans/stackit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackit/rules/stackit-rules.yml
  title: ''
  type: Spectral
  url: rules/stackit-rules.yml
- group: design
  href: https://artifacts.apis.io/stackit/json-ld/stackit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackit-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackit/vocabulary/stackit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stackit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackit/data-model/stackit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackit-data-model.yml
- group: build
  href: https://artifacts.apis.io/stackit/cli/stackit-cli.yml
  title: ''
  type: CLI
  url: cli/stackit-cli.yml
- group: design
  href: https://artifacts.apis.io/stackit/conventions/stackit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stackit-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stackit/authentication/stackit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackit-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stackit.cloud/
- group: design
  href: https://artifacts.apis.io/stackit/lifecycle/stackit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stackit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stackit/errors/stackit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackit/conformance/stackit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackit-conformance.yml
- group: other
  href: https://artifacts.apis.io/stackit/overlays/stackit-alb-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stackit-alb-overlay.yaml
- group: other
  href: https://artifacts.apis.io/stackit/hosts/stackit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackit-hosts.yml
- group: build
  href: https://artifacts.apis.io/stackit/packages/stackit-packages.yml
  title: ''
  type: SDKs
  url: packages/stackit-packages.yml
- group: build
  href: https://artifacts.apis.io/stackit/packages/stackit-packages.yml
  title: ''
  type: Packages
  url: packages/stackit-packages.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/stackitcloud/stackit-api-specifications
- group: auth
  href: https://artifacts.apis.io/stackit/security/stackit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stackit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stackit/security/stackit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackit.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stackit.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.stackit.cloud/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stackit.cloud/platform/getting-started/
- group: start
  title: ''
  type: Portal
  url: https://portal.stackit.cloud/
- group: operate
  title: ''
  type: Support
  url: https://stackit.com/en/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.stackit.cloud/servicedesk/customer/portal/3
- group: company
  title: ''
  type: Newsroom
  url: https://stackit.com/en/news
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.stackit.cloud/de/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackitcloud
- group: commercial
  title: ''
  type: Pricing
  url: https://stackit.com/en/prices
- group: auth
  title: ''
  type: Security
  url: https://stackit.com/en/products/security
- group: auth
  title: ''
  type: Compliance
  url: https://stackit.com/en/compliance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackit.com/en/gtc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackit.com/en/data-protection-notice
- group: other
  title: ''
  type: Imprint
  url: https://stackit.com/en/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://de.linkedin.com/company/stackit-cloud-colocation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCrlj8jX00GYQYJO5Wnal6Bw
- group: other
  href: https://artifacts.apis.io/stackit/privacy/stackit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackit-privacy-policy.yml
created: '2026-10-18'
description: STACKIT is the sovereign cloud and colocation provider of the Schwarz Group (operated by Schwarz Digits Cloud GmbH & Co. KG, Germany). It offers scalable, GDPR-compliant cloud services hosted in Europe -- compute, Kubernetes, storage, databases, networking, security (KMS, Secrets Manager), data and AI -- managed through the STACKIT Portal, documented at docs.stackit.cloud, with REST API reference at docs.api.stackit.cloud and open source code published in the stackitcloud GitHub organization.
finops:
- has_sources: true
  method: derived
  name: STACKIT Finops
  primary_unit: ''
  service_category: ''
  slug: stackit-finops
  template: true
image: https://schwarz-cms.object.storage.eu01.onstackit.cloud/schwarz/images/_aliases/16_9_md_8_def/6/8/7/1/1881786-1-ger-DE/54f36666cd7a-Online-Website-Hero-Banner.png
json_schemas:
- name: accessPolicy
  property_count: 4
  slug: stackit-access-policy
- name: accessToken
  property_count: 9
  slug: stackit-access-token
- name: AddCustomRoleResponse
  property_count: 3
  slug: stackit-add-custom-role-response
- name: AddRolePayload
  property_count: 3
  slug: stackit-add-role-payload
- name: Application
  property_count: 11
  slug: stackit-application
- name: Approle
  property_count: 5
  slug: stackit-approle
- name: ApproveSubscriptionPayload
  property_count: 1
  slug: stackit-approve-subscription-payload
- name: ArtifactoryList
  property_count: 2
  slug: stackit-artifactory-list
- name: Artifactory
  property_count: 7
  slug: stackit-artifactory
- name: Authentication
  property_count: 10
  slug: stackit-authentication
- name: AvailabilityZoneListResponse
  property_count: 1
  slug: stackit-availability-zone-list-response
- name: CloneZonePayload
  property_count: 4
  slug: stackit-clone-zone-payload
- name: CommandDetails
  property_count: 9
  slug: stackit-command-details
- name: CommandTemplateResponse
  property_count: 1
  slug: stackit-command-template-response
- name: CommandTemplateSchema
  property_count: 5
  slug: stackit-command-template-schema
- name: consumers-subscriptions-createPayload
  property_count: 3
  slug: stackit-consumers-subscriptions-create-payload
- name: CreateAccessKeyResponse
  property_count: 6
  slug: stackit-create-access-key-response
- name: CreateAccessTokenPayload
  property_count: 4
  slug: stackit-create-access-token-payload
- name: CreateAlertConfigReceiverPayload
  property_count: 4
  slug: stackit-create-alert-config-receiver-payload
- name: CreateAlertConfigRoutePayload
  property_count: 10
  slug: stackit-create-alert-config-route-payload
- name: CreateApplicationPayload
  property_count: 11
  slug: stackit-create-application-payload
- name: CreateArtifactoryPayload
  property_count: 2
  slug: stackit-create-artifactory-payload
- name: CreateCertificatePayload
  property_count: 6
  slug: stackit-create-certificate-payload
- name: CreateCommandPayload
  property_count: 2
  slug: stackit-create-command-payload
- name: CreateDistributionPayload
  property_count: 16
  slug: stackit-create-distribution-payload
- name: create-dremio-instancePayload
  property_count: 4
  slug: stackit-create-dremio-instance-payload
- name: create-dremio-userPayload
  property_count: 6
  slug: stackit-create-dremio-user-payload
- name: CreateEnvironmentPayload
  property_count: 5
  slug: stackit-create-environment-payload
- name: CreateFunctionPayload
  property_count: 9
  slug: stackit-create-function-payload
- name: createFunctionRevisionPayload
  property_count: 15
  slug: stackit-create-function-revision-payload
- name: CreateImagePayload
  property_count: 17
  slug: stackit-create-image-payload
- name: CreateInstancePayload
  property_count: 3
  slug: stackit-create-instance-payload
- name: CreateInstanceTokenPayload
  property_count: 4
  slug: stackit-create-instance-token-payload
- name: create-intake-userPayload
  property_count: 5
  slug: stackit-create-intake-user-payload
- name: CreateKeyPairPayload
  property_count: 6
  slug: stackit-create-key-pair-payload
- name: CreateKeyPayload
  property_count: 7
  slug: stackit-create-key-payload
- name: CreateLoadBalancerPayload
  property_count: 16
  slug: stackit-create-load-balancer-payload
- name: CreateLogsInstancePayload
  property_count: 4
  slug: stackit-create-logs-instance-payload
- name: CreateNicPayload
  property_count: 16
  slug: stackit-create-nic-payload
- name: CreatePullCredentialPayload
  property_count: 6
  slug: stackit-create-pull-credential-payload
- name: CreateRecordSetPayload
  property_count: 5
  slug: stackit-create-record-set-payload
- name: CreateScrapeConfigPayload
  property_count: 16
  slug: stackit-create-scrape-config-payload
- name: TokenRequestBody
  property_count: 3
  slug: stackit-create-short-lived-access-token-payload
- name: TokenResponseBody
  property_count: 5
  slug: stackit-create-short-lived-access-token-response
- name: create-subscriptionPayload
  property_count: 4
  slug: stackit-create-subscription-payload
- name: CreateTokenPayload
  property_count: 4
  slug: stackit-create-token-payload
- name: create-topicPayload
  property_count: 4
  slug: stackit-create-topic-payload
- name: CreateUserPayload
  property_count: 3
  slug: stackit-create-user-payload
- name: CreateWAFPayload
  property_count: 6
  slug: stackit-create-wafpayload
- name: CreateWrappingKeyPayload
  property_count: 6
  slug: stackit-create-wrapping-key-payload
- name: CreateZonePayload
  property_count: 15
  slug: stackit-create-zone-payload
- name: DefaultRetentionResponse
  property_count: 4
  slug: stackit-default-retention-response
- name: DeleteAccessKeyResponse
  property_count: 2
  slug: stackit-delete-access-key-response
- name: DeleteCertificateResponse
  property_count: 0
  slug: stackit-delete-certificate-response
- name: DeleteCredentialsGroupResponse
  property_count: 2
  slug: stackit-delete-credentials-group-response
- name: DeleteIPListResponse
  property_count: 0
  slug: stackit-delete-iplist-response
- name: dremioResponse
  property_count: 9
  slug: stackit-dremio-response
- name: dremioUserResponse
  property_count: 9
  slug: stackit-dremio-user-response
- name: Environment
  property_count: 5
  slug: stackit-environment
- name: Function
  property_count: 9
  slug: stackit-function
- name: GetCacheInfoResponse
  property_count: 2
  slug: stackit-get-cache-info-response
- name: GetCertificateResponse
  property_count: 7
  slug: stackit-get-certificate-response
- name: GetChatModelResponse
  property_count: 2
  slug: stackit-get-chat-model-response
- name: GetCommandsResponse
  property_count: 1
  slug: stackit-get-commands-response
- name: GetCustomDomainResponse
  property_count: 2
  slug: stackit-get-custom-domain-response
- name: GetEmbeddingsModelResp
  property_count: 2
  slug: stackit-get-embeddings-model-resp
- name: GetFolderDetailsResponse
  property_count: 8
  slug: stackit-get-folder-details-response
- name: GetInstanceResponse
  property_count: 13
  slug: stackit-get-instance-response
- name: GetIPListResponse
  property_count: 5
  slug: stackit-get-iplist-response
- name: GetLogsSearchFiltersResponse
  property_count: 4
  slug: stackit-get-logs-search-filters-response
- name: GetManagedRuleSetResponse
  property_count: 5
  slug: stackit-get-managed-rule-set-response
- name: GetMetricsResponse
  property_count: 24
  slug: stackit-get-metrics-response
- name: GetProjectDetailsResponse
  property_count: 9
  slug: stackit-get-project-response
- name: GetQuotaResponse
  property_count: 6
  slug: stackit-get-quota-response
- name: GetUpdatesResponse
  property_count: 2
  slug: stackit-get-updates-response
- name: GetVolumeTemplateResponse
  property_count: 6
  slug: stackit-get-volume-template-response
- name: GetWAFResponse
  property_count: 5
  slug: stackit-get-wafresponse
- name: Image
  property_count: 17
  slug: stackit-image
- name: instanceList
  property_count: 1
  slug: stackit-instance-list
- name: instance
  property_count: 8
  slug: stackit-instance
- name: intakeResponse
  property_count: 13
  slug: stackit-intake-response
- name: intakeRunnerResponse
  property_count: 9
  slug: stackit-intake-runner-response
- name: intakeUserResponse
  property_count: 9
  slug: stackit-intake-user-response
- name: GetJWKResponseBody
  property_count: 1
  slug: stackit-jwks
- name: KeyPairListResponse
  property_count: 1
  slug: stackit-key-pair-list-response
- name: keyRing
  property_count: 5
  slug: stackit-key-ring
- name: key
  property_count: 12
  slug: stackit-key
- name: Keypair
  property_count: 6
  slug: stackit-keypair
- name: kubernetesReleaseList
  property_count: 1
  slug: stackit-kubernetes-release-list
- name: ListApplicationsResponse
  property_count: 1
  slug: stackit-list-applications-response
- name: ListAutomationsResponse
  property_count: 2
  slug: stackit-list-automations-response
- name: ListCertificatesResponse
  property_count: 2
  slug: stackit-list-certificates-response
- name: listDremioUsersResponse
  property_count: 2
  slug: stackit-list-dremio-users-response
- name: ListExecutionsResponse
  property_count: 2
  slug: stackit-list-executions-response
- name: ListFoldersResponse
  property_count: 3
  slug: stackit-list-folders-response
- name: ListInstanceTokensResponse
  property_count: 2
  slug: stackit-list-instance-tokens-response
- name: ListInstancesResponse
  property_count: 2
  slug: stackit-list-instances-response
- name: ListIPListsResponse
  property_count: 1
  slug: stackit-list-iplists-response
- name: ListMembersResponse
  property_count: 3
  slug: stackit-list-members-response
- name: ListModelsResponse
  property_count: 2
  slug: stackit-list-models-response
- name: ListOrganizationsResponse
  property_count: 3
  slug: stackit-list-organizations-response
- name: ListPerformanceClassesResponse
  property_count: 1
  slug: stackit-list-performance-classes-response
- name: ListPermissionsResponse
  property_count: 1
  slug: stackit-list-permissions-response
- name: ListPlansResponse
  property_count: 1
  slug: stackit-list-plans-response
- name: ListTokenResp
  property_count: 2
  slug: stackit-list-token-resp
- name: ListUserMembershipsResponse
  property_count: 1
  slug: stackit-list-user-memberships-response
- name: ListUserPermissionsResponse
  property_count: 1
  slug: stackit-list-user-permissions-response
- name: LoadBalancer
  property_count: 16
  slug: stackit-load-balancer
- name: logsInstance
  property_count: 12
  slug: stackit-logs-instance
- name: marketplace.subscription.v1.ListSubscriptionsResponse
  property_count: 3
  slug: stackit-marketplace-subscription-v1-list-subscriptions-response
- name: marketplace.subscription.v1.SubscriptionRedirect
  property_count: 2
  slug: stackit-marketplace-subscription-v1-subscription-redirect
- name: marketplace.subscription.v1.Subscription
  property_count: 11
  slug: stackit-marketplace-subscription-v1-subscription
- name: MembersResponse
  property_count: 4
  slug: stackit-members-response
- name: MetaInformation
  property_count: 2
  slug: stackit-meta-information
- name: MoveZonePayload
  property_count: 2
  slug: stackit-move-zone-payload
- name: NewCommandResponse
  property_count: 1
  slug: stackit-new-command-response
- name: NIC
  property_count: 16
  slug: stackit-nic
- name: OrgManagerResponse
  property_count: 9
  slug: stackit-org-manager-response
- name: OrgManager
  property_count: 8
  slug: stackit-org-manager
- name: OrganizationResponse
  property_count: 7
  slug: stackit-organization-response
- name: Organization
  property_count: 10
  slug: stackit-organization
- name: PartialUpdateInstancePayload
  property_count: 4
  slug: stackit-partial-update-instance-payload
- name: PartialUpdateInstanceTokenPayload
  property_count: 3
  slug: stackit-partial-update-instance-token-payload
- name: PartialUpdateRecordSetPayload
  property_count: 4
  slug: stackit-partial-update-record-set-payload
- name: PartialUpdateTokenPayload
  property_count: 3
  slug: stackit-partial-update-token-payload
- name: PartialUpdateVolumeAutomationPayload
  property_count: 4
  slug: stackit-partial-update-volume-automation-payload
- name: PartialUpdateZonePayload
  property_count: 12
  slug: stackit-partial-update-zone-payload
- name: PatchArtifactoryPayload
  property_count: 1
  slug: stackit-patch-artifactory-payload
- name: PatchManagedRuleSetPayload
  property_count: 4
  slug: stackit-patch-managed-rule-set-payload
- name: Platforms
  property_count: 6
  slug: stackit-platforms
- name: v3 Project Costs
  property_count: 0
  slug: stackit-project-cost
- name: ProjectResponse
  property_count: 8
  slug: stackit-project
- name: ProjectResponse
  property_count: 3
  slug: stackit-project-status
- name: ProviderOptions
  property_count: 5
  slug: stackit-provider-options
- name: PublicCategory
  property_count: 7
  slug: stackit-public-category
- name: PublicMarketingData
  property_count: 12
  slug: stackit-public-marketing-data
- name: PublicNetworkListResponse
  property_count: 1
  slug: stackit-public-network-list-response
- name: PublicProduct
  property_count: 11
  slug: stackit-public-product
- name: PublicSKU
  property_count: 37
  slug: stackit-public-sku
- name: PullCredential
  property_count: 6
  slug: stackit-pull-credential
- name: PutCustomDomainPayload
  property_count: 2
  slug: stackit-put-custom-domain-payload
- name: PutCustomDomainResponse
  property_count: 2
  slug: stackit-put-custom-domain-response
- name: Quota
  property_count: 12
  slug: stackit-quota
- name: ReplicationAdapterList
  property_count: 2
  slug: stackit-replication-adapter-list
- name: ResolveCustomerPayload
  property_count: 1
  slug: stackit-resolve-customer-payload
- name: Revision
  property_count: 15
  slug: stackit-revision
- name: RolesResponse
  property_count: 3
  slug: stackit-roles-response
- name: Route
  property_count: 6
  slug: stackit-route
- name: searchSKUsPayload
  property_count: 66
  slug: stackit-search-skus-payload
- name: Server
  property_count: 25
  slug: stackit-server
- name: Space
  property_count: 8
  slug: stackit-space
- name: subscriptionResponse
  property_count: 8
  slug: stackit-subscription-response
- name: TargetPool
  property_count: 5
  slug: stackit-target-pool
- name: topicResponse
  property_count: 8
  slug: stackit-topic-response
- name: UpdateAlertConfigRoutePayload
  property_count: 10
  slug: stackit-update-alert-config-route-payload
- name: UpdateAlertConfigsPayload
  property_count: 4
  slug: stackit-update-alert-configs-payload
- name: UpdateApplicationPayload
  property_count: 6
  slug: stackit-update-application-payload
- name: UpdateCustomRuleGroupPayload
  property_count: 4
  slug: stackit-update-custom-rule-group-payload
- name: update-dremio-instancePayload
  property_count: 4
  slug: stackit-update-dremio-instance-payload
- name: update-instance-by-namePayload
  property_count: 2
  slug: stackit-update-instance-by-name-payload
- name: update-instancePayload
  property_count: 2
  slug: stackit-update-instance-payload
- name: update-intakePayload
  property_count: 5
  slug: stackit-update-intake-payload
- name: update-intake-runnerPayload
  property_count: 5
  slug: stackit-update-intake-runner-payload
- name: UpdateKeyPairPayload
  property_count: 1
  slug: stackit-update-key-pair-payload
- name: UpdateLoadBalancerPayload
  property_count: 16
  slug: stackit-update-load-balancer-payload
- name: UpdateLogsInstancePayload
  property_count: 4
  slug: stackit-update-logs-instance-payload
- name: UpdateRolePayload
  property_count: 4
  slug: stackit-update-role-payload
- name: UpdateScrapeConfigPayload
  property_count: 13
  slug: stackit-update-scrape-config-payload
- name: update-subscriptionPayload
  property_count: 4
  slug: stackit-update-subscription-payload
- name: UpdateTargetPoolPayload
  property_count: 5
  slug: stackit-update-target-pool-payload
- name: update-topicPayload
  property_count: 4
  slug: stackit-update-topic-payload
- name: UpdateUpdatesSettingsPayload
  property_count: 1
  slug: stackit-update-updates-settings-payload
- name: UpdateUpdatesSettingsResponse
  property_count: 1
  slug: stackit-update-updates-settings-response
- name: UpdateUserPayload
  property_count: 2
  slug: stackit-update-user-payload
- name: UpdateWAFPayload
  property_count: 6
  slug: stackit-update-wafpayload
- name: UploadIPListPayload
  property_count: 5
  slug: stackit-upload-iplist-payload
- name: User
  property_count: 8
  slug: stackit-user
- name: version
  property_count: 8
  slug: stackit-version
- name: VolumeAutomation
  property_count: 9
  slug: stackit-volume-automation
- name: VolumeExecutionResponse
  property_count: 5
  slug: stackit-volume-execution-response
- name: wrappingKey
  property_count: 12
  slug: stackit-wrapping-key
jsonld:
- class_count: 120
  name: Stackit Context
  property_count: 139
  slug: stackit-context
layout: provider
modified: '2026-10-18'
name: STACKIT
nav: Providers
network: true
overview: 'STACKIT publishes 143 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Availability Zones API, Categories API, Command Templates API, and 33 more. Tagged areas include Company, Cloud Computing, Sovereign Cloud, Infrastructure-as-a-Service, and Kubernetes.


  The STACKIT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  STACKIT''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, developer portal, support, and 33 more developer resources.'
plans:
- name: STACKIT Plans Pricing
  plan_count: 3
  slug: stackit-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: STACKIT Rate Limits
  slug: stackit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: STACKIT API Rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 5
  slug: stackit-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.26
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 2.8
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/stackit/stackit-2026-11-03T143732.png
security:
- kind: authentication
  name: STACKIT Authentication
  slug: stackit-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: STACKIT Domain Security
  slug: stackit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: STACKIT Vulnerability Disclosure
  slug: stackit-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: stackit-create-and-manage-application-load-balancer
  slug: stackit-create-and-manage-application-load-balancer
  url: https://artifacts.apis.io/stackit/skills/stackit-create-and-manage-application-load-balancer.md
- name: stackit-create-project
  slug: stackit-create-project
  url: https://artifacts.apis.io/stackit/skills/stackit-create-project.md
- name: stackit-create-ske-cluster
  slug: stackit-create-ske-cluster
  url: https://artifacts.apis.io/stackit/skills/stackit-create-ske-cluster.md
- name: stackit-manage-dns
  slug: stackit-manage-dns
  url: https://artifacts.apis.io/stackit/skills/stackit-manage-dns.md
- name: stackit-object-storage-bucket
  slug: stackit-object-storage-bucket
  url: https://artifacts.apis.io/stackit/skills/stackit-object-storage-bucket.md
- name: stackit-postgres-flex-instance
  slug: stackit-postgres-flex-instance
  url: https://artifacts.apis.io/stackit/skills/stackit-postgres-flex-instance.md
- name: stackit-provision-server
  slug: stackit-provision-server
  url: https://artifacts.apis.io/stackit/skills/stackit-provision-server.md
slug: stackit
tags:
- Company
- Cloud Computing
- Sovereign Cloud
- Infrastructure-as-a-Service
- Kubernetes
- Data Protection
- Europe
- Colocation
website: https://stackit.com/en
---
