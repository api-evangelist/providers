---
access_model:
  confidence: high
  gated_conflict: 'x-api-posture: private but 64 published API entries'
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: 'Access keys authenticate S3-compatible object storage operations. Each key has an access ID and a secret. Generate access keys via this API or in the console, then use them to sign requests to bucket '
  name: NexGen Cloud Access Keys API
  phrasing_intents:
  - id: listAccessKeysEndpoint
    intent: List object storage access keys
    question: Which access keys exist for my object storage?
  - id: createAccessKeyEndpoint
    intent: Generate an object storage access key
    question: How do I get a new access key for object storage?
  - id: deleteAccessKeyEndpoint
    intent: Remove an object storage access key
    question: How do I revoke an object storage access key?
  phrasing_ops: 3
  slug: nexgen-cloud-access-keys-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Service liveness check for the billing API. Use to confirm the billing service is reachable.
  name: NexGen Cloud Alive API
  phrasing_intents:
  - id: Get_alive
    intent: Check that billing is active
    question: Is my account's billing still active?
  - id: Get_alive_doc
    intent: Get the billing status help doc
    question: Where is the billing status explained?
  phrasing_ops: 2
  slug: nexgen-cloud-alive-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: API keys authenticate requests to the Hyperstack API. Generate keys in the console; each key is server-side and scoped to a specific environment. Rotate keys periodically and revoke any key whose secr
  name: NexGen Cloud API Key API
  phrasing_intents:
  - id: Get_API_Key
    intent: List my API keys
    question: Which API keys have I generated for the Infrahub APIs?
  - id: Generate_API_Key
    intent: Generate a new API key
    question: How do I get a new API key for the Infrahub APIs?
  - id: Update_API_Key
    intent: Rename or redescribe an API key
    question: Can I rename an API key I already have?
  - id: Delete_API_Key
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 4
  slug: nexgen-cloud-api-key-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Bulk role assignments for organization members.
  name: NexGen Cloud Assigning Member Role API
  phrasing_intents:
  - id: Assign_RBAC_Role_to_User
    intent: Assign an RBAC role to a user
    question: How do I give a user a role so they can access certain resources?
  - id: Remove_RBAC_Role_From_User
    intent: Remove an RBAC role from a user
    question: How do I take a role away from a user?
  phrasing_ops: 2
  slug: nexgen-cloud-assigning-member-role-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Auth endpoints manage organization tokens, including changing the active organization on the current token. Use these endpoints when an account spans multiple organizations and you need to scope subse
  name: NexGen Cloud Auth API
  phrasing_intents:
  - id: Get_Authenticated_User
    intent: Get the signed-in user's profile
    question: Who am I signed in as?
  - id: Get_User_MFA_Status
    intent: Check my MFA status
    question: Is multi-factor authentication enabled for my account?
  - id: Disable_MFA
    intent: Turn off my MFA
    question: How do I disable multi-factor authentication on my account?
  - id: Get_User_Organizations
    intent: List the organizations I belong to
    question: Which organizations is my user a member of?
  - id: Change_Organization_for_Token
    intent: Switch the organization on my token
    question: How do I switch which organization my current token is scoped to?
  phrasing_ops: 5
  slug: nexgen-cloud-auth-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: The auto-topup API from NexGen Cloud — 2 operation(s) for auto-topup.
  name: NexGen Cloud Auto Topup API
  phrasing_intents:
  - id: Get_Auto_Top_Up
    intent: Get auto top-up configuration and history
    question: What is my current auto top-up threshold and top-up amount?
  - id: Update_Auto_Top_Up
    intent: Change an existing auto top-up configuration
    question: How do I raise the threshold at which my account gets topped up?
  - id: Create_Auto_Top_Up
    intent: Set up auto top-up with Stripe setup
    question: How do I turn on auto top-up so my account never runs out of credit?
  - id: Disable_Auto_Top_Up
    intent: Turn off auto top-up
    question: How do I stop auto top-up from charging my card automatically?
  - id: Get_auto_top-up_status
    intent: Get auto top-up status and amounts
    question: Is auto top-up active on my account?
  phrasing_ops: 5
  slug: nexgen-cloud-auto-topup-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Pre-trained foundation models available in AI Studio. These endpoints let you list available models, retrieve pricing, and fetch details for a specific base model.
  name: NexGen Cloud Base Models API
  phrasing_intents:
  - id: getBaseModels
    intent: List base models available for inference
    question: Which foundation models can I run inference on?
  - id: getBaseModelPricing
    intent: Get pricing for base models
    question: How much does it cost to run inference on each base model?
  - id: getBaseModel
    intent: Get a base model's details
    question: What context length does a specific base model support?
  phrasing_ops: 3
  slug: nexgen-cloud-base-models-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Beta Access APIs
  name: NexGen Cloud beta access API
  phrasing_intents:
  - id: Get_beta_access_status
    intent: Check my beta access requests
    question: Have I already requested beta access to any program?
  - id: Create_beta_access_request
    intent: Request beta access to a program
    question: How do I apply for beta access to a new program?
  - id: Get_beta_access_requests
    intent: Check a program's beta access status
    question: Has my request for a specific program been approved?
  phrasing_ops: 3
  slug: nexgen-cloud-beta-access-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Billing endpoints expose your account's billing history, current credit balance, payment history, and usage costs. Use these to reconcile spend, build internal cost reports, or trigger alerts when bal
  name: NexGen Cloud Billing API
  phrasing_intents:
  - id: Get_User_Billing_History
    intent: Get my billing history for a billing cycle
    question: How much did I owe for a particular billing cycle?
  - id: List_Bucket_Billing_History
    intent: List billing history for buckets
    question: Which buckets did I use and how much did each cost?
  - id: Get_Bucket_billing_history
    intent: Get billing history for one bucket
    question: How much did a specific bucket cost me?
  - id: Buckets_billing_history_hourly_chart
    intent: Get hourly cost graph for a bucket
    question: Can I see a cost graph for a bucket over time?
  - id: List_Clusters_billing_history
    intent: List billing history for clusters
    question: Which clusters did I use and how much did each cost?
  - id: Get_Cluster_billing_history
    intent: Get a cluster's billing history
    question: How much did a specific cluster cost for the current billing cycle?
  - id: Get_cluster_billing_history_graph
    intent: Get a cluster's hourly cost graph
    question: Can I see a cluster's hourly cost curve for a billing cycle?
  - id: List_billing_contract_history
    intent: List billing history for contracts
    question: Which contracts did I use and how much did each cost?
  phrasing_ops: 40
  slug: nexgen-cloud-billing-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A bucket is an S3-compatible object storage container. Buckets are region-scoped and accessed via standard S3 SDKs once you have access keys. Use these endpoints to list and delete buckets, bucket cre
  name: NexGen Cloud Buckets API
  phrasing_intents:
  - id: listBucketsEndpoint
    intent: List object storage buckets
    question: Which object storage buckets exist in my account?
  - id: retrieveBucketEndpoint
    intent: Get an object storage bucket
    question: How do I check the details of one object storage bucket?
  - id: deleteBucketEndpoint
    intent: Delete an object storage bucket
    question: How do I delete an object storage bucket?
  phrasing_ops: 3
  slug: nexgen-cloud-buckets-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Calculate endpoints return billing-rate breakdowns for specific resources. Provide a resource type and ID to retrieve its hourly cost, including pre- and post-discount components.
  name: NexGen Cloud Calculate API
  phrasing_intents:
  - id: Calculate_resource_billing_rate
    intent: Calculate a resource's hourly billing rate
    question: How much does a specific resource cost per hour?
  phrasing_ops: 1
  slug: nexgen-cloud-calculate-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Webhook callback registrations on virtual machines and volumes for state-change notifications.
  name: NexGen Cloud Callbacks API
  phrasing_intents:
  - id: Attach_callback_to_VM
    intent: Attach a callback URL to a VM
    question: How do I get action events from a virtual machine posted to my own URL?
  - id: Delete_VM_callback
    intent: Delete a VM's callback URL
    question: How do I stop a virtual machine from posting events to my callback URL?
  - id: Update_VM_callback
    intent: Update a VM's callback URL
    question: How do I change the URL a virtual machine posts events to?
  - id: Attach_callback_to_volume
    intent: Attach a callback URL to a volume
    question: How do I get events from a volume posted to my own URL?
  - id: Delete_volume_callback
    intent: Delete a volume's callback URL
    question: How do I stop a volume from posting events to my callback URL?
  - id: Update_volume_callback
    intent: Update a volume's callback URL
    question: How do I change the URL a volume posts events to?
  phrasing_ops: 6
  slug: nexgen-cloud-callbacks-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Cluster Event APIs
  name: NexGen Cloud cluster events API
  phrasing_intents:
  - id: List_cluster_events
    intent: List a cluster's events
    question: What events have happened on a cluster?
  phrasing_ops: 1
  slug: nexgen-cloud-cluster-events-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A cluster is a managed Kubernetes cluster on Hyperstack, control plane + worker nodes preconfigured for GPU workloads. Clusters are region-scoped and can attach data volumes via Container Storage Inte
  name: NexGen Cloud Clusters API
  phrasing_intents:
  - id: List_Clusters
    intent: List clusters
    question: Which Kubernetes clusters do I have in my account?
  - id: Create_Cluster
    intent: Create a Kubernetes cluster
    question: How do I provision a new Kubernetes cluster?
  - id: Get_Cluster_Master_Flavors
    intent: List master flavors for clusters
    question: Which master node flavors can I use for a new Infrahub cluster?
  - id: Fetch_cluster_name_availability
    intent: Check a cluster name is available
    question: Is a cluster name already taken?
  - id: Get_Cluster_Versions
    intent: List Kubernetes versions for clusters
    question: Which Kubernetes versions can I deploy on clusters?
  - id: List_Node_Groups
    intent: List node groups in a cluster
    question: What node groups exist in my cluster?
  - id: Create_Node_Group
    intent: Add a node group to a cluster
    question: How do I add a new node group to a cluster?
  - id: Get_Node_Group
    intent: Get a node group in a cluster
    question: What are the settings of one node group?
  phrasing_ops: 17
  slug: nexgen-cloud-clusters-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Compliance APIs
  name: NexGen Cloud Compliance API
  phrasing_intents:
  - id: Get_compliance
    intent: List GPU compliance limits
    question: What is the RAM, vCPU and disk capacity range for each GPU model?
  - id: Update_compliance
    intent: Update a GPU compliance limit
    question: How do I change the allowed variation range for a GPU model?
  - id: Create_Compliance
    intent: Create a GPU compliance limit
    question: How do I add a new GPU model with its RAM and vCPU limits?
  - id: Delete_compliance
    intent: Delete a GPU compliance limit
    question: How do I remove a GPU model's compliance limits?
  phrasing_ops: 4
  slug: nexgen-cloud-compliance-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Conversation threads and message history for AI Studio chat sessions. These endpoints let you create conversations, send messages, retrieve message history, and delete conversation threads.
  name: NexGen Cloud Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List my conversation threads
    question: Which chat conversations have I saved in AI Studio?
  - id: sendMessage
    intent: Send a message to a conversation
    question: How do I send a message to an existing conversation thread?
  - id: deleteConversation
    intent: Delete a conversation
    question: Can I permanently delete a conversation thread?
  - id: renameConversation
    intent: Rename a conversation
    question: How do I rename a conversation I own?
  - id: getConversationMessages
    intent: List the messages in a conversation
    question: What is the full message history of a conversation?
  - id: uploadImage
    intent: Get a URL to upload an image attachment
    question: How do I attach an image to a message?
  phrasing_ops: 6
  slug: nexgen-cloud-conversations-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Credit endpoints retrieve your account's current credit balance. Credits are consumed by resource usage and replenished via payments or vouchers.
  name: NexGen Cloud Credit API
  phrasing_intents:
  - id: Get_user_credit
    intent: View my organization's credit balance
    question: How much credit does my organization have left?
  phrasing_ops: 1
  slug: nexgen-cloud-credit-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Customer contract endpoints retrieve negotiated pricing terms applied to your account. Contracts override standard pricebook rates for the resources they cover.
  name: NexGen Cloud Customer Contract API
  phrasing_intents:
  - id: List_customer_contracts
    intent: List contracts and their discounts
    question: Which contracts does my account have and what discounts apply to each?
  - id: Retrieve_contract
    intent: Get a contract's details and discount plans
    question: What terms and discount plans apply to a specific contract?
  - id: Get_contract_GPU_allocation_graph
    intent: Get a contract's GPU allocation graph
    question: How has GPU allocation for a contract changed over time?
  phrasing_ops: 3
  slug: nexgen-cloud-customer-contract-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Aggregate account-level metrics for the calling user, VM and resource counts, recent activity.
  name: NexGen Cloud Dashboard API
  phrasing_intents:
  - id: Get_Dashboard
    intent: Get hardware and pricing overview
    question: How much of my active virtual machines, containers and volumes am I using?
  phrasing_ops: 1
  slug: nexgen-cloud-dashboard-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Deployment endpoints manage scripts that run during virtual machine boot to install dependencies, configure services, or prepare GPU workloads. Attach a deployment script to a VM at launch; the script
  name: NexGen Cloud Deployment API
  phrasing_intents:
  - id: List_Deployments
    intent: List deployments in the marketplace
    question: Which deployments are available in the marketplace?
  - id: Start_Deployment
    intent: Deploy a template from the marketplace
    question: How do I deploy a template from the marketplace?
  - id: Get_deployment
    intent: Get a deployment's details
    question: What are the details of one deployment?
  - id: Delete_Deployment
    intent: Delete a deployment
    question: How do I delete a deployment?
  phrasing_ops: 4
  slug: nexgen-cloud-deployment-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: User email preference management
  name: NexGen Cloud Email Opt In Out API
  phrasing_intents:
  - id: Get_email_preferences_for_a_user
    intent: Get my email preference settings
    question: Which email categories am I opted into?
  - id: Toggle_all_optional_email_preferences_for_the_user
    intent: Opt everyone out of optional emails
    question: How do I turn off all optional email categories at once?
  - id: Update_email_preference_for_a_category_by_slug
    intent: Opt a single email category in or out
    question: How do I opt out of one specific email category?
  phrasing_ops: 3
  slug: nexgen-cloud-email-opt-in-out-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: An environment is a logical container for resources within a region. Use environments to separate development, staging, and production resources, or to isolate per-team workloads. Most resource endpoi
  name: NexGen Cloud Environment API
  phrasing_intents:
  - id: List_environments
    intent: List environments
    question: Which environments do I have in InfraHub?
  - id: Create_environment
    intent: Create an environment
    question: How do I create a new environment to organize my resources?
  - id: Fetch_environment_name_availability
    intent: Check an environment name is free
    question: Is the environment name I want already taken?
  - id: Get_environment
    intent: Retrieve an environment
    question: What region and creation date does a specific environment have?
  - id: Update_environment
    intent: Rename an environment
    question: How do I rename an existing environment?
  - id: Delete_environment
    intent: Delete an environment
    question: How do I permanently delete an environment?
  - id: Get_environment_VM_quota
    intent: Get an environment's VM quota
    question: How many VMs can I still deploy in an environment?
  phrasing_ops: 7
  slug: nexgen-cloud-environment-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: FIP exclusion endpoints manage which virtual machines are exempt from automatic floating-IP detachment policies.
  name: NexGen Cloud FIP Exclusions API
  phrasing_intents:
  - id: Check_if_Org_is_Excluded_from_Floating_IP_Detachment
    intent: Check whether an org is excluded from floating IP detachment
    question: Is my organization excluded from floating IP detachment?
  phrasing_ops: 1
  slug: nexgen-cloud-fip-exclusions-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Firewall Attachments APIs
  name: NexGen Cloud Firewall Attachment API
  phrasing_intents:
  - id: Attach_firewall_to_VMs
    intent: Attach a firewall to virtual machines
    question: How do I attach a firewall to several VMs at once?
  phrasing_ops: 1
  slug: nexgen-cloud-firewall-attachment-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: 'A firewall is a set of inbound and outbound rules scoped to an environment. Attach a firewall to one or more virtual machines or Kubernetes clusters to control which network traffic each resource can '
  name: NexGen Cloud Firewalls API
  phrasing_intents:
  - id: List_existing_firewalls
    intent: List firewalls and their rules
    question: Which firewalls exist and what rules do they contain?
  - id: Create_firewall
    intent: Create a firewall
    question: How do I create a firewall to protect my VMs?
  - id: Add_rule_to_firewall
    intent: Add a firewall rule to a firewall
    question: How do I allow SSH traffic into a firewall?
  - id: Delete_rule_from_firewall
    intent: Remove a firewall rule
    question: How do I remove a single rule from a firewall?
  - id: Get_firewall
    intent: Get a firewall's details
    question: What rules are on a particular firewall?
  - id: Delete_existing_firewall
    intent: Delete a firewall
    question: How do I delete a firewall?
  phrasing_ops: 6
  slug: nexgen-cloud-firewalls-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: 'A flavor is a machine type, its CPU count, memory, and GPU configuration. Flavors are region-specific. List flavors before deploying a virtual machine to find one available in your target region with '
  name: NexGen Cloud Flavor API
  phrasing_intents:
  - id: List_Flavors
    intent: List VM hardware flavors
    question: What VM hardware configurations are available for my instances?
  phrasing_ops: 1
  slug: nexgen-cloud-flavor-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A floating IP is a static public IPv4 address that can be assigned to a virtual machine. Floating IPs persist across VM lifecycle events, detach from one VM and reattach to another to keep the address
  name: NexGen Cloud Floating IP API
  phrasing_intents:
  - id: Attach_public_IP_to_VM
    intent: Create and attach a public IP to a VM
    question: How do I make my virtual machine reachable from the internet with a public IP?
  - id: Detach_public_IP_from_VM
    intent: Detach a public IP from a VM
    question: How do I stop a VM from being reachable from the internet by detaching its public IP?
  phrasing_ops: 2
  slug: nexgen-cloud-floating-ip-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: GPU model availability and stock per region.
  name: NexGen Cloud GPU API
  phrasing_intents:
  - id: List_GPUs
    intent: List GPUs available for VMs
    question: Which GPUs can I use when building a custom VM?
  phrasing_ops: 1
  slug: nexgen-cloud-gpu-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Service liveness check for object storage. Use to confirm the object-storage service is reachable.
  name: NexGen Cloud Health API
  phrasing_intents:
  - id: healthzEndpoint
    intent: Check object storage health
    question: Is the object storage up?
  phrasing_ops: 1
  slug: nexgen-cloud-health-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: An image is the operating system disk a virtual machine boots from. Images include Ubuntu, Rocky Linux, and other distributions, with optional pre-installed CUDA or AI/ML frameworks. Images are region
  name: NexGen Cloud Image API
  phrasing_intents:
  - id: Fetch_Image_name_availability
    intent: Check if an image name is available
    question: Is a given image name still available to use?
  - id: List_Images
    intent: List OS images
    question: Which operating system images are available for VMs?
  - id: Get_Image
    intent: Get a private image's details
    question: What are the details of a specific private image?
  - id: Delete_image
    intent: Delete an image permanently
    question: How do I delete an image I no longer need?
  phrasing_ops: 4
  slug: nexgen-cloud-image-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Text-to-image and image-to-image generation. Submit a generation or edit request, then poll the task endpoint to retrieve the resulting image. Use a presigned upload URL to supply a source image for e
  name: NexGen Cloud Image Generation API
  phrasing_intents:
  - id: generateImageFromText
    intent: Generate an image from a text prompt
    question: How do I turn a text description into an image with a text-to-image model?
  - id: generateImageFromImage
    intent: Edit an image with a text prompt
    question: How do I change an existing image by describing edits to it?
  - id: getImageUploadUrl
    intent: Get a URL to upload an image
    question: Where do I upload a source image before editing it?
  - id: getImageResult
    intent: Check an image generation or edit job
    question: Has my generated image finished yet?
  phrasing_ops: 4
  slug: nexgen-cloud-image-generation-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: OpenAI-compatible chat completions endpoint for running inference against deployed models. Use this endpoint to send prompts and receive generated responses.
  name: NexGen Cloud Inference API
  phrasing_intents:
  - id: chatCompletions
    intent: Send a chat prompt to a model
    question: How do I send a chat prompt to a base model and get a completion back?
  phrasing_ops: 1
  slug: nexgen-cloud-inference-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Invite endpoints add and manage users within an organization. Invite a user by email; they accept the invitation and gain access to the organization with the role you specified.
  name: NexGen Cloud Invite API
  phrasing_intents:
  - id: List_Invites
    intent: List pending organization invitations
    question: Who has been invited to my organization but hasn't joined yet?
  - id: Invite_User_to_Organization
    intent: Invite a user to the organization
    question: How do I invite a new person to my organization by email?
  - id: Delete_Invite
    intent: Revoke an organization invitation
    question: How do I cancel an invitation I sent by mistake?
  - id: Accept_Invite
    intent: Accept an organization invitation
    question: How do I accept an invitation to join my organization?
  phrasing_ops: 4
  slug: nexgen-cloud-invite-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Collections of your own documents that models can search at inference time.
  name: NexGen Cloud Knowledge Bases API
  phrasing_intents:
  - id: listKnowledgeBases
    intent: List my knowledge bases
    question: Which knowledge bases do I have set up?
  - id: createKnowledgeBase
    intent: Create an empty knowledge base
    question: How do I create a new empty knowledge base to add files to?
  - id: listKnowledgeBaseChoices
    intent: List knowledge bases ready to select
    question: Which knowledge bases have finished indexing and can I pick them in a selector?
  - id: getKnowledgeBase
    intent: Retrieve a knowledge base
    question: What files are in a particular knowledge base and what's their ingestion state?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base and everything in it?
  - id: getKbFileUploadUrl
    intent: Get a URL to upload a knowledge base file
    question: How do I upload a file into a knowledge base?
  - id: ingestKbFiles
    intent: Queue uploaded files for indexing
    question: How do I start indexing files I've already uploaded to a knowledge base?
  - id: deleteKnowledgeBaseFiles
    intent: Remove files from a knowledge base
    question: How do I remove specific files from a knowledge base?
  phrasing_ops: 11
  slug: nexgen-cloud-knowledge-bases-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: User-deployed models and model aliases. These endpoints let you deploy and undeploy models, list available models, manage model aliases, and retrieve deployment details.
  name: NexGen Cloud Models API
  phrasing_intents:
  - id: getModels
    intent: List models available for inference
    question: Which models can I run inference against?
  - id: getModelsChoices
    intent: List models for the UI model picker
    question: What models can I pick from in the AI Studio interface?
  phrasing_ops: 2
  slug: nexgen-cloud-models-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: 'Organization endpoints manage organization-level metadata: name, members, and configuration. Most users belong to a single organization; multi-organization accounts use these endpoints to switch conte'
  name: NexGen Cloud Organization API
  phrasing_intents:
  - id: Retrieve_Organization_Information
    intent: Get my organization's credit and instance count
    question: How many instances and volumes does my organization have?
  - id: Remove_Organization_Member
    intent: Remove a member from my organization
    question: How do I remove someone from my organization?
  - id: Update_Organization_Information
    intent: Rename my organization
    question: How do I rename my organization?
  phrasing_ops: 3
  slug: nexgen-cloud-organization-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Organization-level summary and resource usage metrics for the AI Studio account.
  name: NexGen Cloud Overview API
  phrasing_intents:
  - id: getOrgSummary
    intent: Get an organization's model usage summary
    question: How many active models and training jobs does my organization have?
  phrasing_ops: 1
  slug: nexgen-cloud-overview-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Partner config fetch endpoint
  name: NexGen Cloud Partner Config API
  phrasing_intents:
  - id: Get_partner_config
    intent: Get the partner configuration
    question: What custom configuration does Hyperstack use?
  - id: Get_partner_config_by_domain
    intent: Get partner config for a domain
    question: Which partner config applies to a given domain?
  phrasing_ops: 2
  slug: nexgen-cloud-partner-config-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Payment endpoints initiate and retrieve payments. Use these to add funds to your account programmatically or to fetch receipts for reconciliation.
  name: NexGen Cloud Payment API
  phrasing_intents:
  - id: List_payment_details
    intent: List my organization's payments
    question: Which payments has my organization made?
  - id: Initiate_Payment
    intent: Pay a credit amount to my balance
    question: How do I add credit to my organization's balance?
  - id: Get_payment_receipt
    intent: Get a Stripe receipt for a payment
    question: Can I download the Stripe receipt for a payment?
  phrasing_ops: 3
  slug: nexgen-cloud-payment-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Permission endpoints list the granular permissions defined by Hyperstack. Permissions compose into RBAC roles, which are assigned to organization members. List permissions to discover what's available
  name: NexGen Cloud Permission API
  phrasing_intents:
  - id: List_Permissions
    intent: List available permissions
    question: Which permissions can be granted to users?
  phrasing_ops: 1
  slug: nexgen-cloud-permission-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Authorization policies that bind permissions to roles.
  name: NexGen Cloud Policy API
  phrasing_intents:
  - id: List_Policies
    intent: List policies available for roles
    question: Which policies can I add to an RBAC role?
  phrasing_ops: 1
  slug: nexgen-cloud-policy-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Pricebook endpoints expose Hyperstack's pricing for compute, storage, and networking resources. Use these to estimate costs before deploying or to surface live pricing in your application.
  name: NexGen Cloud Pricebook API
  phrasing_intents:
  - id: Get_pricebook
    intent: Get hourly running costs for Infrahub resources
    question: What are the hourly running costs for every resource Infrahub offers?
  phrasing_ops: 1
  slug: nexgen-cloud-pricebook-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Saved virtual-machine deployment configurations that can be reused across new VMs.
  name: NexGen Cloud Profile API
  phrasing_intents:
  - id: List_profiles
    intent: List provisioning profiles
    question: Which virtual machine provisioning profiles do I have saved?
  - id: Create_profile
    intent: Create a provisioning profile
    question: How do I save a virtual machine configuration as a reusable profile?
  - id: Get_profile
    intent: Get a provisioning profile
    question: What VM configuration does a specific profile contain?
  - id: Delete_profile
    intent: Delete a provisioning profile
    question: How do I permanently remove a provisioning profile?
  phrasing_ops: 4
  slug: nexgen-cloud-profile-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: RBAC role endpoints create, list, update, and delete custom roles. A role is a named bundle of permissions that you can assign to organization members. Built-in roles (`admin`, `member`, `viewer`) cov
  name: NexGen Cloud RBAC Role API
  phrasing_intents:
  - id: List_RBAC_Roles
    intent: List RBAC roles
    question: Which roles can be assigned to users in my organization?
  - id: Create_RBAC_Role
    intent: Create an RBAC role
    question: How do I create a role that grants users access to certain actions?
  - id: Retrieve_RBAC_Role_Details
    intent: Get an RBAC role
    question: What permissions and policies does a particular role have?
  - id: Update_RBAC_Role
    intent: Update an RBAC role
    question: Can I change the name or description of an existing role?
  - id: Delete_RBAC_Role
    intent: Delete an RBAC role
    question: How do I remove a role users no longer need?
  phrasing_ops: 5
  slug: nexgen-cloud-rbac-role-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A region is a geographic location where Hyperstack hosts compute and storage. Resources are region-scoped, virtual machines, volumes, snapshots, and firewalls all belong to exactly one region. List re
  name: NexGen Cloud Region API
  phrasing_intents:
  - id: List_Regions
    intent: List available regions
    question: Which regions are available for my account?
  phrasing_ops: 1
  slug: nexgen-cloud-region-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Regions where object storage is available.
  name: NexGen Cloud Regions API
  phrasing_intents:
  - id: listRegionsEndpoint
    intent: List object storage regions
    question: Which regions support object storage?
  phrasing_ops: 1
  slug: nexgen-cloud-regions-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Security Rule APIs
  name: NexGen Cloud Security Rules API
  phrasing_intents:
  - id: List_firewall_rule_protocols
    intent: List protocols for firewall rules
    question: Which protocols can I use when creating firewall rules for my VMs?
  phrasing_ops: 1
  slug: nexgen-cloud-security-rules-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Snapshot Events APIs
  name: NexGen Cloud snapshot events API
  phrasing_intents:
  - id: List_Snapshot_Events
    intent: List events for a snapshot
    question: What actions have been performed on a snapshot over time?
  phrasing_ops: 1
  slug: nexgen-cloud-snapshot-events-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A snapshot is a point-in-time copy of a virtual machine or volume. Snapshots are stored in the same region as the source resource and can be used to clone, restore, or migrate state. Snapshot creation
  name: NexGen Cloud Snapshots API
  phrasing_intents:
  - id: List_snapshots
    intent: List snapshots
    question: Which snapshots exist in my infrahub account?
  - id: Fetch_snapshot_name_availability
    intent: Check if a snapshot name is free
    question: Is a snapshot name already taken?
  - id: Get_snapshot
    intent: Get a snapshot
    question: What are the details of one snapshot?
  - id: Delete_snapshot
    intent: Delete a snapshot
    question: How do I delete a snapshot?
  - id: Restore_snapshot
    intent: Restore a snapshot to a new VM
    question: Can I restore a snapshot to a new virtual machine?
  - id: Create_custom_image
    intent: Create a custom image from a snapshot
    question: How do I turn a snapshot into a custom image?
  phrasing_ops: 6
  slug: nexgen-cloud-snapshots-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: GPU and CPU stock availability per flavor and region. Use before deployment to confirm capacity.
  name: NexGen Cloud Stock API
  phrasing_intents:
  - id: Get_GPU_stock
    intent: Check GPU availability by region
    question: Which regions have the latest GPU stock?
  phrasing_ops: 1
  slug: nexgen-cloud-stock-api
