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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: CloudGPU Agentic Access
  operation_count: 51
  slug: cloudgpu-app-agentic-access
  summary_line: 51 operations · 28 acting
api_count: 1
apis:
- description: OpenAI-compatible model API and per‑minute GPU rental, on one API key and one prepaid USD balance.
  name: CloudGPU API
  slug: cloudgpu-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: Discover GPUs and get task quotes without an API key. Read-only; nothing here creates paid resources.
  name: CloudGPU Agent Compute API
  slug: cloudgpu-app-agent-compute-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Agent connect API from CloudGPU, for agent connect.
  name: CloudGPU Agent connect API
  slug: cloudgpu-app-agent-connect-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Agent persistence API from CloudGPU, for agent persistence.
  name: CloudGPU Agent persistence API
  slug: cloudgpu-app-agent-persistence-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Billing API from CloudGPU, for billing.
  name: CloudGPU Billing API
  slug: cloudgpu-app-billing-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Files API from CloudGPU, for files.
  name: CloudGPU Files API
  slug: cloudgpu-app-files-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: Rent GPUs under source-specific minute or started-hour quotes
  name: CloudGPU GPU API
  slug: cloudgpu-app-gpu-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Jobs API from CloudGPU, for jobs.
  name: CloudGPU Jobs API
  slug: cloudgpu-app-jobs-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: OpenAI-compatible and Claude-compatible model API
  name: CloudGPU Models API
  slug: cloudgpu-app-models-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Public API from CloudGPU, for public.
  name: CloudGPU Public API
  slug: cloudgpu-app-public-api
- baseURL: https://cloudgpu.app
  baseurl_source: declared
  description: The Storage API from CloudGPU, for storage.
  name: CloudGPU Storage API
  slug: cloudgpu-app-storage-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/cloudgpu-app/capabilities/cloudgpu-app-capability-edges.yml
  title: CloudGPU Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudgpu-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/rules/cloudgpu-app-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudgpu-app-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/json-ld/cloudgpu-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudgpu-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/vocabulary/cloudgpu-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudgpu-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/conventions/cloudgpu-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudgpu-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/conventions/cloudgpu-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudgpu-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/conformance/cloudgpu-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudgpu-app-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/cloudgpu-app/plans/cloudgpu-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudgpu-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/data-model/cloudgpu-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudgpu-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cloudgpu-app/authentication/cloudgpu-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudgpu-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudgpu-app/errors/cloudgpu-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudgpu-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/cloudgpu-app/llms/cloudgpu-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudgpu-app-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudgpu-app/a2a/cloudgpu-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cloudgpu-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cloudgpu-app/well-known/cloudgpu-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudgpu-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudgpu-app/hosts/cloudgpu-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudgpu-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudgpu-app/vendors/cloudgpu-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudgpu-app-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://cloudgpu.app/api/console
- group: start
  title: ''
  type: Login
  url: https://cloudgpu.app/login
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudgpu.app/blog/claude-in-cursor-cline-continue-setup-2026
- group: docs
  title: ''
  type: APIReference
  url: https://cloudgpu.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/cloudgpu-app/security/cloudgpu-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudgpu-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudgpu.app
- group: docs
  title: ''
  type: Documentation
  url: https://cloudgpu.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudgpu.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://cloudgpu.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudgpu.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudgpu.app/privacy
created: '2026-11-15'
description: CloudGPU provides on-demand GPU rental and AI model APIs through a unified platform. Users can rent powerful GPUs such as RTX 4090, RTX 5090, and A100 by the minute, and access popular large language models via an OpenAI‑compatible endpoint. The service includes a balance system for prepaid minutes, token‑based model billing, and tools for deploying templates and managing workloads. Documentation covers quick start guides, pricing details, API reference, and integration examples for developers. CloudGPU aims to simplify high‑performance compute for AI applications, offering flexible billing, secure access, and a developer‑friendly API.
image: https://cloudgpu.app/og-image.png?v=2
json_schemas:
- name: Instance
  property_count: 16
  slug: cloudgpu-app-instance
- name: JobRequest
  property_count: 11
  slug: cloudgpu-app-job-request
- name: JobRerunSpec
  property_count: 4
  slug: cloudgpu-app-job-rerun-spec
- name: Job
  property_count: 23
  slug: cloudgpu-app-job
- name: Model
  property_count: 7
  slug: cloudgpu-app-model
- name: Quote
  property_count: 14
  slug: cloudgpu-app-quote
jsonld:
- class_count: 16
  name: Cloudgpu App Context
  property_count: 83
  slug: cloudgpu-app-context
layout: provider
modified: '2026-11-15'
name: CloudGPU
nav: Providers
network: true
overview: 'CloudGPU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent Compute API, Agent connect API, Agent persistence API, and 8 more. Tagged areas include Cloud GPU, GPU Rental, AI Models, OpenAI-Compatible, and Developer Platform.


  The CloudGPU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CloudGPU''s developer surface includes authentication, sandbox, getting-started guide, API reference, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: CloudGPU Plans Pricing
  plan_count: 28
  slug: cloudgpu-app-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CloudGPU API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 9
  slug: cloudgpu-app-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CloudGPU Authentication
  slug: cloudgpu-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CloudGPU Domain Security
  slug: cloudgpu-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: cloudgpu-app-apply-workspace
  slug: cloudgpu-app-apply-workspace
  url: https://artifacts.apis.io/cloudgpu-app/skills/cloudgpu-app-apply-workspace.md
- name: cloudgpu-app-create-chat-completion
  slug: cloudgpu-app-create-chat-completion
  url: https://artifacts.apis.io/cloudgpu-app/skills/cloudgpu-app-create-chat-completion.md
- name: cloudgpu-app-quote-gpu-task
  slug: cloudgpu-app-quote-gpu-task
  url: https://artifacts.apis.io/cloudgpu-app/skills/cloudgpu-app-quote-gpu-task.md
- name: cloudgpu-app-start-agent-connect
  slug: cloudgpu-app-start-agent-connect
  url: https://artifacts.apis.io/cloudgpu-app/skills/cloudgpu-app-start-agent-connect.md
slug: cloudgpu-app
tags:
- Cloud GPU
- GPU Rental
- AI Models
- OpenAI-Compatible
- Developer Platform
- Billing
website: https://cloudgpu.app
---
