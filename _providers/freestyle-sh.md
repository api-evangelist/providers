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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 142
  human_in_the_loop: 7
  name: Freestyle Agentic Access
  operation_count: 268
  slug: freestyle-sh-agentic-access
  summary_line: 268 operations · 142 acting · 7 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: The Auth API from Freestyle — 2 operation(s) for auth.
  name: Freestyle Auth API
  phrasing_intents:
  - id: handle_get_background_request
    intent: Get the result of a background request
    question: How do I fetch the stored response of a backgrounded request once it finishes?
  - id: handle_whoami
    intent: Get the current authenticated user
    question: Who am I authenticated as right now?
  phrasing_ops: 2
  slug: freestyle-sh-auth-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for managing SSL certificates.
  name: Freestyle Certs API
  phrasing_intents:
  - id: handle_verify_wildcard
    intent: Provision a wildcard SSL certificate
    question: How do I get a wildcard certificate for a subdomain of my verified domain?
  phrasing_ops: 1
  slug: freestyle-sh-certs-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: The Cron API from Freestyle — 5 operation(s) for cron.
  name: Freestyle Cron API
  phrasing_intents:
  - id: handle_list_schedules
    intent: List cron schedules
    question: Which cron schedules are set up for a deployment?
  - id: handle_create_schedule
    intent: Schedule a cron job
    question: How do I run a serverless function on a recurring cron schedule?
  - id: handle_get_schedule
    intent: Get a cron schedule
    question: What cron expression and retries does a schedule use?
  - id: handle_delete_schedule
    intent: Delete a cron schedule
    question: How do I stop a cron schedule from running?
  - id: handle_update_schedule
    intent: Update a cron schedule
    question: Can I change the cron expression of an existing schedule?
  - id: handle_list_schedule_executions
    intent: List a cron schedule's executions
    question: Did my cron job succeed or fail in its last few runs?
  - id: handle_get_metrics_timeline
    intent: Get a cron schedule's metrics timeline
    question: How has a cron schedule's success rate trended over time?
  - id: handle_get_schedule_success_rate
    intent: Get a cron schedule's success rate
    question: What percentage of my cron runs succeeded?
  phrasing_ops: 8
  slug: freestyle-sh-cron-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for managing DNS records.
  name: Freestyle DNS API
  phrasing_intents:
  - id: handle_list_records
    intent: List DNS records for a domain
    question: What DNS records are set up for my domain?
  - id: handle_create_record
    intent: Create a DNS record
    question: How do I add a CNAME record to a domain?
  - id: handle_delete_record
    intent: Delete a DNS record
    question: How do I remove a DNS record from a domain?
  phrasing_ops: 3
  slug: freestyle-sh-dns-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for running code. Send the code using the [execute](#tag/execute/POST/execute/v1/execute) endpoint, and you'll get the output back. Works with any TypeScript or JavaScript code + handles any node
  name: Freestyle Execute API
  phrasing_intents:
  - id: handle_list_execute_runs
    intent: List code execution runs
    question: Which code executions have I run recently?
  - id: handle_get_execute_run
    intent: Get an execution run
    question: What happened in one of my code executions?
  - id: handle_get_execute_run_output
    intent: Get saved output from an execution
    question: Where can I read the saved output of a code run?
  - id: handle_execute_script_v3
    intent: Run a JavaScript or TypeScript script
    question: How do I run a JavaScript or TypeScript module on demand?
  phrasing_ops: 4
  slug: freestyle-sh-execute-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for managing git repositories and accessing git objects like commits, trees, blobs, tags, and refs.
  name: Freestyle Git API
  phrasing_intents:
  - id: handle_list_repositories
    intent: List repositories
    question: Which repositories do I have in Freestyle?
  - id: handle_create_repo
    intent: Create a repository
    question: How do I create a new repository?
  - id: handle_get_default_branch
    intent: Get a repository's default branch
    question: What is the default branch of a repository?
  - id: handle_set_default_branch
    intent: Set a repository's default branch
    question: How do I change which branch is the default?
  - id: get_github_sync
    intent: Get GitHub sync settings
    question: Is my repository synced with GitHub?
  - id: configure_github_sync
    intent: Link a repository to GitHub
    question: How do I sync my Freestyle repository with a GitHub repo?
  - id: remove_github_sync
    intent: Stop GitHub sync
    question: How do I stop my repository syncing with GitHub?
  - id: handle_get_visibility
    intent: Get a repository's visibility
    question: Is my repository public or private?
  phrasing_ops: 38
  slug: freestyle-sh-git-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for managing identities and access tokens.
  name: Freestyle Identity API
  phrasing_intents:
  - id: handle_list_identities
    intent: List identities created by my account
    question: Which identities have I created on Freestyle?
  - id: handle_create_identity
    intent: Create an identity for the Git server
    question: How do I create an identity that can authenticate with the Git server?
  - id: handle_delete_identity
    intent: Delete an identity and revoke its permissions
    question: How do I delete an identity and revoke every permission it holds?
  - id: handle_list_git_permissions
    intent: List a Git identity's repository permissions
    question: Which repositories does a given Git identity have access to?
  - id: handle_describe_git_permission
    intent: Get a Git identity's access level on one repo
    question: What access level does a Git identity have on a specific repository?
  - id: handle_update_git_permission
    intent: Change a Git identity's permission on a repo
    question: How do I change an existing Git permission on a repository?
  - id: handle_grant_git_permission
    intent: Grant a Git identity permission on a repo
    question: How do I give a Git identity access to a repository?
  - id: handle_revoke_git_permission
    intent: Revoke a Git identity's permission on a repo
    question: How do I take away a Git identity's access to a repository?
  phrasing_ops: 16
  slug: freestyle-sh-identity-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: APIs for observability.
  name: Freestyle Observability API
  phrasing_intents:
  - id: handle_get_logs
    intent: Search structured logs across services
    question: How do I find logs for a specific VM or deployment?
  phrasing_ops: 1
  slug: freestyle-sh-observability-api
- baseURL: https://api.freestyle.sh
  baseurl_source: spec
  description: 'APIs for deploying websites. We handle node modules caching, scaling, certificates and the whole end to end process. Send the code using the [deploy](#tag/web/POST/web/v1/deploy) endpoint, and you''ll '
  name: Freestyle Web API
  phrasing_intents:
  - id: handle_deploy_web_v2
    intent: Deploy a static website
    question: How do I push a static site to Freestyle?
  - id: handle_list_web_deploys
    intent: List web deployments
    question: Which websites have I deployed?
  - id: handle_get_web_deploy_details
    intent: Get details of a web deployment
    question: What is the status of a deployed website?
  - id: handle_fetch_deployment
    intent: Fetch content from a deployment
    question: How do I fetch the rendered output of a deployed site?
  - id: putWebV1DeploymentsByDeploymentIdFetch
    intent: Fetch content from a deployment with PUT
    question: Can I PUT to a web deploy's fetch endpoint?
  - id: postWebV1DeploymentsByDeploymentIdFetch
    intent: Fetch content from a deployment with POST
    question: Can I POST to a web deploy's fetch endpoint?
  - id: deleteWebV1DeploymentsByDeploymentIdFetch
    intent: Send a DELETE request to a deployed site
    question: How do I send a DELETE request to a deployed site through its fetch endpoint?
  - id: optionsWebV1DeploymentsByDeploymentIdFetch
    intent: Fetch content from a deployment with OPTIONS
    question: Can I OPTIONS a web deploy's fetch endpoint?
  phrasing_ops: 10
  slug: freestyle-sh-web-api
- description: 'Run any call server-side and poll for its result: send `x-freestyle-background-after-secs: <n>` on the original request, and if it outlives that window you get a `202` with a request id to poll here. '
  name: Freestyle Background requests API
  phrasing_intents:
  - id: get_background_request
    intent: Poll a background request (legacy)
    question: How do I check whether a background request has finished?
  - id: getV5BackgroundRequestsByRequestId
    intent: Poll a background request (v5)
    question: How do I poll a background request on the v5 API?
  phrasing_ops: 2
  slug: freestyle-sh-background-requests-api
- description: Read and write files inside a running VM
  name: Freestyle Filesystem API
  phrasing_intents:
  - id: read_dir
    intent: List a directory inside a VM
    question: What files and subdirectories are in a folder inside my VM?
  - id: path_exists
    intent: Check whether a path exists in a VM
    question: Is a given file or directory path present inside my VM?
  - id: make_dir
    intent: Create a directory inside a VM
    question: How do I create a new folder inside a VM?
  - id: read_file
    intent: Read a file from a VM
    question: How do I read a file stored inside my VM?
  - id: remove_path
    intent: Delete a file or directory from a VM
    question: How do I delete a file or directory inside a VM?
  - id: stat_path
    intent: Get metadata for a VM path
    question: What size, mode and modification time does a VM path have?
  - id: begin_upload
    intent: Start a chunked upload to a VM
    question: How do I upload a large file into a VM in chunks?
  - id: upload_status
    intent: Check a chunked upload's progress
    question: How far along is a large file upload to my VM?
  phrasing_ops: 24
  slug: freestyle-sh-filesystem-api
- description: The Firewall API from Freestyle — 6 operation(s) for firewall.
  name: Freestyle Firewall API
  phrasing_intents:
  - id: evaluate_firewall
    intent: Check whether a connection would be allowed
    question: Would a connection from my laptop to a VM be allowed by my firewall?
  - id: list_firewall_rules
    intent: List firewall rules
    question: What firewall rules are in place on my account?
  - id: create_firewall_rule
    intent: Allow traffic between two places
    question: How do I allow traffic from my laptop to a VM?
  - id: get_firewall_rule
    intent: Get a firewall rule
    question: What does a specific firewall rule allow or deny?
  - id: delete_firewall_rule
    intent: Delete a firewall rule
    question: How do I remove a firewall rule?
  - id: postV5FirewallEvaluate
    intent: Check a connection against firewall rules
    question: Can I test a connection against my firewall rules without saving anything?
  - id: getV5FirewallRules
    intent: List firewall rules (v5)
    question: What firewall rules exist in the v5 API?
  - id: postV5FirewallRules
    intent: Allow traffic with a v5 firewall rule
    question: How do I allow traffic between two places using the v5 firewall?
  phrasing_ops: 10
  slug: freestyle-sh-firewall-api
- description: The Hardware API from Freestyle — 4 operation(s) for hardware.
  name: Freestyle Hardware API
  phrasing_intents:
  - id: list_hardware
    intent: List hardware machines on private networks
    question: Which physical machines are attached to my private networks?
  - id: get_hardware_power
    intent: Read a machine's power status
    question: Is a machine's power live, and how much of its rate limit is left?
  - id: set_hardware_power
    intent: Switch a machine's power
    question: Can I cycle a machine's power to force a reboot?
  - id: getV5Hardware
    intent: List hardware machines (v5)
    question: Which machines are attached to my private networks according to v5?
  - id: getV5HardwareByHardwareIdPower
    intent: Read a machine's power status (v5)
    question: Is a machine's power live according to v5?
  - id: postV5HardwareByHardwareIdPower
    intent: Switch a machine's power (v5)
    question: Can I cycle a machine's power with the v5 power switch?
  phrasing_ops: 6
  slug: freestyle-sh-hardware-api
- description: 'Scoped access for your end users: identities, tokens, and per-VM grants'
  name: Freestyle Identities API
  phrasing_intents:
  - id: list_identities
    intent: List identities (legacy v2)
    question: Which identities exist in my account on the older v2 API?
  - id: create_identity
    intent: Create an identity (legacy v2)
    question: How do I create a new identity on the older v2 API?
  - id: describe_identity
    intent: Describe an identity (legacy v2)
    question: What are the details of one identity on the older v2 API?
  - id: delete_identity
    intent: Delete an identity (legacy v2)
    question: How do I delete an identity and all its tokens and grants on the older v2 API?
  - id: list_vm_permissions
    intent: List VM grants (legacy v2)
    question: Which VMs has a given identity been granted access to on the older v2 API?
  - id: grant_vm_permission
    intent: Grant an identity access to a VM (legacy v2)
    question: How do I give an identity access to a specific VM on the older v2 API?
  - id: describe_vm_permission
    intent: Describe an identity's VM grant (legacy v2)
    question: What does a specific identity's grant on a VM look like on the older v2 API?
  - id: revoke_vm_permission
    intent: Revoke an identity's VM access (legacy v2)
    question: How do I revoke an identity's access to a VM on the older v2 API?
  phrasing_ops: 24
  slug: freestyle-sh-identities-api
- description: Capture a VM's exact state, memory and disk, and boot new VMs from it
  name: Freestyle Snapshots API
  phrasing_intents:
  - id: list_snapshots
    intent: List snapshots (v3)
    question: Which snapshots have been taken from a particular VM?
  - id: get_snapshot
    intent: Get a snapshot (v3)
    question: How do I look up a snapshot by its slug?
  - id: delete_snapshot
    intent: Delete a snapshot (v3)
    question: How do I permanently delete a snapshot?
  - id: update_snapshot
    intent: Rename or relabel a snapshot (v3)
    question: Can I change a snapshot's display name or slug?
  - id: getV5Snapshots
    intent: List snapshots (v5)
    question: Which snapshots exist in the v5 API?
  - id: getV5SnapshotsBySnapshotIdOrSlug
    intent: Get a snapshot (v5)
    question: How do I fetch a v5 snapshot by slug?
  - id: deleteV5SnapshotsBySnapshotIdOrSlug
    intent: Delete a snapshot (v5)
    question: How do I delete a snapshot with the v5 API?
  - id: patchV5SnapshotsBySnapshotIdOrSlug
    intent: Update a snapshot's name, slug or expiry
    question: Can I change how long a snapshot lasts after it was taken?
  phrasing_ops: 10
  slug: freestyle-sh-snapshots-api
- description: The TLS API from Freestyle — 8 operation(s) for tls.
  name: Freestyle TLS API
  phrasing_intents:
  - id: list_tls_rules
    intent: List TLS rules
    question: Which TLS rules allow traffic to a given domain?
  - id: create_tls_rule
    intent: Allow a TLS session to a domain
    question: How do I allow traffic to a domain over TLS?
  - id: list_tls_forward_auth
    intent: List TLS forward auth checks
    question: What reusable HTTP authorization checks do I have for TLS ingress?
  - id: create_tls_forward_auth
    intent: Create a TLS forward auth check
    question: How do I check a visitor's identity before forwarding them to a VM over TLS?
  - id: get_tls_forward_auth
    intent: Get a TLS forward auth check
    question: What URL and timeout does one TLS forward auth check use?
  - id: update_tls_forward_auth
    intent: Replace a TLS forward auth check
    question: How do I rotate the static headers on an existing TLS forward auth check?
  - id: delete_tls_forward_auth
    intent: Delete a TLS forward auth check
    question: How do I delete a TLS forward auth check I no longer use?
  - id: get_tls_rule
    intent: Get a TLS rule
    question: What source, destination and transform does one TLS rule have?
  phrasing_ops: 20
  slug: freestyle-sh-tls-api
- description: The Tunnels API from Freestyle — 8 operation(s) for tunnels.
  name: Freestyle Tunnels API
  phrasing_intents:
  - id: list_tunnels
    intent: List tunnels (legacy v4)
    question: Which legacy tunnels do I have?
  - id: create_tunnel
    intent: Create a tunnel
    question: How do I create a tunnel that reaches my VPCs?
  - id: get_tunnel
    intent: Get a tunnel (legacy v4)
    question: What networks is a legacy tunnel attached to?
  - id: delete_tunnel
    intent: Delete a tunnel (legacy v4)
    question: How do I delete a tunnel and detach all its networks?
  - id: update_tunnel
    intent: Rename or relabel a tunnel (legacy v4)
    question: Can I rename a tunnel without changing its key or routes?
  - id: rotate_tunnel_key
    intent: Rotate a tunnel's keys (legacy v4)
    question: How do I rotate a tunnel's keys after losing the config?
  - id: attach_vpc_to_tunnel
    intent: Attach a VPC to a tunnel (legacy v4)
    question: How do I attach a VPC to a tunnel so my client can reach it?
  - id: detach_vpc_from_tunnel
    intent: Detach a VPC from a tunnel (legacy v4)
    question: How do I detach a VPC from a tunnel?
  phrasing_ops: 17
  slug: freestyle-sh-tunnels-api
- description: Boot, control, and run commands in your VMs
  name: Freestyle VMs API
  phrasing_intents:
  - id: list_vms
    intent: List VMs (v5)
    question: Which VMs are running on my account?
  - id: create_vm
    intent: Boot a new VM (v5)
    question: How do I boot a new VM from a snapshot?
  - id: get_vm
    intent: Get a VM (v5)
    question: What are the details of one VM?
  - id: delete_vm
    intent: Destroy a VM (v5)
    question: How do I permanently destroy a VM?
  - id: update_vm
    intent: Rename, relabel or change a VM's idle timeout (v5)
    question: Can I rename a VM or change its display name?
  - id: exec_vm
    intent: Run a command in a VM (v5)
    question: How do I run a shell command inside a VM and wait for it to finish?
  - id: update_vm_networks
    intent: Attach or detach a VM from private networks (v5)
    question: How do I attach a VM to a private network?
  - id: pause_vm
    intent: Pause a running VM (v5)
    question: How do I freeze a running VM so I can resume it later?
  phrasing_ops: 35
  slug: freestyle-sh-vms-api
- description: Private networks your VMs can share
  name: Freestyle VPCs API
  phrasing_intents:
  - id: list_vpcs
    intent: List VPCs (v5)
    question: Which private networks do I have?
  - id: create_vpc
    intent: Create a VPC (v5)
    question: How do I create a private network?
  - id: get_vpc
    intent: Get a VPC (v5)
    question: What are the details of one v5 VPC?
  - id: delete_vpc
    intent: Delete a VPC (v5)
    question: How do I delete a private network?
  - id: update_vpc
    intent: Rename or relabel a VPC (v5)
    question: Can I rename a v5 VPC?
  - id: list_vpc_ips
    intent: List addresses reserved in a VPC (v5)
    question: Which IP addresses are reserved in a v5 VPC?
  - id: list_vpc_tunnels
    intent: List tunnels on a VPC (v5)
    question: Which tunnels are attached to a v5 VPC?
  - id: getVpcs
    intent: List VPCs (legacy)
    question: What does the legacy vpcs endpoint return?
  phrasing_ops: 14
  slug: freestyle-sh-vpcs-api
- description: The Customers API from Freestyle, for customers.
  name: Freestyle Customers API
  phrasing_intents:
  - id: upsert_customer
    intent: Create or update a customer
    question: How do I add a new customer to my account?
  - id: get_customer
    intent: Get a customer
    question: What are the details of a customer?
  phrasing_ops: 2
  slug: freestyle-sh-customers-api
- baseURL: https://api.freestyle.sh
  baseurl_source: declared
  description: APIs for managing domains. This is only relevant when you want to start to deploy to custom domains. Please read this guide to understand how deployments work with custom domains.
  name: Freestyle Domains API
  phrasing_intents:
  - id: list_certificates
    intent: List certificates (v4)
    question: Which TLS certificates do I have?
  - id: request_wildcard
    intent: Request a wildcard certificate (v4)
    question: How do I get a wildcard certificate for my domain?
  - id: list_domains
    intent: List domains (v4)
    question: Which domains do I hold?
  - id: get_placeholder_branding
    intent: Get placeholder branding (v4)
    question: What branding do my placeholder pages use?
  - id: set_placeholder_branding
    intent: Set placeholder branding (v4)
    question: How do I brand the placeholder pages for my domains?
  - id: delete_placeholder_branding
    intent: Remove placeholder branding (v4)
    question: How do I go back to the default placeholder branding?
  - id: getV5Certificates
    intent: List certificates (v5)
    question: Which certificates exist in the v5 API?
  - id: postV5CertificatesWildcard
    intent: Request a wildcard certificate (v5)
    question: How do I request a wildcard certificate in v5?
  phrasing_ops: 31
  slug: freestyle-sh-domains-api
artifact_total: 121
collections:
- collection_type: postman
  name: Freestyle Cron Auth API
  slug: postman-freestyle-sh-auth-api
- collection_type: postman
  name: Freestyle Cron Auth Certs API
  slug: postman-freestyle-sh-certs-api
- collection_type: postman
  name: Freestyle Auth Cron API
  slug: postman-freestyle-sh-cron-api
- collection_type: postman
  name: Freestyle Cron Auth DNS API
  slug: postman-freestyle-sh-dns-api
- collection_type: postman
  name: Freestyle Cron Auth Domains API
  slug: postman-freestyle-sh-domains-api
- collection_type: postman
  name: Freestyle Cron Auth Execute API
  slug: postman-freestyle-sh-execute-api
- collection_type: postman
  name: Freestyle Cron Auth Git API
  slug: postman-freestyle-sh-git-api
- collection_type: postman
  name: Freestyle Cron Auth Identity API
  slug: postman-freestyle-sh-identity-api
- collection_type: postman
  name: Freestyle Cron Auth Observability API
  slug: postman-freestyle-sh-observability-api
- collection_type: postman
  name: Freestyle Cron Auth VM API
  slug: postman-freestyle-sh-vm-api
- collection_type: postman
  name: Freestyle Cron Auth Web API
  slug: postman-freestyle-sh-web-api
- collection_type: open
  name: Freestyle Cron API
  slug: open-freestyle-cron-api
- collection_type: open
  name: Freestyle Domains API
  slug: open-freestyle-domains-api
- collection_type: open
  name: Freestyle Execute API
  slug: open-freestyle-execute-api
- collection_type: open
  name: Freestyle Git API
  slug: open-freestyle-git-api
- collection_type: open
  name: Freestyle Identity API
  slug: open-freestyle-identity-api
- collection_type: open
  name: Freestyle Observability API
  slug: open-freestyle-observability-api
- collection_type: open
  name: Freestyle Cron Auth API
  slug: open-freestyle-sh-auth-api
- collection_type: open
  name: Freestyle Cron Auth Certs API
  slug: open-freestyle-sh-certs-api
- collection_type: open
  name: Freestyle Auth Cron API
  slug: open-freestyle-sh-cron-api
- collection_type: open
  name: Freestyle Cron Auth DNS API
  slug: open-freestyle-sh-dns-api
- collection_type: open
  name: Freestyle Cron Auth Domains API
  slug: open-freestyle-sh-domains-api
- collection_type: open
  name: Freestyle Cron Auth Execute API
  slug: open-freestyle-sh-execute-api
- collection_type: open
  name: Freestyle Cron Auth Git API
  slug: open-freestyle-sh-git-api
- collection_type: open
  name: Freestyle Cron Auth Identity API
  slug: open-freestyle-sh-identity-api
- collection_type: open
  name: Freestyle Cron Auth Observability API
  slug: open-freestyle-sh-observability-api
- collection_type: open
  name: Freestyle Cron Auth VM API
  slug: open-freestyle-sh-vm-api
- collection_type: open
  name: Freestyle Cron Auth Web API
  slug: open-freestyle-sh-web-api
- collection_type: open
  name: Freestyle VMs API
  slug: open-freestyle-vm-api
- collection_type: open
  name: Freestyle Web Deployments API
  slug: open-freestyle-web-api
common:
- group: build
  href: https://artifacts.apis.io/freestyle-sh/packages/freestyle-sh-packages.yml
  title: ''
  type: Packages
  url: packages/freestyle-sh-packages.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/rules/freestyle-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/freestyle-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/rules/freestyle-sh-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/freestyle-sh-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/vocabulary/freestyle-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freestyle-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freestyle-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/data-model/freestyle-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freestyle-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/freestyle-sh/cli/freestyle-sh-cli.yml
  title: ''
  type: CLI
  url: cli/freestyle-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/errors/freestyle-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freestyle-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freestyle-sh/conformance/freestyle-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freestyle-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freestyle-sh/llms/freestyle-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freestyle-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/freestyle-sh/hosts/freestyle-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freestyle-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/freestyle-sh/integrations/freestyle-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/freestyle-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/freestyle-sh/vendors/freestyle-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freestyle-sh-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.freestyle.sh/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.freestyle.sh/llms.txt
- group: other
  href: https://artifacts.apis.io/freestyle-sh/capabilities/freestyle-sh-capability-edges.yml
  title: Freestyle Business Capability Map
  type: CapabilityMap
  url: capabilities/freestyle-sh-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.freestyle.sh/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/freestyle/overview
- group: agent
  href: https://artifacts.apis.io/freestyle-sh/agentic-access/freestyle-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freestyle-sh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freestyle-sh/security/freestyle-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freestyle-sh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freestyle-sh/authentication/freestyle-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freestyle-sh-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.freestyle.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freestyle.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freestyle.sh/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freestyle.sh/v2/about
- group: docs
  title: Freestyle Sandboxes OpenAPI
  type: OpenAPI
  url: https://api.freestyle.sh/openapi.json
- group: start
  title: Freestyle Admin Console
  type: Signup
  url: https://admin.freestyle.sh
- group: other
  title: Freestyle Dashboard
  type: Dashboard
  url: https://admin.freestyle.sh
- group: commercial
  title: Freestyle Pricing
  type: Pricing
  url: https://www.freestyle.sh/pricing
- group: company
  title: Freestyle Blog
  type: Blog
  url: https://www.freestyle.sh/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.freestyle.sh
- group: operate
  title: Freestyle Discord
  type: Forums
  url: https://discord.com/invite/YTRprVkdnz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freestyle.sh/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freestyle-sh
- group: build
  title: Freestyle Sandboxes SDKs (TypeScript)
  type: SDKs
  url: https://github.com/freestyle-sh/sandbox_sdks
- group: build
  title: Freestyle Sandboxes Python SDK
  type: SDKs
  url: https://github.com/freestyle-sh/sandbox-sdks-py
- group: build
  title: Freestyle Dev Machine CLI and SDK (rigkit)
  type: SDKs
  url: https://github.com/freestyle-sh/rigkit
- group: build
  title: Freestyle Auth (open source)
  type: Tools
  url: https://github.com/freestyle-sh/freestyle-auth
- group: build
  title: Adorable — Open Source Lovable
  type: Tools
  url: https://github.com/freestyle-sh/Adorable
- group: build
  title: Cloudstate — JavaScript Database Runtime
  type: Tools
  url: https://github.com/freestyle-sh/cloudstate
- group: build
  title: Freestyle Execute Chat example
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-execute-chat
- group: build
  title: Astro starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-astro-template
- group: build
  title: SvelteKit starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-sveltekit-template
- group: build
  title: Solid Start starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-solid-template
- group: build
  title: Next.js starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-next-template
- group: build
  title: Vite + React starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-vite-react
- group: build
  title: React Native starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-react-native-template
- group: build
  title: Deno starter template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-deno-template
- group: build
  title: Expo dev-server template
  type: CodeExamples
  url: https://github.com/freestyle-sh/freestyle-expo
- group: docs
  title: Node.js VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/node
- group: docs
  title: Python VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/python
- group: docs
  title: Bun VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/bun
- group: docs
  title: Deno VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/deno
- group: docs
  title: Ruby VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/ruby
- group: docs
  title: Java VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/java
- group: docs
  title: PostgreSQL VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/postgres
- group: docs
  title: OpenCode VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/opencode
- group: docs
  title: Web Terminal VM Integration
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/integrations/web-terminal
- group: docs
  title: Custom VM Integrations
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/custom-integrations
- group: docs
  title: VM CLI
  type: Documentation
  url: https://docs.freestyle.sh/v2/vms/cli
- group: docs
  title: Git CLI
  type: Documentation
  url: https://docs.freestyle.sh/v2/git/cli
- group: docs
  title: Deployments CLI
  type: Documentation
  url: https://docs.freestyle.sh/v2/serverless/deployments/cli
- group: docs
  title: Runs CLI
  type: Documentation
  url: https://docs.freestyle.sh/v2/serverless/runs/cli
- group: docs
  title: Domains CLI
  type: Documentation
  url: https://docs.freestyle.sh/v2/domains/cli
- group: commercial
  href: https://artifacts.apis.io/freestyle-sh/plans/freestyle-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freestyle-sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freestyle-sh/rate-limits/freestyle-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freestyle-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freestyle-sh/finops/freestyle-sh-finops.yml
  title: ''
  type: FinOps
  url: finops/freestyle-sh-finops.yml
- group: other
  href: https://artifacts.apis.io/freestyle-sh/privacy/freestyle-sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freestyle-sh-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.freestyle.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.freestyle.sh/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://freestyle.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://freestyle.sh/.well-known/skills/index.json
created: '2026-05-25T00:00:00.000Z'
description: Freestyle is the infrastructure for code you didn't write — VMs and Git for AI agents. The platform provides Linux microVMs that boot in under 600ms with live-fork, pause-resume, and persistent snapshots; a multi-tenant Git service with branchable filesystems, GitHub Sync, full-text search, and webhook triggers; an Execute (Serverless Runs) API for ephemeral JavaScript/TypeScript code; a Web Deployments API for hosted Node.js apps and static sites; Cron schedules; custom Domains with wildcard SSL; an Identity service for scoped per-user and per-agent access tokens; and Observability logs. Freestyle is a direct sandbox option for AI app builders, background agents, code review bots, and long-running assistants — a usage-priced alternative to running Anthropic's hosted Code Execution tool or building bespoke microVM infrastructure on Firecracker, Modal, or E2B.
features:
- Linux microVMs that boot in under 600ms with restored memory snapshots
- Live VM forking — clone a running VM into multiple copies in milliseconds
- Pause and resume — hibernate idle VMs and pay nothing while paused
- Snapshots (memory + disk) with persistent snapshot retention on Hobby+
- Multi-tenant Git hosting with branchable filesystems for AI agents
- GitHub bidirectional sync (pull, push, or both) per repository
- Full-text search across files, commit messages, and diffs
- Webhook triggers on commits and refs
- Per-repo and per-VM identity permissions with scoped access tokens
- Custom domains with verification, wildcard SSL, DNS record management, and deployment mappings
- Serverless Runs (execute) for ephemeral JS/TS code execution
- Serverless Deployments for hosted Node.js apps and static sites
- Cron schedules with execution history and metrics timeline
- Observability logs across VMs, deployments, runs, and identities
- First-class language integrations — Node.js, Bun, Deno, Python, uv, Ruby, Java, PostgreSQL, OpenCode, Web Terminal
- TypeScript and Python SDKs plus Vercel AI, LangGraph, and Mastra SDK adapters
- rigkit CLI for local dev machines
- SSH access to VMs
- Bearer-token auth (Authorization header) for all REST APIs
- Pricing per vCPU-hour, GiB-memory-hour, and GiB-storage-hour with daily free allowances
- Plan tiers Free, Hobby ($50/mo + usage), Pro ($500/mo + usage), Enterprise
finops:
- has_sources: true
  method: derived
  name: Freestyle Finops
  primary_unit: hour of vcpu
  service_category: ''
  slug: freestyle-sh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freestyle-sh.png
integrations:
- Anthropic Claude — Code Execution tool, Managed Agents, Skills (Freestyle sandbox positioned as an alternative or complement to Anthropic's hosted code execution sandbox)
- GitHub — bidirectional repo sync, GitHub Sync configuration per repo
- Vercel AI SDK — first-party adapter in sandbox_sdks
- LangGraph — first-party adapter in sandbox_sdks
- Mastra — first-party adapter in sandbox_sdks
- Node.js, Bun, Deno — first-class VM runtimes
- Python (with uv), Ruby, Java — first-class VM runtimes
- PostgreSQL — managed inside VMs
- OpenCode — VM integration
- Cloudstate — Freestyle's own JavaScript database runtime
- Adorable — Freestyle's own open-source Lovable-style AI app builder
- Astro, Next.js, SvelteKit, Solid Start, React Native, Expo, Vite — starter templates
json_schemas:
- name: Freestyle Repository
  property_count: 8
  slug: freestyle-repository
- name: Customer
  property_count: 9
  slug: freestyle-sh-customer
- name: DomainVerificationRequest
  property_count: 5
  slug: freestyle-sh-domain-verification-request
- name: DomainVerification
  property_count: 7
  slug: freestyle-sh-domain-verification
- name: DomainVerified
  property_count: 3
  slug: freestyle-sh-domain-verified
- name: FreestyleSandboxDomainMapping
  property_count: 8
  slug: freestyle-sh-freestyle-sandbox-domain-mapping
- name: PlaceholderBranding
  property_count: 4
  slug: freestyle-sh-placeholder-branding
- name: SetPlaceholderBrandingRequest
  property_count: 2
  slug: freestyle-sh-set-placeholder-branding-request
- name: Freestyle VM
  property_count: 7
  slug: freestyle-vm
jsonld:
- class_count: 0
  name: Freestyle Sh Context
  property_count: 13
  slug: freestyle-sh-context
layout: provider
modified: '2026-05-25'
name: Freestyle
nav: Providers
network: true
overview: 'Freestyle publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Auth API, Certs API, Cron API, and 18 more. Tagged areas include Artificial Intelligence, Agents, Sandbox, VMs, and MicroVM.


  The Freestyle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Freestyle''s developer surface includes CLI, changelog, API reference, authentication, developer portal, documentation, getting-started guide, and 65 more developer resources.'
plans:
- name: Freestyle Plans Pricing
  plan_count: 3
  slug: freestyle-sh-plans-pricing
- name: Freestyle Price Estimates
  plan_count: 0
  slug: freestyle-sh-price-estimates
random_paper: 3
rate_limits:
- limit_count: 4
  name: Freestyle Rate Limits
  slug: freestyle-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Freestyle — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: freestyle-sh-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Freestyle API Rules
  rule_count: 60
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 20
  slug: freestyle-sh-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.51
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 84.3
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 42.9
      derived: 0
      marker_coverage: 42.9
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/freestyle-sh/freestyle-sh-2026-06-20T181533.png
security:
- kind: authentication
  name: Freestyle Authentication
  slug: freestyle-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freestyle Domain Security
  slug: freestyle-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: freestyle-sh-create-identity-and-token
  slug: freestyle-sh-create-identity-and-token
  url: https://artifacts.apis.io/freestyle-sh/skills/freestyle-sh-create-identity-and-token.md
- name: freestyle-sh-deploy-website
  slug: freestyle-sh-deploy-website
  url: https://artifacts.apis.io/freestyle-sh/skills/freestyle-sh-deploy-website.md
- name: freestyle-sh-execute-script-and-fetch-output
  slug: freestyle-sh-execute-script-and-fetch-output
  url: https://artifacts.apis.io/freestyle-sh/skills/freestyle-sh-execute-script-and-fetch-output.md
- name: freestyle-sh-upsert-get-customer
  slug: freestyle-sh-upsert-get-customer
  url: https://artifacts.apis.io/freestyle-sh/skills/freestyle-sh-upsert-get-customer.md
slug: freestyle-sh
solutions:
- VMs and Git for AI Agents — give agents real Linux VMs with a Git-backed branchable filesystem, replacing per-step container snapshots with full-machine VM snapshots
- Multi-tenant App Hosting — every end user or AI project gets its own VM, repo, and custom domain
- AI Code Sandboxing — safer alternative to running LLM-generated code in your own process, with egress control and microVM isolation
- Background Agent Infrastructure — persistent VMs that pause when idle and resume on event for long-running agentic workloads
tags:
- Artificial Intelligence
- Agents
- Sandbox
- VMs
- MicroVM
- Version Control
- Code Execution
- JavaScript
- TypeScript
- Serverless
- Hosting
- Developer Tools
- Infrastructure
use_cases:
- AI app builders (Lovable, Bolt, V0 style) provisioning a sandbox VM per project with cloned source, dev servers, and *.style.dev preview domains
- Background agents (Devin, Cursor Agent style) forking a base VM into parallel workers — one builds the API, one builds the UI, one writes tests
- Code review bots (CodeRabbit, Greptile style) cloning a repo at a PR SHA, running lint/test, and posting a Claude-generated review
- Long-running AI assistants (Claude, OpenClaw, Cowork style) using a persistent VM with 60s idle pause to keep per-user state at $0 cost between turns
- LLM code-interpreter style — execute model-generated code safely in an isolated microVM with egress control
- Sandboxed AI agent evals on ephemeral microVMs (one VM per eval run)
- Multi-tenant SaaS where each end user gets their own Freestyle Git repo and isolated VM
- Reinforcement learning on microVMs — fan out, train, fold in
- Deep-research agents that spawn, suspend on idle, and resume on event
- Hosted code playgrounds for educational and developer-tool products
website: https://www.freestyle.sh/
---
