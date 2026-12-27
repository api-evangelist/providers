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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: RunPod Agentic Access
  operation_count: 37
  slug: runpod-agentic-access
  summary_line: 37 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The RunPod GraphQL API provides programmatic access to Pods, templates, and Serverless endpoints via GraphQL queries and mutations. It is the original control-plane interface and is still supported al
  name: RunPod GraphQL API
  slug: graphql-api
- description: RunPod Serverless provides pay-as-you-go inference endpoints with autoscaling workers, queue-based and load-balanced endpoint types, FlashBoot cold-start optimization, and per-second billing. Each end
  name: RunPod Serverless
  slug: serverless
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Billing API from RunPod — 3 operation(s) for billing.
  name: RunPod Billing API
  phrasing_intents:
  - id: getBillingPods
    intent: Get pod billing data
    question: How much have I been charged for GPU pods?
  - id: getBillingEndpoints
    intent: Get serverless endpoint billing
    question: How much have I been charged for serverless endpoints?
  - id: getBillingNetworkVolumes
    intent: Get network volume billing
    question: How much have I been charged for network volumes?
  phrasing_ops: 3
  slug: runpod-billing-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Containerregistryauth API from RunPod — 2 operation(s) for containerregistryauth.
  name: RunPod Containerregistryauth API
  phrasing_intents:
  - id: listContainerRegistryAuth
    intent: List container registry auth entries
    question: Which container registry credentials are configured for my account?
  - id: createContainerRegistryAuth
    intent: Add a container registry credential
    question: How do I add a Docker registry credential so I can pull images?
  - id: getContainerRegistryAuth
    intent: Get a container registry credential
    question: What registry URL and credentials does a specific entry use?
  - id: deleteContainerRegistryAuth
    intent: Delete a container registry credential
    question: How do I remove a registry credential I no longer use?
  phrasing_ops: 4
  slug: runpod-containerregistryauth-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Docs API from RunPod — 1 operation(s) for docs.
  name: RunPod Docs API
  phrasing_intents:
  - id: getDocs
    intent: Open the interactive API docs
    question: Where is the interactive API reference hosted?
  phrasing_ops: 1
  slug: runpod-docs-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Endpoints API from RunPod — 3 operation(s) for endpoints.
  name: RunPod Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List serverless endpoints
    question: Which serverless endpoints do I have deployed?
  - id: createEndpoint
    intent: Create a serverless endpoint
    question: How do I deploy a new serverless endpoint?
  - id: getEndpoint
    intent: Get a serverless endpoint
    question: What are the settings of one serverless endpoint?
  - id: patchEndpoint
    intent: Update a serverless endpoint
    question: Can I change an endpoint's settings without redeploying?
  - id: deleteEndpoint
    intent: Delete a serverless endpoint
    question: How do I remove a serverless endpoint?
  - id: updateEndpoint
    intent: Apply an endpoint update
    question: What happens to an endpoint after I apply its update?
  phrasing_ops: 6
  slug: runpod-endpoints-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from RunPod — 1 operation(s) for openapi.json.
  name: RunPod Openapi.json API
  phrasing_intents:
  - id: getOpenAPISpec
    intent: Get the OpenAPI specification
    question: Where can I download the OpenAPI spec for the RunPod API?
  phrasing_ops: 1
  slug: runpod-openapi-json-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Pods API from RunPod — 7 operation(s) for pods.
  name: RunPod Pods API
  phrasing_intents:
  - id: listPods
    intent: List GPU pods
    question: Which GPU pods am I running?
  - id: createPod
    intent: Create a GPU pod
    question: How do I spin up a new GPU pod?
  - id: getPod
    intent: Get a pod's status and details
    question: Is my pod running, and what resources does it have?
  - id: patchPod
    intent: Update a pod's settings
    question: Can I change a pod's name or settings without recreating it?
  - id: deletePod
    intent: Delete a pod
    question: How do I tear down a pod I no longer need?
  - id: updatePod
    intent: Apply a pod update
    question: How do I apply an update to a pod I already created?
  - id: startPod
    intent: Start a pod
    question: How do I start a stopped pod?
  - id: stopPod
    intent: Stop a pod
    question: How do I stop a pod I'm not using right now?
  phrasing_ops: 10
  slug: runpod-pods-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Templates API from RunPod — 3 operation(s) for templates.
  name: RunPod Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List GPU pod templates
    question: Which GPU pod templates are available to me?
  - id: createTemplate
    intent: Create a GPU pod template
    question: How do I save a custom GPU pod template?
  - id: getTemplate
    intent: Get a GPU pod template
    question: What settings does a particular pod template have?
  - id: patchTemplate
    intent: Update a pod template's settings
    question: Can I change the GPU or memory of an existing pod template?
  - id: deleteTemplate
    intent: Delete a GPU pod template
    question: How do I remove a pod template I no longer use?
  - id: updateTemplate
    intent: Apply a pod template update
    question: What happens when I apply a template update to a pod?
  phrasing_ops: 6
  slug: runpod-templates-api
