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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Prime Intellect Agentic Access
  operation_count: 86
  slug: prime-intellect-agentic-access
  summary_line: 86 operations · 41 acting
api_count: 4
apis:
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: 'Secure remote code-execution sandboxes for AI agents. Create and manage Python-3.11-slim-based sandboxes, expose ports for HTTP services running inside the sandbox, open SSH sessions, pull rich error '
  name: Prime Intellect Sandbox API
  slug: prime-intellect-sandbox-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: Hosted reinforcement-learning post-training service ("Lab"). Launch dedicated training runs against a catalog of base models — Qwen3.5 (0.8B through 397B-A17B), Llama 1B/3B Instruct, NVIDIA Nemotron 3
  name: Prime Intellect Training API
  phrasing_intents:
  - id: get_available_fft_models_api_v1_training_available_fft_models_get
    intent: List FFT models cached on eligible clusters
    question: Which FFT models are cached on my team's eligible PrimeClusters?
  - id: get_available_gpu_types_api_v1_training_available_gpu_types_get
    intent: List GPU types for dedicated FFT dispatch
    question: What GPU types can I dispatch a dedicated FFT run on?
  - id: create_dedicated_run_api_v1_training_runs_post
    intent: Dispatch a dedicated FFT run on a PrimeCluster
    question: How do I dispatch a full-FT prime-rl run on a dedicated PrimeCluster?
  - id: prepare_local_validation_api_v1_training_runs_prepare_post
    intent: Validate a run config locally without creating anything
    question: Can I resolve the default runtime for my training config before submitting a run?
  - id: delete_dedicated_run_api_v1_training_runs__run_id__delete
    intent: Delete a dedicated training run
    question: How do I delete a dedicated FFT run and its namespace?
  - id: pause_dedicated_run_api_v1_training_runs__run_id__pause_post
    intent: Pause a running training run
    question: How do I pause a running FFT run for good at its next checkpoint?
  - id: resume_dedicated_run_api_v1_training_runs__run_id__resume_post
    intent: Resume a paused training run
    question: How do I resume a PAUSED FFT run from its checkpoint?
  - id: create_volume_api_v1_training_volumes_post
    intent: Create a training volume
    question: How do I create a new training volume for my team?
  phrasing_ops: 18
  slug: prime-intellect-training-api
