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
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Advanced Micro Devices Agentic Access
  operation_count: 13
  slug: advanced-micro-devices-agentic-access
  summary_line: 13 operations · 3 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://rocm-mgmt.amd.com/v1
  baseurl_source: contract
  description: ROCm system configuration
  name: Advanced Micro Devices Configuration API
  phrasing_intents:
  - id: getRocmVersion
    intent: Get the ROCm software version
    question: Which ROCm platform version is installed on my system?
  phrasing_ops: 1
  slug: advanced-micro-devices-configuration-api
- baseURL: https://api.developer.amd.com/v1
  baseurl_source: declared
  description: Cloud credit balance and usage
  name: Advanced Micro Devices Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my GPU credit balance
    question: How many GPU credits do I have left on my account?
  phrasing_ops: 1
  slug: advanced-micro-devices-credits-api
- baseURL: https://rocm-mgmt.amd.com/v1
  baseurl_source: contract
  description: GPU device enumeration and information
  name: Advanced Micro Devices API
  phrasing_intents:
  - id: listDevices
    intent: List ROCm GPU devices
    question: Which AMD GPUs does the ROCm runtime see on my system?
  - id: getDevice
    intent: Get details of one ROCm GPU device
    question: What model, firmware and memory does a specific GPU device have?
  phrasing_ops: 2
  slug: advanced-micro-devices-devices-api
- baseURL: https://rocm-mgmt.amd.com/v1
  baseurl_source: contract
  description: GPU health and diagnostic status
  name: Advanced Micro Devices Health API
  phrasing_intents:
  - id: getDeviceHealth
    intent: Get health of an AMD GPU device
    question: Is my AMD Instinct GPU overheating or reporting errors?
  phrasing_ops: 1
  slug: advanced-micro-devices-health-api
- baseURL: https://api.developer.amd.com/v1
  baseurl_source: declared
  description: GPU compute instance management
  name: Advanced Micro Devices Instances API
  phrasing_intents:
  - id: listInstances
    intent: List GPU compute instances
    question: Which GPU instances are running in my account?
  - id: createInstance
    intent: Launch a GPU compute instance
    question: How do I launch a new GPU instance for training?
  - id: getInstance
    intent: Get a GPU instance's details
    question: What is the status and utilization of one GPU instance?
  - id: terminateInstance
    intent: Terminate a GPU instance
    question: How do I stop and remove a GPU instance I no longer need?
  phrasing_ops: 4
  slug: advanced-micro-devices-instances-api
- baseURL: https://api.developer.amd.com/v1
  baseurl_source: declared
  description: AI model deployment and management
  name: Advanced Micro Devices Models API
  phrasing_intents:
  - id: listModels
    intent: List deployed AI models
    question: Which AI models are deployed on my Developer Cloud account?
  - id: deployModel
    intent: Deploy an AI model for inference
    question: How do I deploy a Hugging Face model for inference on AMD Instinct GPUs?
  phrasing_ops: 2
  slug: advanced-micro-devices-models-api
- baseURL: https://api.developer.amd.com/v1
  baseurl_source: declared
  description: GPU utilization and performance monitoring
  name: Advanced Micro Devices Monitoring API
  phrasing_intents:
  - id: getInstanceMetrics
    intent: Get GPU utilization metrics for an instance
    question: How much GPU memory is my instance using right now?
  phrasing_ops: 1
  slug: advanced-micro-devices-monitoring-api
- baseURL: https://rocm-mgmt.amd.com/v1
  baseurl_source: contract
  description: Performance counters and profiling data
  name: Advanced Micro Devices Performance API
  phrasing_intents:
  - id: getDevicePerformance
    intent: Get performance counters for a GPU
    question: How do I get utilization and memory bandwidth for an AMD Instinct GPU?
  phrasing_ops: 1
  slug: advanced-micro-devices-performance-api
artifact_total: 102
collections:
- collection_type: postman
  name: AMD Developer Cloud Configuration API
  slug: postman-advanced-micro-devices-configuration-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Credits API
  slug: postman-advanced-micro-devices-credits-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Devices API
  slug: postman-advanced-micro-devices-devices-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Health API
  slug: postman-advanced-micro-devices-health-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Instances API
  slug: postman-advanced-micro-devices-instances-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Models API
  slug: postman-advanced-micro-devices-models-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Monitoring API
  slug: postman-advanced-micro-devices-monitoring-api