- baseURL: https://console.hyperstack.cloud/ai/api/v1
  baseurl_source: contract
  description: Reusable system prompt templates for AI Studio deployments. These endpoints let you create, retrieve, update, and delete system prompts that can be applied to deployed models.
  name: NexGen Cloud System Prompts API
  phrasing_intents:
  - id: listSystemPrompts
    intent: List my saved system prompts
    question: What persona templates have I saved for my AI assistants?
  - id: createSystemPrompt
    intent: Create a reusable system prompt
    question: How do I save a persona or instruction set as a reusable system prompt?
  - id: deleteSystemPrompt
    intent: Delete a system prompt
    question: How do I permanently remove a system prompt template?
  - id: getSystemPrompt
    intent: Get a system prompt by ID
    question: What content is in a particular system prompt template?
  - id: updateSystemPrompt
    intent: Update a system prompt's content
    question: How do I change the wording of a system prompt I already saved?
  phrasing_ops: 5
  slug: nexgen-cloud-system-prompts-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A template is a saved virtual machine configuration that you can reuse to deploy identical VMs without re-specifying every parameter. Templates capture flavor, image, keypair, networking, and metadata
  name: NexGen Cloud Template API
  phrasing_intents:
  - id: List_templates
    intent: List resource templates
    question: Which resource templates are available to deploy?
  - id: Create_template
    intent: Create a resource template
    question: How do I create a template for deploying resources?
  - id: Get_template
    intent: Get a resource template
    question: What configuration does a specific template contain?
  - id: Update_template
    intent: Update a resource template
    question: Can I rename a template or change its visibility?
  - id: Delete_template
    intent: Delete a resource template
    question: How do I permanently delete a template?
  phrasing_ops: 5
  slug: nexgen-cloud-template-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Account-level user information and billing identity.
  name: NexGen Cloud User API
  phrasing_intents:
  - id: Get_allowed_country_codes
    intent: List allowed billing country codes
    question: Which countries can I set as my billing country?
  - id: Get_User_billing_info
    intent: Get my billing information
    question: What billing details are on file for my account?
  - id: Update_user_billing_info
    intent: Update my billing information
    question: How do I change my billing address?
  - id: Add_user_billing_info
    intent: Add billing information to my account
    question: How do I add a new billing address?
  phrasing_ops: 4
  slug: nexgen-cloud-user-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: User Consent endpoints record each user's grant or revoke decision for a given consent type (e.g. marketing communications, data-sharing terms). Use these endpoints to read what consent has been grant
  name: NexGen Cloud User Consent API
  phrasing_intents:
  - id: Get_All_Consents_for_a_User
    intent: List a user's consents
    question: What consents has a user given?
  - id: Add_a_new_consent_for_a_User
    intent: Record a new user consent
    question: How do I record a user's consent to a policy?
  - id: Get_all_consent_templates
    intent: List consent templates
    question: What consent templates are available?
  - id: Get_consent_template_by_type
    intent: Get a consent template
    question: What does the consent text look like for a specific type?
  - id: Update_a_consent_action_by_type
    intent: Grant or revoke a user consent
    question: How do I revoke a user's consent to a policy?
  phrasing_ops: 5
  slug: nexgen-cloud-user-consent-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: User Consent management
  name: NexGen Cloud User Consent Events API
  phrasing_intents:
  - id: Get_consent_audit_events
    intent: Get the audit trail for a consent type
    question: What has been recorded in the audit trail for a given consent type?
  phrasing_ops: 1
  slug: nexgen-cloud-user-consent-events-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: User-specific configuration choices (profile preferences, defaults).
  name: NexGen Cloud User Detail Choice API
  phrasing_intents:
  - id: List_Default_Flavors_and_Images
    intent: Get default VM flavors and images
    question: What default virtual machine flavors and images are available for deployment?
  phrasing_ops: 1
  slug: nexgen-cloud-user-detail-choice-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Permissions assigned to specific users in the calling organization.
  name: NexGen Cloud User Permission API
  phrasing_intents:
  - id: List_My_User_Permissions
    intent: List my own permissions
    question: What permissions are granted to my own account?
  - id: List_User_Permissions
    intent: List a user's permissions
    question: What permissions does a specific user have in my organization?
  phrasing_ops: 2
  slug: nexgen-cloud-user-permission-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A virtual machine on Hyperstack is a single-tenant compute instance backed by dedicated GPU and CPU resources. Each VM runs in a region, attaches a root volume and optional data volumes, and is protec
  name: NexGen Cloud Virtual Machine API
  phrasing_intents:
  - id: List_VMs
    intent: List virtual machines
    question: Which virtual machines exist in my Infrahub environment?
  - id: Create_VMs
    intent: Create virtual machines
    question: How do I spin up a new GPU VM in a specific environment?
  - id: Get_contract_VMs
    intent: List VMs under a contract
    question: Which virtual machines are provisioned under a given contract?
  - id: Check_VM_name_availability
    intent: Check if a VM name is free
    question: Is a proposed virtual machine name still available?
  - id: Get_VM
    intent: Get a virtual machine's details
    question: What configuration does a specific virtual machine have?
  - id: Delete_VM
    intent: Delete a virtual machine
    question: How do I permanently remove a virtual machine?
  - id: Attach_firewalls_to_VM
    intent: Set a VM's firewall rules
    question: How do I attach specific firewall rules to a virtual machine?
  - id: Toggle_Enhanced_Metrics_for_a_VM
    intent: Enable or disable enhanced metrics on a VM
    question: How do I turn on enhanced metrics for a virtual machine?
  phrasing_ops: 21
  slug: nexgen-cloud-virtual-machine-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Virtual Machine Event APIs
  name: NexGen Cloud virtual machine events API
  phrasing_intents:
  - id: List_VM_events
    intent: List a virtual machine's event history
    question: What actions have been performed on a virtual machine over time?
  phrasing_ops: 1
  slug: nexgen-cloud-virtual-machine-events-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Console-access URLs for connecting to a virtual machine over VNC.
  name: NexGen Cloud VNC URL API
  phrasing_intents:
  - id: Get_VNC_URL
    intent: Get a VNC console link for a VM job
    question: How do I get a VNC console URL for a specific job on a virtual machine?
  - id: Request_VM_Console
    intent: Request the VNC console path for a VM
    question: How do I get the VNC console path for a virtual machine?
  phrasing_ops: 2
  slug: nexgen-cloud-vnc-url-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: A volume is persistent block storage that attaches to a virtual machine. Volumes are region-scoped and can be detached and reattached to other VMs in the same region. Snapshots capture a point-in-time
  name: NexGen Cloud Volume API
  phrasing_intents:
  - id: List_volume_types
    intent: List volume types
    question: Which volume types can I create a volume from?
  - id: Fetch_volume_name_availability
    intent: Check if a volume name is free
    question: Is a volume name already taken?
  - id: List_volumes
    intent: List volumes in an environment
    question: What volumes do I have in an environment?
  - id: Create_volume
    intent: Create a volume
    question: How do I create a volume to expand a VM's storage?
  - id: Get_Volume
    intent: Get a volume's details
    question: What size, type and status does a volume have?
  - id: Delete_volume
    intent: Delete a volume
    question: How do I permanently delete a volume?
  - id: Update_volume
    intent: Move a volume to another environment
    question: Can I move a volume to a different environment?
  phrasing_ops: 7
  slug: nexgen-cloud-volume-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Volume attachment endpoints manage the binding between a volume and a virtual machine. A volume can be attached to one VM at a time. Detach a volume before attaching it elsewhere; the data persists on
  name: NexGen Cloud Volume Attachment API
  phrasing_intents:
  - id: Attach_volumes_to_VM
    intent: Attach volumes to a virtual machine
    question: How do I expand a VM's storage by attaching volumes?
  - id: Detach_volumes_from_VM
    intent: Detach volumes from a virtual machine
    question: How do I detach volumes from a VM?
  - id: Update_volume_attachment
    intent: Protect or unprotect a volume attachment
    question: How do I protect a volume attachment so it can't be detached by mistake?
  phrasing_ops: 3
  slug: nexgen-cloud-volume-attachment-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Voucher endpoints redeem promotional codes to add credit to your account. Vouchers are single-use.
  name: NexGen Cloud Vouchers API
  phrasing_intents:
  - id: Redeem_a_voucher
    intent: Redeem a voucher code
    question: How do I redeem a voucher code against my account?
  phrasing_ops: 1
  slug: nexgen-cloud-vouchers-api
