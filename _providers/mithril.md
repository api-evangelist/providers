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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: Mithril Agentic Access
  operation_count: 54
  slug: mithril-agentic-access
  summary_line: 54 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The API Keys API from Mithril — 2 operation(s) for api keys.
  name: Mithril API Keys API
  phrasing_intents:
  - id: get_api_keys_v2_api_keys_get
    intent: List my API keys
    question: Which API keys have I registered?
  - id: create_api_key_v2_api_keys_post
    intent: Create a new API key
    question: How do I generate a new API key?
  - id: revoke_api_key_v2_api_keys__key_fid__delete
    intent: Revoke an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 3
  slug: mithril-api-keys-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The image versions API from Mithril — 2 operation(s) for image versions.
  name: Mithril image versions API
  phrasing_intents:
  - id: get_image_versions_v2_image_versions_get
    intent: List all available image versions
    question: Which image versions are available for my clusters?
  - id: get_mcc_image_versions_v2_mcc_image_versions_get
    intent: List CPU-only MCC image versions for a region
    question: What CPU-only image versions are available for my cluster control plane in a region?
  phrasing_ops: 2
  slug: mithril-image-versions-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The instance types API from Mithril — 2 operation(s) for instance types.
  name: Mithril instance types API
  phrasing_intents:
  - id: get_reservation_instance_types_v2_reservation_instance_types_get
    intent: List instance types eligible for reservation
    question: Which instance types can I currently reserve?
  - id: get_instance_types_v2_instance_types_get
    intent: List all instance types
    question: What instance types are available to me?
  phrasing_ops: 2
  slug: mithril-instance-types-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The instances API from Mithril — 5 operation(s) for instances.
  name: Mithril Instances API
  phrasing_intents:
  - id: get_instances_v2_instances_get
    intent: List compute instances
    question: Which compute instances are running in my project?
  - id: put_instance_status_v2_instances_patch
    intent: Start or pause instances
    question: How do I start a batch of paused instances?
  - id: get_instance_status_v2_instances__instance_fid__status_get
    intent: Get an instance's status
    question: Is a specific instance running or paused?
  - id: refresh_instance_boot_disk_v2_instances__instance_fid__refresh_boot_disk_post
    intent: Refresh a reserved instance's boot disk
    question: How do I rebuild the boot disk of a reserved instance?
  - id: get_instance_status_history_v2_instances_status_history_get
    intent: Get instance status history
    question: What has been the status history of an instance over time?
  - id: get_instance_pricing_history_v2_instances_pricing_history_get
    intent: Get instance pricing history
    question: How has the price of an instance changed over time?
  phrasing_ops: 6
  slug: mithril-instances-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The kubernetes clusters API from Mithril — 2 operation(s) for kubernetes clusters.
  name: Mithril kubernetes clusters API
  phrasing_intents:
  - id: get_kubernetes_clusters_v2_kubernetes_clusters_get
    intent: List Kubernetes clusters
    question: Which Kubernetes clusters exist in my project?
  - id: create_kubernetes_cluster_v2_kubernetes_clusters_post
    intent: Create a Kubernetes cluster
    question: How do I spin up a new managed Kubernetes cluster?
  - id: get_kubernetes_cluster_v2_kubernetes_clusters__cluster_fid__get
    intent: Get a Kubernetes cluster
    question: What are the details of one Kubernetes cluster?
  - id: delete_kubernetes_cluster_v2_kubernetes_clusters__cluster_fid__delete
    intent: Delete a Kubernetes cluster
    question: How do I tear down a managed Kubernetes cluster?
  phrasing_ops: 4
  slug: mithril-kubernetes-clusters-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The lifecycle scripts API from Mithril — 3 operation(s) for lifecycle scripts.
  name: Mithril lifecycle scripts API
  phrasing_intents:
  - id: create_lifecycle_script_v2_lifecycle_scripts_post
    intent: Create a lifecycle script
    question: How do I add a new lifecycle script to a project?
  - id: list_lifecycle_scripts_v2_lifecycle_scripts_get
    intent: List lifecycle scripts
    question: Which lifecycle scripts exist in my project?
  - id: get_lifecycle_script_content_v2_lifecycle_scripts__ls_fid__content_get
    intent: Get a lifecycle script's content
    question: What does the script content of a lifecycle script look like?
  - id: update_lifecycle_script_v2_lifecycle_scripts__ls_fid__patch
    intent: Update a lifecycle script
    question: Can I rename a lifecycle script or change its scope?
  - id: delete_lifecycle_script_v2_lifecycle_scripts__ls_fid__delete
    intent: Delete a lifecycle script
    question: How do I remove a lifecycle script?
  phrasing_ops: 5
  slug: mithril-lifecycle-scripts-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The pricing API from Mithril — 2 operation(s) for pricing.
  name: Mithril Pricing API
  phrasing_intents:
  - id: get_current_prices_v2_v2_pricing_current_get
    intent: Get the current price of an instance type
    question: What is the spot price for a given instance type right now?
  - id: get_historical_prices_v2_v2_pricing_history_get
    intent: Get historical pricing for instance types
    question: How has the spot price of an instance type changed over time?
  phrasing_ops: 2
  slug: mithril-pricing-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The profile API from Mithril — 2 operation(s) for profile.
  name: Mithril Profile API
  phrasing_intents:
  - id: get_me_v2_me_get
    intent: Get my own profile
    question: What profile data is available for the user I'm authenticated as?
  - id: get_my_teammates_v2_me_teammates_get
    intent: List teammates I can see
    question: Which teammates can I see in my organization?
  phrasing_ops: 2
  slug: mithril-profile-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The projects API from Mithril — 1 operation(s) for projects.
  name: Mithril Projects API
  phrasing_intents:
  - id: get_projects_v2_projects_get
    intent: List my projects
    question: Which projects do I have access to?
  phrasing_ops: 1
  slug: mithril-projects-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The quotas API from Mithril — 1 operation(s) for quotas.
  name: Mithril Quotas API
  phrasing_intents:
  - id: get_quotas_v2_quotas_get
    intent: Get project quotas in unified format
    question: What quotas does my project have, returned in one unified format?
  phrasing_ops: 1
  slug: mithril-quotas-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The reservations API from Mithril — 10 operation(s) for reservations.
  name: Mithril Reservations API
  phrasing_intents:
  - id: get_reservation_instance_types_v2_reservation_instance_types_get
    intent: List instance types I can reserve
    question: Which instance types are currently available for reservation?
  - id: get_reservation_quote_v2_reservation_quote_get
    intent: Get a pricing quote for a future reservation
    question: What will it cost to reserve an instance for a future time?
  - id: get_availability_v2_reservation_availability_get
    intent: Check reservation availability
    question: When is a given instance type available for reservation?
  - id: create_reservation_v2_reservation_post
    intent: Reserve instances
    question: How do I reserve a block of instances for a fixed period?
  - id: get_reservations_v2_reservation_get
    intent: List a project's reservations
    question: Which reservations does my project have?
  - id: get_extension_availability_v2_reservation__reservation_fid__extension_availability_get
    intent: Check how much a reservation can be extended
    question: How long can I extend an existing reservation?
  - id: extend_reservation_v2_reservation__reservation_fid__extend_post
    intent: Extend a reservation
    question: How do I extend an existing reservation to a later end time?
  - id: update_reservation_v2_reservation__reservation_fid__patch
    intent: Pause, resume or change volumes on a reservation
    question: Can I pause a reservation temporarily and resume it later?
  phrasing_ops: 11
  slug: mithril-reservations-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The spot API from Mithril — 5 operation(s) for spot.
  name: Mithril Spot API
  phrasing_intents:
  - id: get_bids_v2_spot_bids_get
    intent: List Spot bids
    question: Which Spot bids have I placed across my projects?
  - id: create_bid_v2_spot_bids_post
    intent: Place a Spot bid
    question: How do I bid on Spot instances at a maximum price?
  - id: get_bid_v2_spot_bids__bid_fid__get
    intent: Get a Spot bid
    question: What are the details of one Spot bid?
  - id: update_bid_v2_spot_bids__bid_fid__patch
    intent: Change a Spot bid's limit price
    question: Can I raise the price of an existing Spot bid?
  - id: cancel_bid_v2_spot_bids__bid_fid__delete
    intent: Cancel a Spot bid
    question: How do I cancel a Spot bid I no longer want?
  - id: get_bid_status_v2_spot_bids__bid_fid__status_get
    intent: Get detailed status of a Spot bid
    question: Is my Spot bid allocated yet, or is it still pre-empting?
  - id: get_bid_history_v2_spot_bids__bid_fid__history_get
    intent: Get the history of a Spot bid
    question: What events have happened to my Spot bid over time?
  - id: get_auctions_v2_spot_availability_get
    intent: Check Spot availability across regions
    question: Which regions currently have Spot capacity available?
  phrasing_ops: 8
  slug: mithril-spot-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The SSH Keys API from Mithril — 2 operation(s) for ssh keys.
  name: Mithril SSH Keys API
  phrasing_intents:
  - id: create_ssh_key_v2_ssh_keys_post
    intent: Create an SSH key for a project
    question: How do I add a new SSH key to a project?
  - id: get_ssh_keys_v2_ssh_keys_get
    intent: List SSH keys in a project
    question: Which SSH keys are registered on my project?
  - id: update_ssh_key_v2_ssh_keys__ssh_key_fid__patch
    intent: Set an SSH key as required
    question: How do I make an SSH key required for a project?
  - id: delete_ssh_key_v2_ssh_keys__ssh_key_fid__delete
    intent: Delete an SSH key
    question: How do I remove an SSH key from a project?
  phrasing_ops: 4
  slug: mithril-ssh-keys-api
