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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: getAuditEvents
    intent: List audit events
    question: Who changed resources in my account and when?
  phrasing_ops: 1
  slug: lambda-labs-audit-events-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Fabric API from Lambda — 2 operation(s) for fabric.
  name: Lambda Fabric API
  phrasing_intents:
  - id: createFabricPartition
    intent: Create a Fabric partition
    question: How do I create a new partition in a region for my Fabric workspace?
  - id: updateFabricPartition
    intent: Rename a Fabric partition
    question: How do I rename an existing Fabric partition?
  - id: deleteFabricPartition
    intent: Delete a Fabric partition
    question: How do I delete a Fabric partition?
  phrasing_ops: 3
  slug: lambda-labs-fabric-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Filesystems API from Lambda — 3 operation(s) for filesystems.
  name: Lambda Filesystems API
  phrasing_intents:
  - id: listFilesystems
    intent: List my Lambda Cloud filesystems
    question: Which filesystems do I have in Lambda Cloud?
  - id: createFilesystem
    intent: Create a filesystem
    question: How do I create a new filesystem in a region?
  - id: filesystemDelete
    intent: Delete a filesystem
    question: How do I delete a filesystem?
  phrasing_ops: 3
  slug: lambda-labs-filesystems-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Firewalls API from Lambda — 4 operation(s) for firewalls.
  name: Lambda Firewalls API
  phrasing_intents:
  - id: firewallRulesList
    intent: List inbound firewall rules
    question: Which inbound firewall rules are currently active on my instances?
  - id: firewallRulesSet
    intent: Replace inbound firewall rules
    question: How do I overwrite all inbound firewall rules at once?
  - id: firewallRulesetsList
    intent: List firewall rulesets
    question: What firewall rulesets have I created?
  - id: createFirewallRuleset
    intent: Create a firewall ruleset
    question: How do I create a firewall ruleset for a specific region?
  - id: getGlobalFirewallRuleset
    intent: Get the global firewall ruleset
    question: What rules does the global firewall ruleset contain?
  - id: updateGlobalFirewallRuleset
    intent: Update the global firewall ruleset
    question: How do I change the rules in the global firewall ruleset?
  - id: getFirewallRuleset
    intent: Get a firewall ruleset
    question: What rules are in a particular firewall ruleset?
  - id: updateFirewallRuleset
    intent: Update a firewall ruleset
    question: How do I change the rules in a firewall ruleset?
  phrasing_ops: 9
  slug: lambda-labs-firewalls-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Images API from Lambda — 1 operation(s) for images.
  name: Lambda Images API
  phrasing_intents:
  - id: listImages
    intent: List available images by region
    question: Which machine images can I launch instances from in a given region?
  phrasing_ops: 1
  slug: lambda-labs-images-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Instances API from Lambda — 6 operation(s) for instances.
  name: Lambda Instances API
  phrasing_intents:
  - id: launchInstance
    intent: Launch an on-demand cloud instance
    question: How do I spin up a new Lambda Cloud instance in a specific region?
  - id: restartInstance
    intent: Restart instances
    question: How do I reboot several instances at once?
  - id: terminateInstance
    intent: Terminate instances
    question: How do I shut down and terminate instances I no longer need?
  - id: listInstanceTypes
    intent: List available instance types
    question: Which instance types are available and what do they cost?
  - id: listInstances
    intent: List my running instances
    question: Which instances am I running right now?
  - id: getInstance
    intent: Get an instance's details
    question: Is a particular instance running?
  - id: postInstance
    intent: Rename an instance
    question: Can I change the name of an instance?
  phrasing_ops: 7
  slug: lambda-labs-instances-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Regions API from Lambda — 1 operation(s) for regions.
  name: Lambda Regions API
  phrasing_intents:
  - id: listRegions
    intent: List available regions
    question: Which regions can I launch instances into?
  phrasing_ops: 1
  slug: lambda-labs-regions-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The SSH keys API from Lambda — 2 operation(s) for ssh keys.
  name: Lambda SSH keys API
  phrasing_intents:
  - id: listSSHKeys
    intent: List my SSH keys
    question: Which SSH keys are stored on my Lambda Cloud account?
  - id: addSSHKey
    intent: Add or generate an SSH key
    question: How do I upload an existing public SSH key to my account?
  - id: deleteSSHKey
    intent: Delete an SSH key
    question: How do I remove an SSH key I no longer use?
  phrasing_ops: 3
  slug: lambda-labs-ssh-keys-api
- baseURL: https://cloud.lambda.ai/api/v1
  baseurl_source: declared
  description: The Lambda Support Ticketing API is currently in beta. Contact support to enable access.
  name: Lambda Support Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List support tickets
    question: What support tickets do I have open?
  - id: createTicket
    intent: Open a support ticket
    question: How do I open a support ticket for an issue?
  - id: getTicket
    intent: Get a support ticket
    question: What is the status of a specific support ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: How do I change the status of an existing support ticket?
  - id: listAttachments
    intent: List attachments on a ticket
    question: Which files have been attached to a support ticket?
  - id: initiateAttachmentUpload
    intent: Start an attachment upload
    question: How do I upload a file to a support ticket?
  - id: deleteAttachment
    intent: Delete an attachment
    question: How do I remove a file from a support ticket?
  - id: completeAttachmentUpload
    intent: Mark an attachment upload as complete
    question: After uploading a file to a ticket, how do I mark it complete?
  phrasing_ops: 9
  slug: lambda-labs-support-tickets-api