- baseURL: https://infrahub-api.nexgencloud.com/v1
  baseurl_source: declared
  description: Keypair APIs
  name: NexGen Cloud Key Pair API
  phrasing_intents:
  - id: Update_key_pair_name
    intent: Rename an SSH key pair
    question: How do I rename an SSH key pair?
  - id: Delete_key_pair
    intent: Delete an SSH key pair
    question: How do I permanently remove an SSH key pair?
  - id: List_key_pairs
    intent: List SSH key pairs
    question: Which SSH key pairs do I have for secure shell access?
  - id: Import_key_pair
    intent: Import an SSH key pair
    question: How do I import a public SSH key for secure shell access?
  - id: List_supported_key_pair_types
    intent: List supported SSH key types
    question: Which SSH public key types can I import?
  phrasing_ops: 5
  slug: nexgen-cloud-key-pair-api
artifact_total: 78
asyncapis:
- description: ''
  name: Nexgen Cloud Webhooks
  slug: nexgen-cloud-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nexgencloud.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nexgencloud.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/capabilities/nexgen-cloud-capability-edges.yml
  title: NexGen Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/nexgen-cloud-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/overlays/nexgen-cloud-hyperstack-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexgen-cloud-hyperstack-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/overlays/nexgen-cloud-ai-studio-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexgen-cloud-ai-studio-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.nexgencloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hyperstack.cloud/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperstack.cloud/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hyperstack.cloud/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hyperstack.cloud/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.hyperstack.cloud/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.hyperstack.cloud/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NexGenCloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperstack.cloud/gpu-pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.hyperstack.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperstack.cloud/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperstack.cloud/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hyperstack.cloud/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hyperstack.cloud/docs/release-notes
