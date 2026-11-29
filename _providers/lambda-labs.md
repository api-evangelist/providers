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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Lambda Agentic Access
  operation_count: 37
  slug: lambda-labs-agentic-access
  summary_line: 37 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Lambda Cloud API is the REST control plane for launching, listing, starting, stopping, and terminating GPU instances, managing SSH keys, firewalls, filesystems, images, and instance types. It supp
  name: Lambda Cloud API
  slug: cloud-api
- description: Lambda 1-Click Clusters provision interconnected clusters of 16 to 2,000+ NVIDIA H100 SXM or B200 GPUs for short-duration distributed training workloads. The product is exposed through the Lambda Clou
  name: Lambda 1-Click Clusters
  slug: 1-click-clusters
- description: Lambda Cloud Filesystems provide persistent, sharable storage attached to on-demand instances for datasets and checkpoints. Filesystems are managed through the Cloud API and console.
  name: Lambda Cloud Filesystems
  slug: filesystems
- baseURL: https://api.lambda.ai/v1
  baseurl_source: declared
  description: Lambda Inference API is an OpenAI-compatible REST gateway at https://api.lambda.ai/v1 that serves hosted open-source language models (Llama, DeepSeek, Hermes, Qwen, and others) behind the standard Ope
  name: Lambda Inference API
  slug: inference-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Audit Events API from Lambda — 1 operation(s) for audit events.
  name: Lambda Audit Events API
  slug: lambda-labs-audit-events-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Fabric API from Lambda — 2 operation(s) for fabric.
  name: Lambda Fabric API
  slug: lambda-labs-fabric-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Filesystems API from Lambda — 3 operation(s) for filesystems.
  name: Lambda Filesystems API
  slug: lambda-labs-filesystems-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Firewalls API from Lambda — 4 operation(s) for firewalls.
  name: Lambda Firewalls API
  slug: lambda-labs-firewalls-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Images API from Lambda — 1 operation(s) for images.
  name: Lambda Images API
  slug: lambda-labs-images-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Instances API from Lambda — 6 operation(s) for instances.
  name: Lambda Instances API
  slug: lambda-labs-instances-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Regions API from Lambda — 1 operation(s) for regions.
  name: Lambda Regions API
  slug: lambda-labs-regions-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The SSH keys API from Lambda — 2 operation(s) for ssh keys.
  name: Lambda SSH keys API
  slug: lambda-labs-ssh-keys-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Lambda Support Ticketing API is currently in beta. Contact support to enable access.
  name: Lambda Support Tickets API
  slug: lambda-labs-support-tickets-api