- baseURL: https://api.mithril.ai/v2
  baseurl_source: declared
  description: The volumes API from Mithril — 2 operation(s) for volumes.
  name: Mithril Volumes API
  phrasing_intents:
  - id: get_volumes_v2_volumes_get
    intent: List storage volumes
    question: Which storage volumes exist in my project?
  - id: create_volume_v2_volumes_post
    intent: Create a storage volume
    question: How do I create a new 100GB SSD volume?
  - id: delete_volume_v2_volumes__volume_fid__delete
    intent: Delete a storage volume
    question: How do I permanently remove a volume?
  - id: update_volume_v2_volumes__volume_fid__patch
    intent: Rename a storage volume
    question: Can I rename an existing volume?
  phrasing_ops: 4
  slug: mithril-volumes-api
artifact_total: 40
collections:
- collection_type: open
  name: Mithril API Keys API
  slug: open-mithril-api-keys-api
- collection_type: open
  name: Mithril API Keys image versions API
  slug: open-mithril-image-versions-api
- collection_type: open
  name: Mithril API Keys instance types API
  slug: open-mithril-instance-types-api
- collection_type: open
  name: Mithril API Keys instances API
  slug: open-mithril-instances-api
- collection_type: open
  name: Mithril API Keys kubernetes clusters API
  slug: open-mithril-kubernetes-clusters-api