- baseURL: https://api.pinference.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible inference API for hosted frontier and open models served at api.pinference.ai. Supports streaming chat completions, the full set of OpenAI parameters (temperature, top_p, max_tokens,
  name: Prime Intellect Inference API
  phrasing_intents:
  - id: get_catalog_api_v1_inference_catalog_get
    intent: List deployable inference models and clusters
    question: Which models can I deploy on my own cluster?
  - id: deploy_checkpoint_api_v1_inference_checkpoint_deploy_post
    intent: Serve a training checkpoint
    question: How do I serve a specific step of a training run?
  - id: deploy_api_v1_inference_deploy_post
    intent: Deploy a catalog model
    question: How do I deploy a model from the inference catalog?
  - id: list_deployments_api_v1_inference_deployments_get
    intent: List my inference deployments
    question: Which inference deployments do I have running?
  - id: get_deployment_api_v1_inference_deployments__deployment_id__get
    intent: Get an inference deployment
    question: What replicas and status does a deployment have?
  - id: delete_deployment_api_v1_inference_deployments__deployment_id__delete
    intent: Delete an inference deployment
    question: How do I stop and tear down an inference deployment?
  - id: scale_deployment_api_v1_inference_deployments__deployment_id__scale_post
    intent: Scale an inference deployment
    question: How do I scale up the replicas of a running deployment?
  - id: list_trace_capture_api_v1_inference_trace_capture_get
    intent: List trace capture settings
    question: Is trace capture enabled for my team's models?
  phrasing_ops: 11
  slug: prime-intellect-inference-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-clusters API from Prime Intellect — 4 operation(s) for admin-clusters.
  name: Prime Intellect Admin Clusters API
  phrasing_intents:
  - id: list_clusters_api_admin_clusters_get
    intent: List non-terminated clusters
    question: Which clusters are still running?
  - id: get_cluster_api_admin_clusters__cluster_id__get
    intent: Get a cluster's full details
    question: What are the nodes and SSH keys of a cluster?
  - id: request_certificate_api_admin_clusters__cluster_id__authorizations_certificate_post
    intent: Request an SSH certificate for a cluster
    question: How do I sign my SSH public key for a cluster?
  - id: list_cluster_node_logs_api_admin_clusters__cluster_id__node_logs_get
    intent: List a cluster's node logs
    question: What has been happening on the nodes of a cluster?
  phrasing_ops: 4
  slug: prime-intellect-admin-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-users API from Prime Intellect — 1 operation(s) for admin-users.
  name: Prime Intellect Admin Users API
  phrasing_intents:
  - id: get_current_user_api_admin_users_whoami_get
    intent: Look up the admin user behind my API key
    question: Which admin user and permissions does my current admin API key belong to?
  phrasing_ops: 1
  slug: prime-intellect-admin-users-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Availability API from Prime Intellect — 7 operation(s) for availability.
  name: Prime Intellect Availability API
  phrasing_intents:
  - id: get_legacygpu_availability_api_v1_availability__get
    intent: List legacy GPU instances by region
    question: Which legacy GPU instances are available in a given region?
  - id: get_legacy_cluster_availability_api_v1_availability_clusters_get
    intent: List legacy cluster GPU instances
    question: What legacy cluster GPU instances are available?
  - id: get_disks_availability_api_v1_availability_disks_get
    intent: List disk availability by region
    question: Which disks are available in a region?
  - id: get_gpu_summary_api_v1_availability_gpu_summary_get
    intent: Summarize GPU pricing by type and count
    question: How much does each GPU type cost per instance count?
  - id: get_gpu_availability_api_v1_availability_gpus_get
    intent: Check GPU availability across regions
    question: Is a certain GPU model available in a given region?
  - id: get_multinode_availability_api_v1_availability_multi_node_get
    intent: List multi-node GPU clusters by region
    question: What multi-node GPU clusters are available?
  - id: get_multinode_summary_api_v1_availability_multi_node_summary_get
    intent: Summarize multi-node cluster pricing
    question: How much does a multi-node cluster cost per GPU type?
  phrasing_ops: 7
  slug: prime-intellect-availability-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Billing API from Prime Intellect — 2 operation(s) for billing.
  name: Prime Intellect Billing API
  phrasing_intents:
  - id: get_run_usage_api_v1_billing_runs__run_id__usage_get
    intent: Get token usage and cost for a run
    question: How many tokens did a single RFT run use and what did it cost?
  - id: get_wallet_api_v1_billing_wallet_get
    intent: Check wallet balance and billing history
    question: How much money is left in my wallet?
  phrasing_ops: 2
  slug: prime-intellect-billing-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Disks API from Prime Intellect — 2 operation(s) for disks.
  name: Prime Intellect Disks API
  phrasing_intents:
  - id: list_disks_api_v1_disks__get
    intent: List disks
    question: Which disks exist in my team's account?
  - id: create_disk_api_v1_disks__post
    intent: Create a disk
    question: How do I create a new disk for my team?
  - id: get_disk_api_v1_disks__disk_id__get
    intent: Get a disk
    question: What is the status of one disk?
  - id: update_disk_api_v1_disks__disk_id__patch
    intent: Rename a disk
    question: Can I rename an existing disk?
  - id: delete_disk_api_v1_disks__disk_id__delete
    intent: Delete a disk
    question: How do I delete a disk I no longer need?
  phrasing_ops: 5
  slug: prime-intellect-disks-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The evals API from Prime Intellect — 5 operation(s) for evals.
  name: Prime Intellect Evals API
  phrasing_intents:
  - id: create_evaluation_api_v1_evaluations__post
    intent: Create an evaluation
    question: How do I create an evaluation for a suite of environments?
  - id: list_evaluations_api_v1_evaluations__get
    intent: List my evaluations
    question: Which evaluations have I created?
  - id: bulk_delete_evaluations_api_v1_evaluations_bulk_delete_post
    intent: Delete several evaluations at once
    question: Can I delete multiple evaluations in one call?
  - id: update_evaluation_api_v1_evaluations__evaluation_id__put
    intent: Update an evaluation
    question: Can I change the description or tags on an existing evaluation?
  - id: get_evaluation_api_v1_evaluations__evaluation_id__get
    intent: Get an evaluation
    question: What are the details of one evaluation?
  - id: delete_evaluation_api_v1_evaluations__evaluation_id__delete
    intent: Delete an evaluation
    question: How do I delete an evaluation?
  - id: finalize_evaluation_api_v1_evaluations__evaluation_id__finalize_post
    intent: Finalize an evaluation
    question: How do I mark an evaluation complete and compute final metrics?
  - id: push_samples_api_v1_evaluations__evaluation_id__samples_post
    intent: Push evaluation samples
    question: Can I stream evaluation samples as they are generated?
  phrasing_ops: 9
  slug: prime-intellect-evals-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Feedback API from Prime Intellect — 1 operation(s) for feedback.
  name: Prime Intellect Feedback API
  phrasing_intents:
  - id: submit_feedback_api_v1_feedback_post
    intent: Submit feedback about the CLI
    question: How do I report a bug I found in the CLI?
  phrasing_ops: 1
  slug: prime-intellect-feedback-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The FRP Plugin API from Prime Intellect — 1 operation(s) for frp plugin.
  name: Prime Intellect FRP Plugin API
  phrasing_intents:
  - id: validate_frp_plugin_api_v1_frp_validate_post
    intent: Validate frpc client connections
    question: How does frps validate a frpc client's tunnel token?
  phrasing_ops: 1
  slug: prime-intellect-frp-plugin-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The hosted-evaluations API from Prime Intellect — 4 operation(s) for hosted-evaluations.
  name: Prime Intellect Hosted Evaluations API
  phrasing_intents:
  - id: create_hosted_evaluation_api_v1_hosted_evaluations_post
    intent: Start a hosted evaluation
    question: How do I run an evaluation in a sandboxed hosted environment?
  - id: get_inference_models_api_v1_hosted_evaluations_models_get
    intent: List models for hosted evaluations
    question: Which inference models can I use for hosted evaluations?
  - id: cancel_hosted_evaluation_route_api_v1_hosted_evaluations__evaluation_id__cancel_patch
    intent: Cancel a hosted evaluation
    question: How do I stop a hosted evaluation that is still running?
  - id: get_hosted_evaluation_logs_route_api_v1_hosted_evaluations__evaluation_id__logs_get
    intent: Get logs from a hosted evaluation
    question: Can I read the real-time logs from a hosted evaluation sandbox?
  - id: upload_hosted_evaluation_logs_route_api_v1_hosted_evaluations__evaluation_id__logs_put
    intent: Store a hosted evaluation's final logs
    question: How does the hosted evaluation runner save its final logs?
  phrasing_ops: 5
  slug: prime-intellect-hosted-evaluations-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Pods API from Prime Intellect — 5 operation(s) for pods.
  name: Prime Intellect Pods API
  phrasing_intents:
  - id: get_pods_api_v1_pods__get
    intent: List my pods
    question: Which pods do I have access to?
  - id: create_pod_api_v1_pods__post
    intent: Create a pod
    question: How do I create a new pod?
  - id: get_pods_history_api_v1_pods_history_get
    intent: Get the history of pod changes
    question: What changes have been made to my pods over time?
  - id: get_pods_status_api_v1_pods_status_get
    intent: Check the status of my pods
    question: Are my pods running?
  - id: get_pod_api_v1_pods__pod_id__get
    intent: Get one pod
    question: How do I see the details of a single pod?
  - id: delete_pod_api_v1_pods__pod_id__delete
    intent: Delete a pod
    question: How do I delete a pod?
  - id: get_pod_logs_api_api_v1_pods__pod_id__log_get
    intent: Read pod logs (deprecated)
    question: Can I still read pod logs?
  phrasing_ops: 7
  slug: prime-intellect-pods-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The SSH Keys API from Prime Intellect — 2 operation(s) for ssh keys.
  name: Prime Intellect SSH Keys API
  phrasing_intents:
  - id: get_ssh_keys_api_v1_ssh_keys__get
    intent: List my SSH keys
    question: Which SSH keys are registered on my account?
  - id: upload_ssh_key_api_v1_ssh_keys__post
    intent: Upload an SSH public key
    question: How do I add a new SSH key to my account?
  - id: delete_ssh_key_api_v1_ssh_keys__key_id__delete
    intent: Delete an SSH key
    question: Can I remove an SSH key I no longer use?
  - id: set_primary_key_api_v1_ssh_keys__key_id__patch
    intent: Set an SSH key as primary
    question: How do I make one SSH key my primary login key?
  phrasing_ops: 4
  slug: prime-intellect-ssh-keys-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Template API from Prime Intellect — 2 operation(s) for template.
  name: Prime Intellect Template API
  phrasing_intents:
  - id: check_docker_image_api_v1_template_check_docker_image_post
    intent: Check a Docker image's accessibility
    question: Is a Docker image reachable from the registry?
  - id: list_registry_credentials_api_v1_template_registry_credentials_get
    intent: List my registry credentials
    question: Which Docker registry credentials do I have?
  phrasing_ops: 2
  slug: prime-intellect-template-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Tunnel API from Prime Intellect — 2 operation(s) for tunnel.
  name: Prime Intellect Tunnel API
  phrasing_intents:
  - id: create_tunnel_endpoint_api_v1_tunnel_post
    intent: Expose a local port with a tunnel
    question: How do I expose a local web server to the internet?
  - id: list_tunnels_endpoint_api_v1_tunnel_get
    intent: List my active tunnels
    question: Which tunnels am I currently connected with?
  - id: bulk_delete_tunnels_endpoint_api_v1_tunnel_delete
    intent: Delete several tunnels at once
    question: Can I delete all tunnels with a given label?
  - id: get_tunnel_status_endpoint_api_v1_tunnel__tunnel_id__get
    intent: Check a tunnel's status
    question: Is my tunnel connected?
  - id: delete_tunnel_endpoint_api_v1_tunnel__tunnel_id__delete
    intent: Delete a single tunnel
    question: How do I disconnect a tunnel and remove it?
  phrasing_ops: 5
  slug: prime-intellect-tunnel-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The API Keys API from Prime Intellect, for api keys.
  name: Prime Intellect API Keys API
  phrasing_intents:
  - id: list_tokens_api_v1_tokens__get
    intent: List API keys
    question: Which API keys have I created?
  - id: delete_token_api_v1_tokens__token_id__delete
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: disable_token_api_v1_tokens__token_id__disable_post
    intent: Disable an API key
    question: Can I temporarily disable an API key without deleting it?
  phrasing_ops: 3
  slug: prime-intellect-api-keys-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The clusters API from Prime Intellect, for clusters.
  name: Prime Intellect Clusters API
  phrasing_intents:
  - id: list_clusters_api_v1_clusters_get
    intent: List my Kubernetes clusters
    question: Which Kubernetes clusters can I log in to?
  - id: mint_kube_token_api_v1_clusters__cluster_name__kube_token_post
    intent: Mint a Kubernetes token for a cluster
    question: How do I get a short-lived kubeconfig token for a cluster?
  - id: get_kubeconfig_info_api_v1_clusters__cluster_name__kubeconfig_info_get
    intent: Get kubeconfig details for a cluster
    question: What CA and proxy details do I need to write a kubeconfig for a cluster?
  phrasing_ops: 3
  slug: prime-intellect-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The factory API from Prime Intellect, for factory.
  name: Prime Intellect Factory API
  phrasing_intents:
  - id: get_factory_nodes_api_v1_factory_nodes_get
    intent: List GPU node tables for my team
    question: Which GPU nodes are ready, cordoned or offline for my team?
  - id: get_factory_status_api_v1_factory_status_get
    intent: Get fleet capacity status for my team
    question: How much training, inference and Slurm capacity does my team have?
  - id: get_factory_utilization_api_v1_factory_utilization_get
    intent: Get Model Factory utilization over time
    question: How has my team's Model Factory utilization changed over the last 24 hours?
  - id: get_factory_workloads_api_v1_factory_workloads_get
    intent: List Model Factory workloads
    question: What training runs and inference deployments are running on my Model Factory cluster?
  - id: get_cluster_node_metrics_api_v1_model_factory_clusters__cluster_id__metrics_nodes_get
    intent: Get GPU node metrics for a cluster
    question: What GPU and host metrics does a specific node in my cluster report?
  - id: request_cluster_node_reboot_api_v1_model_factory_clusters__cluster_id__nodes__node_name__reboot_post
    intent: Reboot a GPU node in a cluster
    question: How do I reboot a GPU node in my dedicated cluster?
  phrasing_ops: 6
  slug: prime-intellect-factory-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The factory-k8s-pools API from Prime Intellect, for factory-k8s-pools.
  name: Prime Intellect Factory K8s Pools API
  phrasing_intents:
  - id: public_reserve_pool_api_v1_factory_k8s_pools_post
    intent: Reserve a factory Kubernetes pool
    question: How do I reserve a Kubernetes pool for a cluster?
  - id: public_list_pools_api_v1_factory_k8s_pools_get
    intent: List factory Kubernetes pools
    question: Which Kubernetes pools are available to my team?
  - id: public_candidate_nodes_api_v1_factory_k8s_pools_candidate_nodes_get
    intent: See which nodes a pool could take
    question: Which nodes in a cluster could a new pool reservation take?
  - id: public_scale_pool_api_v1_factory_k8s_pools__pool_id__patch
    intent: Scale a factory pool
    question: Can I scale a factory pool up or down?
  - id: public_release_pool_api_v1_factory_k8s_pools__pool_id__delete
    intent: Release a factory pool
    question: How do I release a factory Kubernetes pool?
  - id: public_pool_inventory_api_v1_factory_k8s_pools__pool_id__inventory_get
    intent: Get a factory pool's inventory
    question: What nodes and resources are in a factory pool?
  - id: public_kubeconfig_info_api_v1_factory_k8s_pools__pool_id__kubeconfig_info_get
    intent: Get kubeconfig info for a factory pool
    question: How do I get the kubeconfig for a factory pool?
  - id: public_add_members_api_v1_factory_k8s_pools__pool_id__members_post
    intent: Add members to a factory pool
    question: Can I add users to a factory Kubernetes pool?
  phrasing_ops: 11
  slug: prime-intellect-factory-k8s-pools-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Hub API from Prime Intellect, for hub.
  name: Prime Intellect Hub API
  phrasing_intents:
  - id: hub_get_file
    intent: Get a download link for a file
    question: How do I get a temporary link to download a file from the hub?
  - id: hub_list_packages
    intent: Search and list packages
    question: How do I find packages that match a name, description or tag?
  - id: hub_create_package
    intent: Create a package
    question: How do I create a new package on the hub?
  - id: hub_get_package
    intent: Get a package and its latest release
    question: What does a package contain and which release is latest?
  - id: hub_update_package
    intent: Change a package's visibility or deprecation notice
    question: How do I make a package private or mark it as deprecated?
  - id: hub_delete_package
    intent: Soft-delete a package
    question: How do I remove a package so its name is reserved but it's gone?
  - id: hub_list_refs
    intent: List a package's refs
    question: Which refs does a package have, starting with latest?
  - id: hub_set_ref
    intent: Point a ref at a release
    question: How do I make latest point at a specific release?
  phrasing_ops: 41
  slug: prime-intellect-hub-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The metrics API from Prime Intellect, for metrics.
  name: Prime Intellect Metrics API
  phrasing_intents:
  - id: ingest_metrics_api_v1_metrics_post
    intent: Log metric records for a run
    question: How do I send performance metrics for a run to Prime Intellect?
  phrasing_ops: 1
  slug: prime-intellect-metrics-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Recipes API from Prime Intellect, for recipes.
  name: Prime Intellect Recipes API
  phrasing_intents:
  - id: get_recipe_catalog_api_v1_recipes_get
    intent: Get the recipe catalog
    question: What recipes are in the recipe catalog?
  phrasing_ops: 1
  slug: prime-intellect-recipes-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The slurm-clusters API from Prime Intellect, for slurm-clusters.
  name: Prime Intellect Slurm Clusters API
  phrasing_intents:
  - id: get_connection_info_api_v1_slurm_clusters__cluster_id__connection_get
    intent: Get SSH connection info for a Slurm cluster
    question: Where do I SSH into a Slurm cluster that I have access to?
  - id: list_clusters_api_v1_slurm_clusters__team_id__get
    intent: List Slurm clusters a team owns
    question: Which Slurm clusters does my team have?
  - id: deploy_cluster_api_v1_slurm_clusters__team_id__deploy_post
    intent: Deploy a Slurm cluster
    question: How do I spin up a new Slurm cluster for my team?
  - id: list_members_api_v1_slurm_clusters__team_id___job_id__members_get
    intent: List users on a Slurm cluster job
    question: Who is using a particular Slurm cluster job?
  - id: add_member_api_v1_slurm_clusters__team_id___job_id__members_post
    intent: Add a user to a Slurm cluster job
    question: How do I add a new user to a Slurm cluster job?
  - id: remove_member_api_v1_slurm_clusters__team_id___job_id__members__username__delete
    intent: Remove a user from a Slurm cluster job
    question: How do I remove a user from a Slurm cluster job?
  - id: resize_cluster_api_v1_slurm_clusters__team_id___job_id__resize_post
    intent: Resize a Slurm cluster
    question: How do I scale a Slurm cluster up or down?
  phrasing_ops: 7
  slug: prime-intellect-slurm-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Images API from Prime Intellect, for images.
  name: Prime Intellect Images API
  phrasing_intents:
  - id: list_user_images_api_v1_images_get
    intent: List my images and builds
    question: Which images and builds do I own?
  - id: update_images_api_v1_images_patch
    intent: Update image visibility, name or owner
    question: How do I make my image public?
  - id: initiate_image_build_api_v1_images_build_post
    intent: Build a VM image from a source
    question: How do I build a VM image from a public source image?
  - id: get_build_status_api_v1_images_build__build_id__get
    intent: Check an image build's status
    question: Has my image build finished?
  - id: start_image_build_api_v1_images_build__build_id__start_post
    intent: Start an image build after uploading context
    question: How do I kick off an image build once my context is uploaded?
  - id: list_image_builds_api_v1_images_builds_get
    intent: List my image builds
    question: What image builds have I started?
  - id: delete_user_image_api_v1_images__image_name___image_tag__delete
    intent: Delete a user image
    question: How do I delete an image I no longer need?
  - id: update_image_visibility_api_v1_images__image_name___image_tag__visibility_patch
    intent: Publish or unpublish an image
    question: How do I publish an image tag so it's visible to my team?
  phrasing_ops: 8
  slug: prime-intellect-images-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Secrets API from Prime Intellect, for secrets.
  name: Prime Intellect Secrets API
  phrasing_intents:
  - id: list_secrets_api_v1_secrets__get
    intent: List my global secrets
    question: Which secrets have I stored globally?
  - id: create_secret_api_v1_secrets__post
    intent: Create a global secret
    question: How do I store a new secret that all my team members can use?
  - id: get_secret_api_v1_secrets__secret_id__get
    intent: Get a secret's metadata
    question: What name and description does a secret have, without revealing its value?
  - id: update_secret_api_v1_secrets__secret_id__patch
    intent: Update a secret's name, value or description
    question: Can I rotate the value of an existing secret?
  - id: delete_secret_api_v1_secrets__secret_id__delete
    intent: Delete a secret
    question: How do I permanently delete a secret?
  phrasing_ops: 5
  slug: prime-intellect-secrets-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Teams API from Prime Intellect, for teams.
  name: Prime Intellect Teams API
  phrasing_intents:
  - id: list_team_members_api_v1_teams__team_id__members_get
    intent: List the members of a team
    question: Who are the members of a team?
  phrasing_ops: 1
  slug: prime-intellect-teams-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The User API from Prime Intellect, for user.
  name: Prime Intellect User API
  phrasing_intents:
  - id: set_username_slug_api_v1_user_slug_patch
    intent: Set my username slug
    question: How do I change my username slug?
  - id: list_my_teams_api_v1_user_teams_get
    intent: List the teams I belong to
    question: Which teams am I a member of?
  - id: get_whoami_api_v1_user_whoami_get
    intent: Get my user profile
    question: Who am I logged in as?
  phrasing_ops: 3
  slug: prime-intellect-user-api