- group: agent
  href: https://artifacts.apis.io/nexgen-cloud/llms/nexgen-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexgen-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexgen-cloud/well-known/nexgen-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexgen-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/well-known/nexgen-cloud-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/nexgen-cloud-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/nexgen-cloud/mcp/nexgen-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexgen-cloud-mcp.yml
- group: build
  href: https://artifacts.apis.io/nexgen-cloud/mcp/nexgen-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nexgen-cloud-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/nexgen-cloud/packages/nexgen-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/nexgen-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/nexgen-cloud/packages/nexgen-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/nexgen-cloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/nexgen-cloud/authentication/nexgen-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexgen-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/conventions/nexgen-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexgen-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/errors/nexgen-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexgen-cloud-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/nexgen-cloud/rate-limits/nexgen-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexgen-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexgen-cloud/plans/nexgen-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexgen-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/lifecycle/nexgen-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexgen-cloud-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nexgen-cloud/changelog/nexgen-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexgen-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/conformance/nexgen-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexgen-cloud-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nexgen-cloud/conformance/nexgen-cloud-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nexgen-cloud-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nexgen-cloud/security/nexgen-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexgen-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexgen-cloud/security/nexgen-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexgen-cloud-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/data-model/nexgen-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexgen-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexgen-cloud/asyncapi/nexgen-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexgen-cloud-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nexgen-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nexgen-cloud/terms/nexgen-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexgen-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/privacy/nexgen-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexgen-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexgen-cloud/eligibility/nexgen-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexgen-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexgen-cloud/ai-preferences/nexgen-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexgen-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexgen-cloud/data-license/nexgen-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexgen-cloud-data-license.yml