- collection_type: postman
  name: AMD Developer Cloud Configuration Performance API
  slug: postman-advanced-micro-devices-performance-api
- collection_type: open
  name: AMD Developer Cloud Configuration API
  slug: open-advanced-micro-devices-configuration-api
- collection_type: open
  name: AMD Developer Cloud Configuration Credits API
  slug: open-advanced-micro-devices-credits-api
- collection_type: open
  name: AMD Developer Cloud Configuration Devices API
  slug: open-advanced-micro-devices-devices-api
- collection_type: open
  name: AMD Developer Cloud Configuration Health API
  slug: open-advanced-micro-devices-health-api
- collection_type: open
  name: AMD Developer Cloud Configuration Instances API
  slug: open-advanced-micro-devices-instances-api
- collection_type: open
  name: AMD Developer Cloud Configuration Models API
  slug: open-advanced-micro-devices-models-api
- collection_type: open
  name: AMD Developer Cloud Configuration Monitoring API
  slug: open-advanced-micro-devices-monitoring-api
- collection_type: open
  name: AMD Developer Cloud Configuration Performance API
  slug: open-advanced-micro-devices-performance-api
- collection_type: open
  name: AMD Developer Cloud API
  slug: open-amd-developer-cloud-api
- collection_type: open
  name: AMD ROCm Management API
  slug: open-amd-rocm-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/advanced-micro-devices/finops/advanced-micro-devices-finops.yml
  title: ''
  type: FinOps
  url: finops/advanced-micro-devices-finops.yml
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/capabilities/advanced-micro-devices-capability-edges.yml
  title: Advanced Micro Devices Business Capability Map
  type: CapabilityMap
  url: capabilities/advanced-micro-devices-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/advanced-micro-devices/overview
- group: agent
  href: https://artifacts.apis.io/advanced-micro-devices/agentic-access/advanced-micro-devices-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/advanced-micro-devices-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/advanced-micro-devices/security/advanced-micro-devices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advanced-micro-devices-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/advanced-micro-devices/authentication/advanced-micro-devices-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advanced-micro-devices-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amd
- group: company
  title: ''
  type: Website
  url: https://www.amd.com
- group: start
  title: ''
  type: Portal
  url: https://developer.amd.com
- group: docs
  title: ''
  type: Documentation
  url: https://rocm.docs.amd.com
- group: start
  title: ''
  type: GettingStarted
  url: https://rocm.docs.amd.com/en/latest/install/rocm.html
- group: operate
  title: ''
  type: Support
  url: https://www.amd.com/en/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.amd.com/en/blogs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amd.com/en/legal/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amd.com/en/legal/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ROCm
- group: learn
  title: ''
  type: Academy
  url: https://academy.amd.com
- group: start
  title: ''
  type: Signup
  url: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- group: docs
  title: ''
  type: APIReference
  url: https://rocm.docs.amd.com/en/latest/components/core.html
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/grpc/advanced-micro-devices-rdc.proto
  title: ''
  type: Protobuf
  url: grpc/advanced-micro-devices-rdc.proto
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/grpc/advanced-micro-devices-device-metrics-gpu.proto
  title: ''
  type: Protobuf
  url: grpc/advanced-micro-devices-device-metrics-gpu.proto
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/grpc/advanced-micro-devices-device-metrics-nic.proto
  title: ''
  type: Protobuf
  url: grpc/advanced-micro-devices-device-metrics-nic.proto
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/grpc/advanced-micro-devices-device-metrics-exporterconfig.proto
  title: ''
  type: Protobuf
  url: grpc/advanced-micro-devices-device-metrics-exporterconfig.proto
- group: agent
  href: https://artifacts.apis.io/advanced-micro-devices/mcp/advanced-micro-devices-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/advanced-micro-devices-mcp.yml
- group: agent
  href: https://artifacts.apis.io/advanced-micro-devices/llms/advanced-micro-devices-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advanced-micro-devices-llms.txt
- group: build
  href: https://artifacts.apis.io/advanced-micro-devices/packages/advanced-micro-devices-packages.yml
  title: ''
  type: Packages
  url: packages/advanced-micro-devices-packages.yml