- collection_type: open
  name: Mithril API Keys lifecycle scripts API
  slug: open-mithril-lifecycle-scripts-api
- collection_type: open
  name: Mithril API Keys pricing API
  slug: open-mithril-pricing-api
- collection_type: open
  name: Mithril API Keys profile API
  slug: open-mithril-profile-api
- collection_type: open
  name: Mithril API Keys projects API
  slug: open-mithril-projects-api
- collection_type: open
  name: Mithril API Keys quotas API
  slug: open-mithril-quotas-api
- collection_type: open
  name: Mithril API Keys reservations API
  slug: open-mithril-reservations-api
- collection_type: open
  name: Mithril API Keys spot API
  slug: open-mithril-spot-api
- collection_type: open
  name: Mithril API Keys SSH Keys API
  slug: open-mithril-ssh-keys-api
- collection_type: open
  name: Mithril API Keys volumes API
  slug: open-mithril-volumes-api
common:
- group: commercial
  href: https://artifacts.apis.io/mithril/plans/mithril-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mithril-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mithril/capabilities/mithril-capability-edges.yml
  title: Mithril Business Capability Map
  type: CapabilityMap
  url: capabilities/mithril-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://mithril.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mithril.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mithril.ai/compute-api/api-overview-and-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mithril.ai/compute-api/compute-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mithril.ai/getting-started/welcome-to-mithril
- group: start
  title: ''
  type: SignUp
  url: https://login.mithril.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.mithril.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://mithril.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://mithril.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://mithril.ai/contact-sales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.mithril.ai/security-and-trust/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.mithril.ai/security-and-trust/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mithril.ai
- group: operate
  href: https://artifacts.apis.io/mithril/changelog/mithril-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mithril-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mithril/authentication/mithril-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mithril-authentication.yml