artifact_total: 118
collections:
- collection_type: postman
  name: Prime Intellect Compute admin-clusters API
  slug: postman-prime-intellect-admin-clusters-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters admin-users API
  slug: postman-prime-intellect-admin-users-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Availability API
  slug: postman-prime-intellect-availability-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Billing API
  slug: postman-prime-intellect-billing-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Disks API
  slug: postman-prime-intellect-disks-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters evals API
  slug: postman-prime-intellect-evals-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Feedback API
  slug: postman-prime-intellect-feedback-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters FRP Plugin API
  slug: postman-prime-intellect-frp-plugin-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters hosted-evaluations API
  slug: postman-prime-intellect-hosted-evaluations-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Images API
  slug: postman-prime-intellect-images-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Inference API
  slug: postman-prime-intellect-inference-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Pods API
  slug: postman-prime-intellect-pods-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Sandbox API
  slug: postman-prime-intellect-sandbox-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Secrets API
  slug: postman-prime-intellect-secrets-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters SSH Keys API
  slug: postman-prime-intellect-ssh-keys-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters teams API
  slug: postman-prime-intellect-teams-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Template API
  slug: postman-prime-intellect-template-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters training API
  slug: postman-prime-intellect-training-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Tunnel API
  slug: postman-prime-intellect-tunnel-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters user API
  slug: postman-prime-intellect-user-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters API
  slug: open-prime-intellect-admin-clusters-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters admin-users API
  slug: open-prime-intellect-admin-users-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Availability API
  slug: open-prime-intellect-availability-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Billing API
  slug: open-prime-intellect-billing-api