- group: build
  href: https://artifacts.apis.io/advanced-micro-devices/packages/advanced-micro-devices-packages.yml
  title: ''
  type: SDKs
  url: packages/advanced-micro-devices-packages.yml
- group: build
  href: https://artifacts.apis.io/advanced-micro-devices/cli/advanced-micro-devices-cli.yml
  title: ''
  type: CLI
  url: cli/advanced-micro-devices-cli.yml
- group: auth
  href: https://artifacts.apis.io/advanced-micro-devices/security/advanced-micro-devices-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/advanced-micro-devices-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/advanced-micro-devices/security/advanced-micro-devices-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/advanced-micro-devices-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/advanced-micro-devices/changelog/advanced-micro-devices-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/advanced-micro-devices-changelog.yml
- group: design
  href: https://artifacts.apis.io/advanced-micro-devices/lifecycle/advanced-micro-devices-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/advanced-micro-devices-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/advanced-micro-devices/conventions/advanced-micro-devices-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advanced-micro-devices-conventions.yml
- group: design
  href: https://artifacts.apis.io/advanced-micro-devices/errors/advanced-micro-devices-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advanced-micro-devices-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advanced-micro-devices/conformance/advanced-micro-devices-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advanced-micro-devices-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/advanced-micro-devices/plans/advanced-micro-devices-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advanced-micro-devices-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/advanced-micro-devices/rate-limits/advanced-micro-devices-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advanced-micro-devices-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/advanced-micro-devices/privacy/advanced-micro-devices-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advanced-micro-devices-privacy-policy.yml
created: '2024-01-01'
description: Advanced Micro Devices (AMD) is a global semiconductor company that develops high-performance computing, graphics, and visualization technologies for data centers, gaming, and embedded markets. AMD provides the ROCm open software platform for GPU computing, HIP programming interface, and the AMD Developer Cloud for AI workloads using AMD Instinct GPUs.
examples:
- key_count: 5
  name: Cloud Api Credits Example
  slug: cloud-api-credits-example
- key_count: 8
  name: Cloud Api Instance Example
  slug: cloud-api-instance-example
- key_count: 5
  name: Cloud Api Instanceinput Example
  slug: cloud-api-instanceinput-example
- key_count: 2
  name: Cloud Api Instancelist Example
  slug: cloud-api-instancelist-example
- key_count: 6
  name: Cloud Api Instancemetrics Example
  slug: cloud-api-instancemetrics-example
- key_count: 5
  name: Cloud Api Model Example
  slug: cloud-api-model-example
- key_count: 5
  name: Cloud Api Modelinput Example
  slug: cloud-api-modelinput-example
- key_count: 1
  name: Cloud Api Modellist Example
  slug: cloud-api-modellist-example
- key_count: 8
  name: Rocm Api Device Example
  slug: rocm-api-device-example
- key_count: 6
  name: Rocm Api Devicehealth Example
  slug: rocm-api-devicehealth-example
- key_count: 1
  name: Rocm Api Devicelist Example
  slug: rocm-api-devicelist-example
- key_count: 5
  name: Rocm Api Deviceperformance Example
  slug: rocm-api-deviceperformance-example
- key_count: 2
  name: Rocm Api Errorresponse Example
  slug: rocm-api-errorresponse-example
- key_count: 4
  name: Rocm Api Rocmversion Example
  slug: rocm-api-rocmversion-example
features:
- description: On-demand access to MI300X, MI250, and MI210 GPU instances for AI training, inference, and HPC workloads.
  name: AMD Instinct GPU Instances
- description: Open-source GPU compute platform with HIP programming model, math libraries, and deep learning framework support.
  name: ROCm Software Platform
- description: CUDA-compatible GPU programming interface enabling portable code across AMD and NVIDIA hardware.
  name: HIP Programming Interface
- description: Deploy and serve large language models using vLLM, TGI, and other inference engines on AMD Instinct GPUs.
  name: AI Model Serving
- description: Optimized libraries including rocBLAS, rocFFT, rocRAND, and rocSPARSE for scientific computing and deep learning.
  name: ROCm Math Libraries