artifact_total: 68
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
- group: design
  href: https://artifacts.apis.io/lambda-labs/rules/lambda-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/lambda-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/lambda-labs/rules/lambda-labs-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lambda-labs-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lambda-labs/json-ld/lambda-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lambda-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/lambda-labs/vocabulary/lambda-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lambda-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lambda-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lambda-labs/data-model/lambda-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lambda-labs-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lambda.com/
- group: auth
  href: https://artifacts.apis.io/lambda-labs/security/lambda-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lambda-labs-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lambda-labs/errors/lambda-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lambda-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lambda-labs/conformance/lambda-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lambda-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lambda-labs/llms/lambda-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lambda-labs-llms.txt
- group: auth
  href: https://artifacts.apis.io/lambda-labs/well-known/lambda-labs-lambda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lambda-labs-lambda-security.txt
- group: agent
  href: https://artifacts.apis.io/lambda-labs/well-known/lambda-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lambda-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/lambda-labs/hosts/lambda-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lambda-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/lambda-labs/integrations/lambda-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lambda-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lambda-labs/vendors/lambda-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lambda-labs-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://lambda.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lambda.com/hardware/servers/getting-started/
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
  title: Lambda Business Capability Map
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
  title: Lambda Stack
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
json_schemas:
- name: AttachmentDownloadResponse
  property_count: 2
  slug: lambda-labs-attachment-download-response
- name: AttachmentInitiateResponse
  property_count: 5
  slug: lambda-labs-attachment-initiate-response
- name: Attachment
  property_count: 7
  slug: lambda-labs-attachment
- name: AuditEvent
  property_count: 11
  slug: lambda-labs-audit-event
- name: EmptyResponse
  property_count: 0
  slug: lambda-labs-empty-response
- name: FabricPartition
  property_count: 5
  slug: lambda-labs-fabric-partition
- name: FilesystemDeleteResponse
  property_count: 1
  slug: lambda-labs-filesystem-delete-response
- name: Filesystem
  property_count: 8
  slug: lambda-labs-filesystem
- name: FirewallRule
  property_count: 4
  slug: lambda-labs-firewall-rule
- name: FirewallRuleset
  property_count: 6
  slug: lambda-labs-firewall-ruleset
- name: GeneratedSSHKey
  property_count: 4
  slug: lambda-labs-generated-sshkey
- name: GlobalFirewallRuleset
  property_count: 3
  slug: lambda-labs-global-firewall-ruleset
- name: Image
  property_count: 9
  slug: lambda-labs-image
- name: InstanceLaunchResponse
  property_count: 1
  slug: lambda-labs-instance-launch-response
- name: Instance
  property_count: 16
  slug: lambda-labs-instance
- name: InstanceTerminateResponse
  property_count: 1
  slug: lambda-labs-instance-terminate-response
- name: InstanceTypes
  property_count: 0
  slug: lambda-labs-instance-types
- name: Region
  property_count: 2
  slug: lambda-labs-region
- name: RequestedFilesystemMountEntry
  property_count: 2
  slug: lambda-labs-requested-filesystem-mount-entry
- name: RequestedTagEntry
  property_count: 2
  slug: lambda-labs-requested-tag-entry
- name: SSHKey
  property_count: 3
  slug: lambda-labs-sshkey
- name: TicketCreateResponse
  property_count: 7
  slug: lambda-labs-ticket-create-response
- name: TicketListResponse
  property_count: 2
  slug: lambda-labs-ticket-list-response
- name: Ticket
  property_count: 12
  slug: lambda-labs-ticket
jsonld:
- class_count: 69
  name: Lambda Labs Context
  property_count: 96
  slug: lambda-labs-context
layout: provider
modified: '2026-05-29'
name: Lambda
nav: Providers
network: true
overview: 'Lambda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Inference API, Audit Events API, Fabric API, and 10 more. Tagged areas include Artificial Intelligence, Cloud, Cluster, Compute, and GPU.


  The Lambda catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Lambda''s developer surface includes getting-started guide, authentication, documentation, developer portal, signup flow, pricing, engineering blog, and 40 more developer resources.'
plans:
- name: Lambda Plans Pricing
  plan_count: 16
  slug: lambda-labs-plans-pricing
random_paper: 32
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
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Lambda API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 4
  slug: lambda-labs-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.76
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 58.7
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: lambda-labs-filesystems-create-and-cleanup
  slug: lambda-labs-filesystems-create-and-cleanup
  url: https://artifacts.apis.io/lambda-labs/skills/lambda-labs-filesystems-create-and-cleanup.md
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