- collection_type: open
  name: Prime Intellect Compute API
  slug: open-prime-intellect-compute-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Disks API
  slug: open-prime-intellect-disks-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters evals API
  slug: open-prime-intellect-evals-api
- collection_type: open
  name: Prime Intellect Evaluations API
  slug: open-prime-intellect-evaluations-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Feedback API
  slug: open-prime-intellect-feedback-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters FRP Plugin API
  slug: open-prime-intellect-frp-plugin-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters hosted-evaluations API
  slug: open-prime-intellect-hosted-evaluations-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Images API
  slug: open-prime-intellect-images-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Inference API
  slug: open-prime-intellect-inference-api
- collection_type: open
  name: Prime Intellect Platform API
  slug: open-prime-intellect-platform-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Pods API
  slug: open-prime-intellect-pods-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Sandbox API
  slug: open-prime-intellect-sandbox-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Secrets API
  slug: open-prime-intellect-secrets-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters SSH Keys API
  slug: open-prime-intellect-ssh-keys-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters teams API
  slug: open-prime-intellect-teams-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Template API
  slug: open-prime-intellect-template-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters training API
  slug: open-prime-intellect-training-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Tunnel API
  slug: open-prime-intellect-tunnel-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters user API
  slug: open-prime-intellect-user-api
