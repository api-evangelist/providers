---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The TVM Python API provides a comprehensive interface for model compilation, optimization, and deployment. Key modules include tvm.relay for defining and optimizing computational graphs, tvm.auto_sche
  name: Apache TVM Python API
  slug: apache-tvm-python-api
- description: The TVM RPC (Remote Procedure Call) system enables remote compilation, deployment, and profiling of optimized models on target devices. It provides server/client APIs for uploading and executing compi
  name: Apache TVM RPC API
  slug: apache-tvm-rpc-api
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/apache-tvm/plans/apache-tvm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tvm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tvm/rate-limits/apache-tvm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tvm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tvm/finops/apache-tvm-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tvm-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/tvm/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/tvm/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-tvm/security/apache-tvm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tvm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tvm/security/apache-tvm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tvm-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tvm
- group: docs
  title: ''
  type: Documentation
  url: https://tvm.apache.org/docs/
- group: start
  title: ''
  type: Portal
  url: https://tvm.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://tvm.apache.org/docs/get_started/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/tvm/releases
- group: operate
  title: ''
  type: Support
  url: https://discuss.tvm.apache.org/
- group: company
  title: ''
  type: Blog
  url: https://tvm.apache.org/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-tvm/data-license/apache-tvm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-tvm-data-license.yml
created: '2026-03-16'
description: Apache TVM is an open-source compiler framework for deep learning that provides performance portability across diverse hardware backends including CPUs, GPUs, FPGAs, and specialized accelerators (ARM, NVIDIA, AMD, Qualcomm). It automatically optimizes deep learning models from frameworks like TensorFlow, PyTorch, ONNX, MXNet, and Keras for deployment on edge and cloud targets. TVM is an Apache Software Foundation top-level project.
features:
- description: Import models from TensorFlow, PyTorch, ONNX, MXNet, Keras, and other frameworks.
  name: Multi-Framework Support
- description: Automatic operator scheduling and kernel fusion for CPUs, GPUs, and custom accelerators.
  name: Hardware-Specific Optimization
- description: AutoTVM and AutoScheduler for automated hyperparameter optimization of compute kernels.
  name: Auto-Tuning
- description: Deploy optimized models on microcontrollers and bare-metal devices without an OS.
  name: MicroTVM
- description: Bring Your Own Codegen framework for integrating custom hardware accelerators.
  name: BYOC Framework
- description: High-level intermediate representation for end-to-end model optimization.
  name: Relay IR
finops:
- has_sources: false
  method: generated
  name: Apache TVM Finops
  primary_unit: request
  service_category: API
  slug: apache-tvm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-tvm.png
integrations:
- description: Import and optimize ONNX models from any ONNX-compatible ML framework.
  name: ONNX
- description: TorchScript to TVM compilation for PyTorch model optimization.
  name: PyTorch
- description: TensorFlow and TFLite model import and optimization.
  name: TensorFlow
- description: CUDA/cuDNN backend for NVIDIA GPU kernel generation and optimization.
  name: NVIDIA CUDA
- description: ARM CPU (Cortex-A, Cortex-M) and ARM Mali GPU backend support.
  name: ARM
layout: provider
modified: '2026-04-19'
name: Apache TVM
nav: Providers
network: true
overview: 'Apache TVM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Compilers, Deep Learning, Edge Computing, and Model Optimization.


  Apache TVM''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, engineering blog, and 12 more developer resources.'
plans:
- name: Apache TVM Plans Pricing
  plan_count: 3
  slug: apache-tvm-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Apache TVM Rate Limits
  slug: apache-tvm-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: 1.74
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.0
  previous_composite: 24.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-tvm/apache-tvm-2026-06-20T172156.png
security:
- kind: domain-security
  name: Apache TVM Domain Security
  slug: apache-tvm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache TVM Vulnerability Disclosure
  slug: apache-tvm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tvm
tags:
- Artificial Intelligence
- Compilers
- Deep Learning
- Edge Computing
- Model Optimization
- Open Source
use_cases:
- description: Deploy optimized deep learning models on edge devices and microcontrollers.
  name: Edge AI Deployment
- description: Optimize inference performance for cloud GPU/CPU model serving.
  name: Model Serving Optimization
- description: Compile a single model for multiple hardware targets from one codebase.
  name: Cross-Platform Deployment
- description: Integrate custom AI accelerators using TVM's BYOC framework.
  name: Custom Accelerator Integration
website: https://www.apache.org/
---