created: '2026-08-26'
description: NexGen Cloud Limited is a UK-headquartered AI cloud and GPU infrastructure provider. Its on-demand platform, Hyperstack, sells NVIDIA GPU and CPU virtual machines, managed Kubernetes clusters, block storage volumes, S3-compatible object storage and high-speed networking across three regions (CANADA-1, NORWAY-1, US-1), billed per minute. A second product, Hyperstack AI Studio, provides an OpenAI-compatible inference API over a catalog of third-party hosted text and image models, with playgrounds, system prompts, conversations and knowledge bases. The company also sells Secure Private Cloud, a single-tenant sovereign supercluster offering. Everything Hyperstack does in the console is available through a documented REST API at infrahub-api.nexgencloud.com, with official Python, Go, JavaScript and TypeScript SDKs, a Terraform provider, a Kubernetes CSI driver, a hosted read-only documentation MCP server and a self-hosted API MCP server.
finops:
- has_sources: true
  method: derived
  name: NexGen Cloud Finops
  primary_unit: hour
  service_category: ''
  slug: nexgen-cloud-finops
  template: false
image: https://www.hyperstack.cloud/hubfs/hyperstack_2023/home/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.hyperstack.cloud; 5 tools listed.
  name: NexGen Cloud MCP Server
  slug: nexgen-cloud-mcp-yml
