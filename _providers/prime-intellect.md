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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-20'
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
  slug: prime-intellect-training-api
- baseURL: https://api.pinference.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible inference API for hosted frontier and open models served at api.pinference.ai. Supports streaming chat completions, the full set of OpenAI parameters (temperature, top_p, max_tokens,
  name: Prime Intellect Inference API
  slug: prime-intellect-inference-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-clusters API from Prime Intellect — 4 operation(s) for admin-clusters.
  name: Prime Intellect Admin Clusters API
  slug: prime-intellect-admin-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-users API from Prime Intellect — 1 operation(s) for admin-users.
  name: Prime Intellect Admin Users API
  slug: prime-intellect-admin-users-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Availability API from Prime Intellect — 7 operation(s) for availability.
  name: Prime Intellect Availability API
  slug: prime-intellect-availability-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Billing API from Prime Intellect — 2 operation(s) for billing.
  name: Prime Intellect Billing API
  slug: prime-intellect-billing-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Disks API from Prime Intellect — 2 operation(s) for disks.
  name: Prime Intellect Disks API
  slug: prime-intellect-disks-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The evals API from Prime Intellect — 5 operation(s) for evals.
  name: Prime Intellect Evals API
  slug: prime-intellect-evals-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Feedback API from Prime Intellect — 1 operation(s) for feedback.
  name: Prime Intellect Feedback API
  slug: prime-intellect-feedback-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The FRP Plugin API from Prime Intellect — 1 operation(s) for frp plugin.
  name: Prime Intellect FRP Plugin API
  slug: prime-intellect-frp-plugin-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The hosted-evaluations API from Prime Intellect — 4 operation(s) for hosted-evaluations.
  name: Prime Intellect Hosted Evaluations API
  slug: prime-intellect-hosted-evaluations-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Pods API from Prime Intellect — 5 operation(s) for pods.
  name: Prime Intellect Pods API
  slug: prime-intellect-pods-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The SSH Keys API from Prime Intellect — 2 operation(s) for ssh keys.
  name: Prime Intellect SSH Keys API
  slug: prime-intellect-ssh-keys-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Template API from Prime Intellect — 2 operation(s) for template.
  name: Prime Intellect Template API
  slug: prime-intellect-template-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Tunnel API from Prime Intellect — 2 operation(s) for tunnel.
  name: Prime Intellect Tunnel API
  slug: prime-intellect-tunnel-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The API Keys API from Prime Intellect, for api keys.
  name: Prime Intellect API Keys API
  slug: prime-intellect-api-keys-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The clusters API from Prime Intellect, for clusters.
  name: Prime Intellect Clusters API
  slug: prime-intellect-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The factory API from Prime Intellect, for factory.
  name: Prime Intellect Factory API
  slug: prime-intellect-factory-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The factory-k8s-pools API from Prime Intellect, for factory-k8s-pools.
  name: Prime Intellect Factory K8s Pools API
  slug: prime-intellect-factory-k8s-pools-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Hub API from Prime Intellect, for hub.
  name: Prime Intellect Hub API
  slug: prime-intellect-hub-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The metrics API from Prime Intellect, for metrics.
  name: Prime Intellect Metrics API
  slug: prime-intellect-metrics-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Recipes API from Prime Intellect, for recipes.
  name: Prime Intellect Recipes API
  slug: prime-intellect-recipes-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The slurm-clusters API from Prime Intellect, for slurm-clusters.
  name: Prime Intellect Slurm Clusters API
  slug: prime-intellect-slurm-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Images API from Prime Intellect, for images.
  name: Prime Intellect Images API
  slug: prime-intellect-images-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Secrets API from Prime Intellect, for secrets.
  name: Prime Intellect Secrets API
  slug: prime-intellect-secrets-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Teams API from Prime Intellect, for teams.
  name: Prime Intellect Teams API
  slug: prime-intellect-teams-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The User API from Prime Intellect, for user.
  name: Prime Intellect User API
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
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 88.8
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 64.8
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
  schema_version: 0.42.1
  scored_at: '2026-12-20'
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
- name: prime-intellect-factory-monitor
  slug: prime-intellect-factory-monitor
- name: prime-intellect-publish-package-release
  slug: prime-intellect-publish-package-release
- name: prime-intellect-revoke-token
  slug: prime-intellect-revoke-token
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
