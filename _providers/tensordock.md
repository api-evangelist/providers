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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 17
  human_in_the_loop: 3
  name: TensorDock Agentic Access
  operation_count: 33
  slug: tensordock-agentic-access
  summary_line: 33 operations · 17 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard.tensordock.com
  baseurl_source: spec
  description: The current TensorDock Instances API (v2) at https://dashboard.tensordock.com/api/v2/instances for creating, listing, inspecting, starting, stopping, modifying, and deleting GPU and CPU virtual machin
  name: TensorDock Instances API
  slug: tensordock-instances-api
- baseURL: https://dashboard.tensordock.com
  baseurl_source: spec
  description: The TensorDock Secrets API (v2) for managing SSH keys and generic secrets that are encrypted at rest and in transit and can be attached to instances at deploy time. Two secret types are supported — `S
  name: TensorDock Secrets API
  slug: tensordock-secrets-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Verify and list API authorization pairs
  name: TensorDock Authorization API
  slug: tensordock-authorization-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Retrieve balance, revenue, and monthly summaries
  name: TensorDock Billing API
  slug: tensordock-billing-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy, scale, terminate, and inspect containers
  name: TensorDock Containers API
  slug: tensordock-containers-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Discover available hostnodes and GPU/CPU configurations
  name: TensorDock Hostnodes API
  slug: tensordock-hostnodes-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy and inspect pre-configured Instant VMs
  name: TensorDock Instant VMs API
  slug: tensordock-instant-vms-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Validate spot instance pricing for new and existing instances
  name: TensorDock Spot API
  slug: tensordock-spot-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy, list, start, stop, modify, and delete virtual machines
  name: TensorDock Virtual Machines API
  slug: tensordock-virtual-machines-api
artifact_total: 55
collections:
- collection_type: postman
  name: TensorDock Instances API
  slug: postman-tensordock-instances-api
- collection_type: postman
  name: TensorDock Instances Secrets API
  slug: postman-tensordock-secrets-api
- collection_type: open
  name: TensorDock Marketplace Authorization API
  slug: open-tensordock-authorization-api
- collection_type: open
  name: TensorDock Marketplace Billing API
  slug: open-tensordock-billing-api
- collection_type: open
  name: TensorDock Marketplace Containers API
  slug: open-tensordock-containers-api
- collection_type: open
  name: TensorDock Marketplace Hostnodes API
  slug: open-tensordock-hostnodes-api
- collection_type: open
  name: TensorDock Instances API
  slug: open-tensordock-instances-api
- collection_type: open
  name: TensorDock Marketplace Instant VMs API
  slug: open-tensordock-instant-vms-api
- collection_type: open
  name: TensorDock Instances Secrets API
  slug: open-tensordock-secrets-api
- collection_type: open
  name: TensorDock Marketplace Spot API
  slug: open-tensordock-spot-api
- collection_type: open
  name: TensorDock Marketplace Virtual Machines API
  slug: open-tensordock-virtual-machines-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.tensordock.com/
- group: other
  href: https://artifacts.apis.io/tensordock/capabilities/tensordock-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tensordock-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tensordock/overview
- group: agent
  href: https://artifacts.apis.io/tensordock/agentic-access/tensordock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tensordock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tensordock/security/tensordock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensordock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tensordock/authentication/tensordock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tensordock-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.tensordock.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com
- group: docs
  title: ''
  type: Documentation
  url: https://dashboard.tensordock.com/api/docs
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/20973002/2s8YzMYRDc
- group: start
  title: ''
  type: GettingStarted
  url: https://dashboard.tensordock.com/api/docs/getting-started
- group: start
  title: ''
  type: Console
  url: https://dashboard.tensordock.com
- group: start
  title: ''
  type: Sandbox
  url: https://dashboard.tensordock.com/deploy
- group: start
  title: ''
  type: Sandbox
  url: https://dashboard.tensordock.com/deploy_cpu
- group: start
  title: ''
  type: Signup
  url: https://dashboard.tensordock.com/api
- group: company
  title: ''
  type: Blog
  url: https://blog.tensordock.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://tensordock.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/legal-information/legal-information
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.tensordock.com/legal-information/terms-of-service-tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.tensordock.com/legal-information/tensordock-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.tensordock.com/legal-information/acceptable-use-policy-aup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/legal-information/downtime-compensation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/legal-information/taxes-vat-gst
- group: operate
  title: ''
  type: Support
  url: https://marketplace.tensordock.com/support
- group: operate
  title: ''
  type: Support
  url: https://marketplace.tensordock.com/faq
- group: operate
  title: ''
  type: Forums
  url: https://tensordock.userjot.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TensorDock
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tensordock
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/tensordock
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCsCAK6krPmRe3Y7Hp5QHXQg
- group: operate
  title: ''
  type: Forums
  url: https://discord.gg/Xyzjjuj6zf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tensordock
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tensordock/tensordock-rs
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/tensordock/
- group: build
  title: ''
  type: Tools
  url: https://github.com/tensordock/dashboard-frontend-template
- group: build
  title: ''
  type: Tools
  url: https://github.com/tensordock/wireguard-manager
- group: build
  title: ''
  type: Tools
  url: https://github.com/tensordock/tensorblog
- group: build
  title: ''
  type: Tools
  url: https://github.com/tensordock/hosting-install
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/introduction-to-core-compute-vms
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/spot-instances
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/cloud-init
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/how-to-ssh-into-your-instance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/how-to-rdp-into-your-instance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/whitelabel/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com/whitelabel/setting-up-a-storefront
- group: start
  title: ''
  type: Signup
  url: https://www.tensordock.com/host.html
- group: commercial
  href: https://artifacts.apis.io/tensordock/plans/tensordock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tensordock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tensordock/rate-limits/tensordock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tensordock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tensordock/finops/tensordock-finops.yml
  title: ''
  type: FinOps
  url: finops/tensordock-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://marketplace.tensordock.com
- group: commercial
  href: https://artifacts.apis.io/tensordock/terms/tensordock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tensordock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tensordock/privacy/tensordock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tensordock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tensordock/eligibility/tensordock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tensordock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tensordock/ai-preferences/tensordock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tensordock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tensordock/data-license/tensordock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tensordock-data-license.yml
created: '2026-05-25'
description: TensorDock operates a global GPU cloud marketplace that connects independent hardware hosts with customers needing affordable on-demand and spot GPU compute. The platform exposes two REST APIs — the original Marketplace API (v0) at marketplace.tensordock.com and the newer Instances API (v2) at dashboard.tensordock.com — to deploy, manage, and scale virtual machines across 100+ locations in 20+ countries with 42+ GPU models ranging from consumer RTX cards to H100 SXM5. TensorDock targets AI startups, researchers, rendering shops, and gaming services that need cost-effective compute (advertised at up to 80% less than hyperscalers) without quotas or long-term commitments.
examples:
- key_count: 2
  name: TensorDock Create Instance Example
  slug: tensordock-create-instance-example
- key_count: 2
  name: TensorDock Create Secret Example
  slug: tensordock-create-secret-example
- key_count: 2
  name: TensorDock List Hostnodes Example
  slug: tensordock-list-hostnodes-example
- key_count: 2
  name: TensorDock List Instances Example
  slug: tensordock-list-instances-example
- key_count: 2
  name: TensorDock Spot Validate New Example
  slug: tensordock-spot-validate-new-example
features:
- GPU marketplace aggregating 30,000+ GPUs across 100+ locations in 20+ countries
- 42+ NVIDIA GPU models from consumer (RTX 3090/4090/5090) to data center (H100 SXM5, A100, V100, L40S, L4, RTX 6000 Ada, A6000)
- Per-microsecond billing with pay-as-you-go and reserved pricing on request
- On-demand virtual machines with KVM virtualization, root access, and dedicated GPU passthrough
- Spot/interruptible instances with custom bid pricing and soft-validate APIs
- Instant VMs (beta) with sub-30-second deployment from pre-configured templates
- Container deployment, scaling, and termination endpoints
- CPU-only Compute VMs from $0.012/vCPU/hour for transcoding and batch jobs
- Windows 10 and Linux (Ubuntu, Debian, CentOS) images plus custom cloud-init support
- Whitelabel storefront product for resellers and managed cloud providers
- Two REST APIs — Marketplace v0 (api_key + api_token, form parameters) and Instances v2 (Bearer token, JSON:API envelope)
- Secrets API (v2) with SSHKEY and GENERIC/SECRET types, encrypted at rest and in transit
- Hostnode discovery API listing all available GPU/CPU configurations per location
- 99.99% uptime SLA per host with agent-based monitoring and downtime compensation policy
- SSH access revoked from hosts and active monitoring for tenant isolation
- Postman collection covering Authorization, Hostnodes, Virtual Machines, Spot validation, Containers, and Billing endpoint groups
- Rust client wrapper (tensordock-rs) and community Python SDK
- 100 requests per minute per organization on the v2 API
- Customer balance, revenue, and monthly summary endpoints for host operators
finops:
- has_sources: true
  method: derived
  name: TensorDock Finops
  primary_unit: hour
  service_category: ''
  slug: tensordock-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tensordock.png
json_schemas:
- name: TensorDock Hostnode
  property_count: 5
  slug: tensordock-hostnode
- name: TensorDock Instance
  property_count: 1
  slug: tensordock-instance
jsonld:
- class_count: 0
  name: Tensordock Context
  property_count: 9
  slug: tensordock-context
layout: provider
modified: '2026-05-25'
name: TensorDock
nav: Providers
network: true
overview: 'TensorDock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Instances API, Secrets API, Authorization API, and 6 more. Tagged areas include GPU, Cloud, Marketplace, Compute, and Virtual Machines.


  The TensorDock catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TensorDock''s developer surface includes authentication, developer portal, documentation, getting-started guide, developer console, sandbox, signup flow, and 48 more developer resources.'
plans:
- name: TensorDock Plans Pricing
  plan_count: 5
  slug: tensordock-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: TensorDock Rate Limits
  slug: tensordock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TensorDock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tensordock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: TensorDock API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: tensordock-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.33
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.9
    catalog_earned_first_party: 12.0
    catalog_gap: 51.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 13.6
    contract_quality: 61.9
    developer_ergonomics: 65.5
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 55.3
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
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tensordock/tensordock-2026-06-20T195118.png
security:
- kind: authentication
  name: TensorDock Authentication
  slug: tensordock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TensorDock Domain Security
  slug: tensordock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tensordock
tags:
- GPU
- Cloud
- Marketplace
- Compute
- Virtual Machines
- Artificial Intelligence
- Machine Learning
- Bare Metal
- Spot Instances
- Containers
website: https://www.tensordock.com/
---