common:
- group: design
  href: https://artifacts.apis.io/prime-intellect/rules/prime-intellect-rules.yml
  title: ''
  type: Spectral
  url: rules/prime-intellect-rules.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/rules/prime-intellect-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/prime-intellect-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/vocabulary/prime-intellect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prime-intellect-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prime-intellect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/data-model/prime-intellect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prime-intellect-data-model.yml
- group: build
  href: https://artifacts.apis.io/prime-intellect/cli/prime-intellect-cli.yml
  title: ''
  type: CLI
  url: cli/prime-intellect-cli.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/conventions/prime-intellect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prime-intellect-conventions.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/conventions/prime-intellect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prime-intellect-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.primeintellect.ai/
- group: design
  href: https://artifacts.apis.io/prime-intellect/errors/prime-intellect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prime-intellect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prime-intellect/conformance/prime-intellect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prime-intellect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prime-intellect/llms/prime-intellect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prime-intellect-llms.txt
- group: other
  href: https://artifacts.apis.io/prime-intellect/a2a/prime-intellect-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prime-intellect-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prime-intellect/well-known/prime-intellect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prime-intellect-well-known.yml
- group: other
  href: https://artifacts.apis.io/prime-intellect/hosts/prime-intellect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prime-intellect-hosts.yml
- group: build
  href: https://artifacts.apis.io/prime-intellect/integrations/prime-intellect-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prime-intellect-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prime-intellect/vendors/prime-intellect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prime-intellect-vendors.yml