modified: '2026-10-06'
name: NexGen Cloud
nav: Providers
network: true
overview: 'NexGen Cloud publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Access Keys API, Alive API, API Key API, and 61 more. Tagged areas include Company, Cloud, GPU, Artificial Intelligence, and Machine Learning.


  The NexGen Cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  NexGen Cloud''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: NexGen Cloud Plans Pricing
  plan_count: 28
  slug: nexgen-cloud-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: NexGen Cloud Rate Limits
  slug: nexgen-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: NexGen Cloud API Rules
  rule_count: 57
  severity_counts:
    error: 32
    hint: 0
    info: 6
    warn: 19
  slug: nexgen-cloud-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.99
  coverage:
    artifact_dirs: 39
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 66.6
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.6
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexgen-cloud/nexgen-cloud-2026-09-02T150747.png
security:
- kind: authentication
  name: NexGen Cloud Authentication
  slug: nexgen-cloud-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: NexGen Cloud Domain Security
  slug: nexgen-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: NexGen Cloud Trust Center
  slug: nexgen-cloud-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: nexgen-cloud-ai-studio-inference
  slug: nexgen-cloud-ai-studio-inference
  url: https://artifacts.apis.io/nexgen-cloud/skills/nexgen-cloud-ai-studio-inference.md
- name: nexgen-cloud-control-gpu-spend
  slug: nexgen-cloud-control-gpu-spend
  url: https://artifacts.apis.io/nexgen-cloud/skills/nexgen-cloud-control-gpu-spend.md
- name: nexgen-cloud-deploy-gpu-vm
  slug: nexgen-cloud-deploy-gpu-vm
  url: https://artifacts.apis.io/nexgen-cloud/skills/nexgen-cloud-deploy-gpu-vm.md
- name: nexgen-cloud-discover-hyperstack-machine-readable
  slug: nexgen-cloud-discover-hyperstack-machine-readable
  url: https://artifacts.apis.io/nexgen-cloud/skills/nexgen-cloud-discover-hyperstack-machine-readable.md
- name: nexgen-cloud-provision-kubernetes-cluster
  slug: nexgen-cloud-provision-kubernetes-cluster
  url: https://artifacts.apis.io/nexgen-cloud/skills/nexgen-cloud-provision-kubernetes-cluster.md
slug: nexgen-cloud
tags:
- Company
- Cloud
- GPU
- Artificial Intelligence
- Machine Learning
- Infrastructure
- Compute
- Kubernetes
- Storage
- Inference
- Virtual Machines
- Sovereign AI
website: https://www.nexgencloud.com/
---