- description: RCCL (ROCm Communication Collectives Library) for efficient multi-GPU and multi-node collective operations.
  name: Multi-GPU Communication
- description: Free GPU cloud credits for qualifying researchers, startups, and developers through the AMD AI Developer Program.
  name: AI Developer Cloud Credits
- description: Full compatibility with PyTorch, TensorFlow, JAX, and other ML frameworks via ROCm backend support.
  name: Framework Compatibility
finops:
- has_sources: true
  method: generated
  name: Advanced Micro Devices Finops
  primary_unit: ''
  service_category: Compute / Semiconductors
  slug: advanced-micro-devices-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/advanced-micro-devices.png
integrations:
- description: Full ROCm support for PyTorch including autograd, distributed training, and all major model architectures.
  name: PyTorch
- description: TensorFlow-ROCm integration enabling GPU-accelerated training and inference on AMD hardware.
  name: TensorFlow
- description: AMD Instinct Day-0 support in vLLM for high-performance LLM inference serving.
  name: vLLM
- description: Transformers and Diffusers library compatibility with ROCm for loading and running models from Hugging Face Hub.
  name: Hugging Face
- description: AMD GPU operator for Kubernetes enabling GPU-accelerated containerized workloads on AMD hardware.
  name: Kubernetes
- description: Official ROCm Docker images for containerized GPU computing environments.
  name: Docker
- description: ONNX Runtime ROCm execution provider for cross-framework model deployment on AMD GPUs.
  name: ONNX Runtime
json_schemas:
- name: Credits
  property_count: 5
  slug: cloud-api-credits
- name: InstanceInput
  property_count: 5
  slug: cloud-api-instance-input
- name: InstanceList
  property_count: 2
  slug: cloud-api-instance-list
- name: InstanceMetrics
  property_count: 6
  slug: cloud-api-instance-metrics
- name: Instance
  property_count: 8
  slug: cloud-api-instance
- name: ModelInput
  property_count: 5
  slug: cloud-api-model-input
- name: ModelList
  property_count: 1
  slug: cloud-api-model-list
- name: Model
  property_count: 5
  slug: cloud-api-model
- name: DeviceHealth
  property_count: 6
  slug: rocm-api-device-health
- name: DeviceList
  property_count: 1
  slug: rocm-api-device-list
- name: DevicePerformance
  property_count: 5
  slug: rocm-api-device-performance
- name: Device
  property_count: 8
  slug: rocm-api-device
- name: ErrorResponse
  property_count: 2
  slug: rocm-api-error-response
- name: RocmVersion
  property_count: 4
  slug: rocm-api-rocm-version
json_structures:
- name: Cloud Api Credits Structure
  property_count: 5
  slug: cloud-api-credits-structure
- name: Cloud Api Instance Input Structure
  property_count: 5
  slug: cloud-api-instance-input-structure
- name: Cloud Api Instance List Structure
  property_count: 2
  slug: cloud-api-instance-list-structure
- name: Cloud Api Instance Metrics Structure
  property_count: 6
  slug: cloud-api-instance-metrics-structure
- name: Cloud Api Instance Structure
  property_count: 8
  slug: cloud-api-instance-structure
- name: Cloud Api Model Input Structure
  property_count: 5
  slug: cloud-api-model-input-structure
- name: Cloud Api Model List Structure
  property_count: 1
  slug: cloud-api-model-list-structure
- name: Cloud Api Model Structure
  property_count: 5
  slug: cloud-api-model-structure
- name: Rocm Api Device Health Structure
  property_count: 6
  slug: rocm-api-device-health-structure
- name: Rocm Api Device List Structure
  property_count: 1
  slug: rocm-api-device-list-structure
- name: Rocm Api Device Performance Structure
  property_count: 5
  slug: rocm-api-device-performance-structure
- name: Rocm Api Device Structure
  property_count: 8
  slug: rocm-api-device-structure
- name: Rocm Api Error Response Structure
  property_count: 2
  slug: rocm-api-error-response-structure
- name: Rocm Api Rocm Version Structure
  property_count: 4
  slug: rocm-api-rocm-version-structure
jsonld:
- class_count: 33
  name: Amd Developer Cloud Api Context
  property_count: 2
  slug: amd-developer-cloud-api-context