- baseURL: https://rest.runpod.io/v1
  baseurl_source: declared
  description: The Network Volumes API from RunPod, for network volumes.
  name: RunPod Network Volumes API
  phrasing_intents:
  - id: listNetworkVolumes
    intent: List network volumes
    question: Which network volumes exist on my account?
  - id: createNetworkVolume
    intent: Create a network volume
    question: How do I create a new network volume?
  - id: getNetworkVolume
    intent: Get a network volume
    question: What are the details of one network volume?
  - id: patchNetworkVolume
    intent: Update a network volume
    question: Can I patch a network volume's settings?
  - id: deleteNetworkVolume
    intent: Delete a network volume
    question: How do I delete a network volume?
  - id: updateNetworkVolume
    intent: Apply a network volume update
    question: How do I apply a network volume update?
  phrasing_ops: 6
  slug: runpod-network-volumes-api
artifact_total: 40
collections:
- collection_type: open
  name: Runpod REST Billing API
  slug: open-runpod-billing-api
- collection_type: open
  name: Runpod REST Billing Containerregistryauth API
  slug: open-runpod-containerregistryauth-api
- collection_type: open
  name: Runpod REST Billing Docs API
  slug: open-runpod-docs-api
- collection_type: open
  name: Runpod REST Billing Endpoints API
  slug: open-runpod-endpoints-api
- collection_type: open
  name: Runpod REST Billing Networkvolumes API
  slug: open-runpod-networkvolumes-api
- collection_type: open
  name: Runpod REST Billing Openapi.json API
  slug: open-runpod-openapi-json-api
- collection_type: open
  name: Runpod REST Billing Pods API
  slug: open-runpod-pods-api
- collection_type: open
  name: Runpod REST Billing Templates API
  slug: open-runpod-templates-api
- collection_type: open
  name: Runpod REST API
  slug: open-runpod
common:
- group: design
  href: https://artifacts.apis.io/runpod/rules/runpod-rules.yml
  title: ''
  type: Spectral
  url: rules/runpod-rules.yml
- group: design
  href: https://artifacts.apis.io/runpod/vocabulary/runpod-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runpod-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runpod/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/runpod/cli/runpod-cli.yml
  title: ''
  type: CLI
  url: cli/runpod-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runpod.io/
- group: auth
  title: ''
  type: Security
  url: https://trust.runpod.io
- group: design
  href: https://artifacts.apis.io/runpod/conformance/runpod-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runpod-conformance.yml
- group: other
  href: https://artifacts.apis.io/runpod/overlays/runpod-billing-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/runpod-billing-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/runpod/llms/runpod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runpod-llms.txt
- group: other
  href: https://artifacts.apis.io/runpod/a2a/runpod-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/runpod-a2a.yml
- group: agent
  href: https://artifacts.apis.io/runpod/mcp/runpod-server-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runpod-server-mcp.yml
- group: auth
  href: https://artifacts.apis.io/runpod/well-known/runpod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runpod-security.txt
- group: auth
  href: https://artifacts.apis.io/runpod/well-known/runpod-runpod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runpod-runpod-security.txt
- group: agent
  href: https://artifacts.apis.io/runpod/well-known/runpod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runpod-well-known.yml
- group: other
  href: https://artifacts.apis.io/runpod/hosts/runpod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runpod-hosts.yml
- group: build
  href: https://artifacts.apis.io/runpod/integrations/runpod-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/runpod-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runpod/vendors/runpod-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runpod-vendors.yml
- group: build
  href: https://artifacts.apis.io/runpod/packages/runpod-packages.yml
  title: ''
  type: Packages
  url: packages/runpod-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.runpod.io/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runpod.io/agent-setup
- group: auth
  href: https://artifacts.apis.io/runpod/security/runpod-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runpod-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/runpod/capabilities/runpod-capability-edges.yml
  title: RunPod Business Capability Map
  type: CapabilityMap
  url: capabilities/runpod-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/runpod/rate-limits/runpod-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runpod-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runpod/finops/runpod-finops.yml
  title: ''
  type: FinOps
  url: finops/runpod-finops.yml
- group: commercial
  href: https://artifacts.apis.io/runpod/plans/runpod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runpod-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/runpod/agentic-access/runpod-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runpod-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runpod/security/runpod-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runpod-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runpod/security/runpod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runpod-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runpod/authentication/runpod-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runpod-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://runpod.io
- group: other
  title: ''
  type: Developer
  url: https://docs.runpod.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runpod.io