- group: build
  href: https://artifacts.apis.io/prime-intellect/packages/prime-intellect-packages.yml
  title: ''
  type: Packages
  url: packages/prime-intellect-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.primeintellect.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.primeintellect.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primeintellect.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.primeintellect.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.primeintellect.ai/hosted-training/getting-started
- group: auth
  href: https://artifacts.apis.io/prime-intellect/security/prime-intellect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prime-intellect-trust-center.yml
- group: other
  href: https://artifacts.apis.io/prime-intellect/capabilities/prime-intellect-capability-edges.yml
  title: Prime Intellect Business Capability Map
  type: CapabilityMap
  url: capabilities/prime-intellect-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/prime-intellect/overview
- group: agent
  href: https://artifacts.apis.io/prime-intellect/agentic-access/prime-intellect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prime-intellect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/security/prime-intellect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prime-intellect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/security/prime-intellect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-intellect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/authentication/prime-intellect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prime-intellect-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.primeintellect.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.primeintellect.ai
- group: start
  title: ''
  type: Portal
  url: https://app.primeintellect.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.primeintellect.ai/api-reference/introduction
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.primeintellect.ai/openapi.json
- group: auth
  title: ''
  type: Authentication
  url: https://docs.primeintellect.ai/api-reference/api-keys
- group: build
  title: ''
  type: CLI
  url: https://docs.primeintellect.ai/cli-reference/introduction