- group: build
  href: https://artifacts.apis.io/mithril/packages/mithril-packages.yml
  title: ''
  type: Packages
  url: packages/mithril-packages.yml
- group: build
  href: https://artifacts.apis.io/mithril/packages/mithril-packages.yml
  title: ''
  type: SDKs
  url: packages/mithril-packages.yml
- group: build
  href: https://artifacts.apis.io/mithril/cli/mithril-cli.yml
  title: ''
  type: CLI
  url: cli/mithril-cli.yml
- group: agent
  href: https://artifacts.apis.io/mithril/well-known/mithril-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mithril-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mithril/mcp/mithril-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mithril-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mithril/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mithril/llms/mithril-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mithril-llms.txt
- group: other
  href: https://artifacts.apis.io/mithril/overlays/mithril-compute-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mithril-compute-overlay.yaml
- group: design
  href: https://artifacts.apis.io/mithril/conformance/mithril-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mithril-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mlfoundry.com/
- group: auth
  href: https://artifacts.apis.io/mithril/security/mithril-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mithril-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mithril/errors/mithril-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mithril-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mithril/lifecycle/mithril-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mithril-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mithril/conventions/mithril-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mithril-conventions.yml
- group: design
  href: https://artifacts.apis.io/mithril/data-model/mithril-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mithril-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mithril/security/mithril-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mithril-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.mithril.ai/security-and-trust/reporting-security-concerns
- group: auth
  href: https://artifacts.apis.io/mithril/security/mithril-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mithril-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mithril/agentic-access/mithril-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mithril-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/mithril/compliance/mithril-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mithril-compliance.yml
created: '2026-07-17'
description: Mithril is an AI omnicloud compute platform, operated by Foundry Technologies, that aggregates GPU, CPU, and storage capacity across multiple cloud providers behind a single interface with transparent, market-based pricing. Developers reserve NVIDIA A100/H100/H200 GPUs on flexible reservations or burst onto interruptible spot capacity via price-limited bids, attach WEKA/NVMe persistent storage, run Kubernetes clusters, and drive it all through the v2 Compute REST API, the `ml` CLI, and a Python batch/inference SDK. Used for training, fine-tuning, inference, and batch workloads; SOC 2 Type II certified. Backed by Lightspeed, Multicoin Capital, and Redpoint.
finops:
- has_sources: true
  method: derived
  name: Mithril Finops
  primary_unit: instance/hr
  service_category: ''
  slug: mithril-finops
  template: false
image: https://app.mithril.ai/favicon.png
layout: provider
modified: '2026-07-20'
name: Mithril
nav: Providers
network: true
overview: 'Mithril publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including API Keys API, image versions API, instance types API, and 11 more. Tagged areas include Company, GPU Cloud, AI Infrastructure, Machine Learning, and Cloud Computing.


  The Mithril catalog on APIs.io includes 1 Spectral governance ruleset.


  Mithril''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 30 more developer resources.'
plans:
- name: Mithril Plans Pricing
  plan_count: 6
  slug: mithril-plans-pricing
- name: Mithril Price Estimates
  plan_count: 0
  slug: mithril-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Mithril API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: mithril-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.99
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 68.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mithril/mithril-2026-08-07T183809.png
security:
- kind: authentication
  name: Mithril Authentication
  slug: mithril-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mithril Domain Security
  slug: mithril-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mithril Vulnerability Disclosure
  slug: mithril-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Mithril Trust Center
  slug: mithril-trust-center
  summary_line: SOC 2 Type II (availability, security, confidentiality)
skill_count: 3
skills:
- name: Manage Mithril storage volumes and access keys
  slug: mithril-manage-storage-and-keys
  url: https://artifacts.apis.io/mithril/skills/mithril-manage-storage-and-keys.md
- name: Place a spot GPU bid on Mithril
  slug: mithril-place-spot-bid
  url: https://artifacts.apis.io/mithril/skills/mithril-place-spot-bid.md
- name: Reserve GPU compute on Mithril
  slug: mithril-reserve-gpu-compute
  url: https://artifacts.apis.io/mithril/skills/mithril-reserve-gpu-compute.md
slug: mithril
tags:
- Company
- GPU Cloud
- AI Infrastructure
- Machine Learning
- Cloud Computing
- Compute
- Spot Instances
- Kubernetes
- GPU
website: https://mithril.ai
---