- group: start
  title: ''
  type: Portal
  url: https://console.runpod.io
- group: start
  title: ''
  type: Signup
  url: https://www.runpod.io/console/signup
- group: start
  title: ''
  type: Login
  url: https://www.runpod.io/console/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runpod.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.runpod.io
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.runpod.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runpod.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runpod.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runpod
- group: operate
  title: ''
  type: Support
  url: https://www.runpod.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.runpod.io/changelog
- group: build
  title: RunPod Python SDK
  type: SDKs
  url: https://github.com/runpod/runpod-python
- group: build
  title: runpodctl CLI
  type: CLI
  url: https://github.com/runpod/runpodctl
- group: other
  title: RunPod Pulumi Provider
  type: Terraform
  url: https://github.com/runpod/pulumi-runpod
- group: other
  title: ''
  type: GPUs
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.runpod.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/runpod/terms/runpod-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runpod-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runpod/privacy/runpod-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runpod-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runpod/eligibility/runpod-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runpod-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/runpod/ai-preferences/runpod-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/runpod-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/runpod/data-license/runpod-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runpod-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runpod/runpod-plugins-official
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runpod/lazy-agent
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://runpod.io/.well-known/agent-skills/index.json
created: '2026-05-23'
description: RunPod is a managed GPU cloud and serverless inference platform offering on-demand and persistent GPU Pods, autoscaling Serverless endpoints, network volumes, container templates, and a REST + GraphQL control plane for provisioning H100, H200, B200, A100, L40S, and consumer RTX GPUs. RunPod targets AI/ML developers who need flexible, per-second-billed GPU compute for training, fine-tuning, and inference workloads.
features:
- description: Persistent on-demand GPU instances with SSH, JupyterLab, and VSCode access, billed per-second across a wide range of NVIDIA SKUs.
  name: GPU Pods
- description: Autoscaling, queue-based inference endpoints with FlashBoot cold-start optimization and pay-per-request billing.
  name: Serverless Endpoints
- description: Persistent, portable storage that can be attached to Pods and Serverless workers across datacenters.
  name: Network Volumes
- description: Reusable Pod and endpoint configurations bundling container images, hardware specs, and network settings.
  name: Templates
- description: Pre-built Serverless workers for deploying open-source LLMs with vLLM in a single click.
  name: vLLM Quick Deploy
finops:
- has_sources: true
  method: derived
  name: RunPod Finops
  primary_unit: gpu hour
  service_category: ''
  slug: runpod-finops
  template: false
graphqls:
- description: The RunPod GraphQL API provides programmatic access to Pods, templates, and Serverless endpoints via GraphQL queries and mutations. It is the original control-plane interface and is still supported al
  name: RunPod GraphQL API
  slug: runpod-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runpod.png
integrations:
- description: Bring-your-own container support for any Docker image on Pods and Serverless workers.
  name: Docker
- description: Direct deployment of Hugging Face models via vLLM Quick Deploy and ready-made templates.
  name: Hugging Face
- description: Infrastructure-as-code provisioning of RunPod resources via the official Pulumi provider.
  name: Pulumi
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getrunpod.io over HTTP.
  name: RunPod MCP Server
  slug: runpod
modified: '2026-05-23'
name: RunPod
nav: Providers
network: true
overview: 'RunPod publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Billing API, Containerregistryauth API, Docs API, and 7 more. Tagged areas include Artificial Intelligence, Cloud, Compute, GPU, and Inference.


  The RunPod catalog on APIs.io includes 1 Spectral governance ruleset.


  RunPod''s developer surface includes CLI, getting-started guide, authentication, documentation, developer portal, signup flow, pricing, and 48 more developer resources.'
plans:
- name: RunPod Plans Pricing
  plan_count: 18
  slug: runpod-plans-pricing
- name: RunPod Price Estimates
  plan_count: 0
  slug: runpod-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: RunPod Rate Limits
  slug: runpod-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: RunPod API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: runpod-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 15.1
      score: 34.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.93
  coverage:
    artifact_dirs: 41
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 57.0
    developer_ergonomics: 66.9
    discoverability: 86.7
    operational_transparency: 38.1
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: unknown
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
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runpod/runpod-2026-06-20T193259.png
security:
- kind: authentication
  name: RunPod Authentication
  slug: runpod-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RunPod Domain Security
  slug: runpod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RunPod Vulnerability Disclosure
  slug: runpod-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: RunPod Trust Center
  slug: runpod-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: runpod-manage-endpoint
  slug: runpod-manage-endpoint
  url: https://artifacts.apis.io/runpod/skills/runpod-manage-endpoint.md
slug: runpod
tags:
- Artificial Intelligence
- Cloud
- Compute
- GPU
- Inference
- Machine Learning
- Serverless
website: https://runpod.io
---