- group: build
  title: Prime CLI & Python SDK
  type: SDKs
  url: https://github.com/PrimeIntellect-ai/prime
- group: build
  title: prime (PyPI)
  type: SDKs
  url: https://pypi.org/project/prime/
- group: build
  title: prime-sandboxes (PyPI)
  type: SDKs
  url: https://pypi.org/project/prime-sandboxes/
- group: other
  title: verifiers — RL environments + evals library
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/verifiers
- group: other
  title: prime-rl — async RL training framework
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/prime-rl
- group: other
  title: renderers — programmable chat templates
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/renderers
- group: other
  title: research-environments
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/research-environments
- group: other
  title: community-environments
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/community-environments
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PrimeIntellect-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/PrimeIntellect
- group: company
  title: ''
  type: Blog
  url: https://www.primeintellect.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.primeintellect.ai/hosted-training/models-and-pricing
- group: commercial
  href: https://artifacts.apis.io/prime-intellect/plans/prime-intellect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prime-intellect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prime-intellect/rate-limits/prime-intellect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prime-intellect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prime-intellect/finops/prime-intellect-finops.yml
  title: ''
  type: FinOps
  url: finops/prime-intellect-finops.yml
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/primeintellect
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PrimeIntellect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/primeintellect-ai
- group: other
  title: ''
  type: Events
  url: https://luma.com/primeintellect
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/PrimeIntellect
- group: operate
  title: ''
  type: Contact
  url: https://www.primeintellect.ai/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/primeintellect-ai/prime-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/primeintellect-ai/prime-rl
created: '2026-05-25'
description: 'Prime Intellect is a San Francisco–based startup building an open and decentralized stack for developing and improving AI agents through reinforcement learning. The company combines a 50+ provider GPU compute marketplace (single-node and 1–256 GPU multi-node clusters across H100, H200, B200, and B300), a managed RL post-training service ("Lab") that fine-tunes Qwen3.5, Llama, NVIDIA Nemotron, and OpenAI gpt-oss base models against a 2,500+ environment library (the Environments Hub), secure remote Python sandboxes for agent code execution, OpenAI-compatible inference at api.pinference.ai with LoRA adapter deployments, and an evaluations service that runs against the same environments. Prime Intellect is also the publisher of INTELLECT-3 (100B+ MoE trained with RL), INTELLECT-2 (32B trained via distributed RL), and the SYNTHETIC-2 dataset of four million reasoning traces, and develops the open-source `verifiers` RL library and the `prime-rl` async RL training framework. Everything
  is exposed via a single bearer-token REST API at api.primeintellect.ai, a `prime` Python CLI/SDK (PyPI: `prime`, lightweight `prime-sandboxes`), and the OpenAI protocol on the inference plane.'
finops:
- has_sources: true
  method: derived
  name: Prime Intellect Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: prime-intellect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prime-intellect.png
json_schemas:
- name: AddMemberRequest
  property_count: 3
  slug: prime-intellect-add-member-request
- name: AddPoolMembersRequest
  property_count: 1
  slug: prime-intellect-add-pool-members-request
- name: Body_request_cluster_node_reboot_api_v1_model_factory_clusters__cluster_id__nodes__node_name__reboot_post
  property_count: 1
  slug: prime-intellect-body-request-cluster-node-reboot-api-v1-model-factory-clusters-cluster-id-nodes-node-name-reboot-post
- name: ChatCompletionRequest
  property_count: 7
  slug: prime-intellect-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: prime-intellect-chat-completion-response
- name: ClusterMemberResponse
  property_count: 8
  slug: prime-intellect-cluster-member-response
- name: ClusterNodeMetricsResponse
  property_count: 11
  slug: prime-intellect-cluster-node-metrics-response