- class_count: 30
  name: Amd Rocm Management Api Context
  property_count: 0
  slug: amd-rocm-management-api-context
layout: provider
mcp_servers:
- description: AMD publishes a first-party Model Context Protocol server, amd/ryzenai-mcp-server, in its own GitHub organization. It gives an MCP client semantic search over the AMD Ryzen AI documentation (https://r
  name: AMD Ryzen AI MCP Server
  slug: amd-ryzen-ai-mcp-server
modified: '2026-09-16'
name: Advanced Micro Devices
nav: Providers
network: true
overview: 'Advanced Micro Devices publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Configuration API, Credits API, and 6 more. Tagged areas include Artificial Intelligence, Cloud Computing, GPU, HPC, and Machine Learning.


  The Advanced Micro Devices catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Advanced Micro Devices'' developer surface includes authentication, developer portal, documentation, getting-started guide, support, engineering blog, academy / training, and 31 more developer resources.'
plans:
- name: Advanced Micro Devices Plans Pricing
  plan_count: 3
  slug: advanced-micro-devices-plans-pricing
press:
- date: ''
  title: AMD and Meta Announce Expanded Strategic Partnership ...
  url: https://ir.amd.com/news-events/press-releases/detail/1279/amd-and-meta-announce-expanded-strategic-partnership-to-deploy-6-gigawatts-of-amd-gpus
- date: ''
  title: Press Release dated July 30, 2024
  url: https://www.sec.gov/Archives/edgar/data/2488/000000248824000121/q22024991.htm
- date: ''
  title: AMD Announces “Advancing AI 2025”
  url: https://ir.amd.com/news-events/press-releases/detail/1243/amd-announces-advancing-ai-2025
- date: ''
  title: Advanced Micro Devices has secured massive AI ...
  url: https://www.facebook.com/Neewtoop/posts/advanced-micro-devices-has-secured-massive-ai-infrastructure-deals-with-meta-and/998984876042705/
- date: ''
  title: Advanced Micro Devices, Inc. (AMD) Stock Price, News ...
  url: https://finance.yahoo.com/quote/AMD/
random_paper: 29
rate_limits:
- limit_count: 1
  name: Advanced Micro Devices Rate Limits
  slug: advanced-micro-devices-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Advanced Micro Devices — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: advanced-micro-devices-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Advanced Micro Devices API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: advanced-micro-devices-spectral-rules
- authorship: unmarked
  effective_rule_count: 31
  extends: []
  name: Advanced Micro Devices — amd rules
  rule_count: 31
  severity_counts:
    error: 16
    hint: 0
    info: 4
    warn: 11
  slug: amd-spectral-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.84
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.4
    catalog_earned_first_party: 0.0
    catalog_gap: 50.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 45.5
    contract_quality: 63.9
    developer_ergonomics: 69.8
    discoverability: 71.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/advanced-micro-devices/advanced-micro-devices-2026-06-20T165331.png
security:
- kind: authentication
  name: Advanced Micro Devices Authentication
  slug: advanced-micro-devices-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Advanced Micro Devices Domain Security
  slug: advanced-micro-devices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Advanced Micro Devices Vulnerability Disclosure
  slug: advanced-micro-devices-vulnerability-disclosure
  summary_line: no policy recorded
slug: advanced-micro-devices
tags:
- Artificial Intelligence
- Cloud Computing
- GPU
- HPC
- Machine Learning
- Semiconductors
- Fortune 500
use_cases:
- description: Train and fine-tune large language models on AMD Instinct GPU clusters with ROCm-optimized PyTorch.
  name: Large Language Model Training
- description: Deploy LLM inference endpoints using vLLM on AMD Instinct GPUs for high-throughput token generation.
  name: AI Inference Serving
- description: Run HPC simulations, molecular dynamics, and fluid dynamics workloads on AMD GPU clusters with ROCm.
  name: Scientific Computing
- description: Train and deploy image classification, object detection, and segmentation models using AMD GPU acceleration.
  name: Computer Vision
- description: Accelerate data processing and analytics workloads using GPU-accelerated computing with ROCm.
  name: Data Analytics
- description: Develop and iterate on generative AI applications using AMD Developer Cloud free GPU credits.
  name: Generative AI Development
website: https://www.amd.com
---