artifact_total: 41
asyncapis:
- description: AsyncAPI 2.6 description of the Lambda (formerly Lambda Labs) **Inference API** chat completion streaming surface. The Lambda Inference API is an OpenAI-compatible REST gateway hosted at `https://api.
  name: Lambda Inference API Chat Completions Streaming (HTTP + SSE)
  slug: lambda-labs-asyncapi
collections:
- collection_type: open
  name: Lambda Cloud Audit Events API
  slug: open-lambda-labs-audit-events-api
- collection_type: open
  name: Lambda Cloud Audit Events Fabric API
  slug: open-lambda-labs-fabric-api
- collection_type: open
  name: Lambda Cloud Audit Events Filesystems API
  slug: open-lambda-labs-filesystems-api
- collection_type: open
  name: Lambda Cloud Audit Events Firewalls API
  slug: open-lambda-labs-firewalls-api
- collection_type: open
  name: Lambda Cloud Audit Events Images API
  slug: open-lambda-labs-images-api
- collection_type: open
  name: Lambda Cloud Audit Events Instances API
  slug: open-lambda-labs-instances-api
- collection_type: open
  name: Lambda Cloud Audit Events Regions API
  slug: open-lambda-labs-regions-api
- collection_type: open
  name: Lambda Cloud Audit Events SSH keys API
  slug: open-lambda-labs-ssh-keys-api
- collection_type: open
  name: Lambda Cloud Audit Events Support Tickets API
  slug: open-lambda-labs-support-tickets-api
- collection_type: open
  name: Lambda Cloud API
  slug: open-lambda-labs
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lambda/overview
- group: operate
  href: https://artifacts.apis.io/lambda-labs/rate-limits/lambda-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lambda-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lambda-labs/finops/lambda-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/lambda-labs-finops.yml
- group: commercial
  href: https://artifacts.apis.io/lambda-labs/plans/lambda-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lambda-labs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lambda-labs/capabilities/lambda-labs-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lambda-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lambda-labs/agentic-access/lambda-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lambda-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lambda-labs/security/lambda-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lambda-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lambda-labs/security/lambda-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lambda-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lambda-labs/security/lambda-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lambda-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lambda-labs/authentication/lambda-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lambda-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lambda.ai
- group: other
  title: ''
  type: Developer
  url: https://docs.lambda.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lambda.ai
- group: start
  title: ''
  type: Portal
  url: https://cloud.lambda.ai
- group: start
  title: ''
  type: Signup
  url: https://cloud.lambda.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://cloud.lambda.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://lambda.ai/service/gpu-cloud
- group: company
  title: ''
  type: Blog
  url: https://lambda.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lambda.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lambda.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://lambda.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LambdaLabsML
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lambda-labs
- group: build
  title: ''
  type: SDKs
  url: https://lambda.ai/lambda-stack-deep-learning-software
- group: other
  title: ''
  type: GPUs
  url: ''
- group: commercial
  href: https://artifacts.apis.io/lambda-labs/terms/lambda-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lambda-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lambda-labs/privacy/lambda-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lambda-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lambda-labs/eligibility/lambda-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lambda-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lambda-labs/ai-preferences/lambda-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lambda-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lambda-labs/data-license/lambda-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lambda-labs-data-license.yml
created: '2026-05-23'
description: Lambda (formerly Lambda Labs) is a GPU cloud provider offering on-demand NVIDIA GPU instances, 1-Click Clusters of 16-2,000+ interconnected H100 and B200 GPUs, long-term reserved Hyperplane capacity, filesystems, firewalls, and SSH key management. Lambda Cloud is accessed via a REST control-plane API, the web console, and SDKs/CLI tooling.
features:
- description: Self-serve, first-come access to 1x, 2x, 4x, and 8x NVIDIA GPU virtual machines billed per-hour with no egress fees.
  name: On-Demand GPU Instances
- description: Pre-configured clusters of 16-2,000+ interconnected H100 SXM or B200 GPUs for distributed training.
  name: 1-Click Clusters
- description: Long-term reserved GPU clusters sold via direct sales engagement for sustained training workloads.
  name: Hyperplane Reserved Capacity
- description: Pre-installed CUDA, cuDNN, PyTorch, and TensorFlow software stack across all Lambda Cloud instances.
  name: Lambda Stack
- description: Persistent, sharable storage attached to on-demand instances for datasets and checkpoints.
  name: Filesystems
finops:
- has_sources: true
  method: derived
  name: Lambda Finops
  primary_unit: gpu per hour
  service_category: ''
  slug: lambda-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lambda-labs.png
integrations:
- description: Reference workflows and templates for serving and training Hugging Face models on Lambda Cloud.
  name: Hugging Face
- description: PyTorch ships pre-installed via Lambda Stack on all instances.
  name: PyTorch
- description: TensorFlow ships pre-installed via Lambda Stack on all instances.
  name: TensorFlow
layout: provider
modified: '2026-05-29'
name: Lambda
nav: Providers
network: true
overview: 'Lambda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Inference API, Audit Events API, Fabric API, and 10 more. Tagged areas include Artificial Intelligence, Cloud, Cluster, Compute, and GPU.


  The Lambda catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lambda''s developer surface includes authentication, documentation, developer portal, signup flow, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Lambda Plans Pricing
  plan_count: 16
  slug: lambda-labs-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Lambda Rate Limits
  slug: lambda-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Lambda — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: lambda-labs-asyncapi-spectral-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 11.4
    contract_quality: 59.7
    developer_ergonomics: 46.4
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lambda-labs/lambda-labs-2026-06-20T184251.png
security:
- kind: authentication
  name: Lambda Authentication
  slug: lambda-labs-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Lambda Domain Security
  slug: lambda-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lambda Vulnerability Disclosure
  slug: lambda-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lambda Trust Center
  slug: lambda-labs-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017
slug: lambda-labs
tags:
- Artificial Intelligence
- Cloud
- Cluster
- Compute
- GPU
- Inference
- Machine Learning
- Real-Time
website: https://lambda.ai
---