- name: DeployClusterRequest
  property_count: 10
  slug: prime-intellect-deploy-cluster-request
- name: Prime Intellect Evaluation
  property_count: 10
  slug: prime-intellect-evaluation
- name: ExecCredential
  property_count: 3
  slug: prime-intellect-exec-credential
- name: FactoryNodesResponse
  property_count: 4
  slug: prime-intellect-factory-nodes-response
- name: FactoryStatusResponse
  property_count: 3
  slug: prime-intellect-factory-status-response
- name: FactoryUtilizationResponse
  property_count: 5
  slug: prime-intellect-factory-utilization-response
- name: FactoryWorkloadsResponse
  property_count: 5
  slug: prime-intellect-factory-workloads-response
- name: GenericPaginationResponse[List[APITokenConfig]]
  property_count: 5
  slug: prime-intellect-generic-pagination-response-list-apitoken-config
- name: MetricsAccepted
  property_count: 2
  slug: prime-intellect-metrics-accepted
- name: ModelList
  property_count: 2
  slug: prime-intellect-model-list
- name: PackageDetail
  property_count: 25
  slug: prime-intellect-package-detail
- name: PackageResolution
  property_count: 11
  slug: prime-intellect-package-resolution
- name: Prime Intellect Pod
  property_count: 12
  slug: prime-intellect-pod
- name: PublicTailscaleCredential
  property_count: 3
  slug: prime-intellect-public-tailscale-credential
- name: ReleaseCreate
  property_count: 5
  slug: prime-intellect-release-create
- name: ReleaseDetail
  property_count: 15
  slug: prime-intellect-release-detail
- name: ReserveK8sPoolRequest
  property_count: 6
  slug: prime-intellect-reserve-k8s-pool-request
- name: ResizeClusterRequest
  property_count: 1
  slug: prime-intellect-resize-cluster-request
- name: ResizeClusterResponse
  property_count: 3
  slug: prime-intellect-resize-cluster-response
- name: Prime Intellect Sandbox
  property_count: 8
  slug: prime-intellect-sandbox
- name: ScaleK8sPoolRequest
  property_count: 2
  slug: prime-intellect-scale-k8s-pool-request
- name: SlurmClusterConnectionResponse
  property_count: 4
  slug: prime-intellect-slurm-cluster-connection-response
- name: TaskDetail
  property_count: 13
  slug: prime-intellect-task-detail
- name: TaskUploadStart
  property_count: 8
  slug: prime-intellect-task-upload-start
- name: Prime Intellect Training Run
  property_count: 10
  slug: prime-intellect-training-run
jsonld:
- class_count: 0
  name: Prime Intellect Context
  property_count: 8
  slug: prime-intellect-context
layout: provider
modified: '2026-05-25'
name: Prime Intellect
nav: Providers
network: true
overview: 'Prime Intellect publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Sandbox API, Training API, Inference API, and 25 more. Tagged areas include Artificial Intelligence, Reinforcement Learning, GPU Compute, Decentralized Compute, and Foundation Models.


  The Prime Intellect catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Prime Intellect''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, developer portal, API reference, and 53 more developer resources.'
plans:
- name: Prime Intellect Plans Pricing
  plan_count: 12
  slug: prime-intellect-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Prime Intellect Rate Limits
  slug: prime-intellect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Prime Intellect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: prime-intellect-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Prime Intellect API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 16
  slug: prime-intellect-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 88.8
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prime-intellect/prime-intellect-2026-06-20T192203.png
security:
- kind: authentication
  name: Prime Intellect Authentication
  slug: prime-intellect-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prime Intellect Domain Security
  slug: prime-intellect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prime Intellect Vulnerability Disclosure
  slug: prime-intellect-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Prime Intellect Trust Center
  slug: prime-intellect-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: prime-intellect-create-and-retrieve-pod
  slug: prime-intellect-create-and-retrieve-pod
  url: https://artifacts.apis.io/prime-intellect/skills/prime-intellect-create-and-retrieve-pod.md
- name: prime-intellect-factory-monitor
  slug: prime-intellect-factory-monitor
  url: https://artifacts.apis.io/prime-intellect/skills/prime-intellect-factory-monitor.md
- name: prime-intellect-publish-package-release
  slug: prime-intellect-publish-package-release
  url: https://artifacts.apis.io/prime-intellect/skills/prime-intellect-publish-package-release.md
- name: prime-intellect-revoke-token
  slug: prime-intellect-revoke-token
  url: https://artifacts.apis.io/prime-intellect/skills/prime-intellect-revoke-token.md
slug: prime-intellect
tags:
- Artificial Intelligence
- Reinforcement Learning
- GPU Compute
- Decentralized Compute
- Foundation Models
- Inference
- Sandbox
- Training
- Environment
- Evaluation
- LoRA
- Open Source
- Agents
- Model Training
website: https://www.primeintellect.ai
---
