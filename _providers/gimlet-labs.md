---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://gimletlabs.ai/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://gimletlabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://gimletlabs.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://gimletlabs.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://gimletlabs.ai/contact_us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gimletlabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gimletlabs.ai/legal/terms_and_conditions/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gimletlabs.ai/legal/terms_and_conditions/privacy_policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gimletlabs.ai
- group: auth
  title: ''
  type: Compliance
  url: https://gimletlabs.ai/legal/security/certifications
- group: auth
  href: https://artifacts.apis.io/gimlet-labs/security/gimlet-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gimlet-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://gimletlabs.ai/legal/security/response
- group: auth
  href: https://artifacts.apis.io/gimlet-labs/security/gimlet-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gimlet-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gimlet-labs/llms/gimlet-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gimlet-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gimlet-labs/terms/gimlet-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gimlet-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gimlet-labs/privacy/gimlet-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gimlet-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gimlet-labs/compliance/gimlet-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gimlet-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/gimlet-labs/eligibility/gimlet-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gimlet-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gimlet-labs/ai-preferences/gimlet-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gimlet-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gimlet-labs/data-license/gimlet-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gimlet-labs-data-license.yml
created: '2026-07-17'
description: Gimlet Labs is an applied research lab building high-performance AI infrastructure — inference systems, schedulers, and compilers optimized for agentic and multimodal AI workloads across heterogeneous hardware. Its products include Gimlet Cloud, an agent-native serverless managed inference cloud for deploying single- and multi-agent systems that combine LLMs, multimodal and diffusion models, code sandboxes, web search, and custom data sources with automatic scaling; and kforge, a tool that autonomously generates optimized low-level PyTorch kernels across CUDA, ROCm, and Metal backends (NVIDIA, AMD, Intel, Apple) without manual kernel writing. The lab's research spans autonomous kernel generation, SLA-aware scheduling of multi-stage agent workloads across datacenters, edge/cloud workload partitioning, an MLIR-based universal AI compiler, headless DPU/accelerator hardware architectures, and cost-aware optimization for multitenant environments. Gimlet Labs is backed by Menlo Ventures.
  As of mid-2026 the developer surface is largely pre-launch, with a waitlist and access-gated documentation; no public OpenAPI, SDKs, or MCP server were found during enrichment.
image: https://gimletlabs.ai/og-image.png
layout: provider
modified: '2026-10-06'
name: Gimlet Labs
nav: Providers
network: true
overview: 'Gimlet Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Infrastructure, Machine Learning, and Inference.


  Gimlet Labs'' developer surface includes documentation, engineering blog, support, and 17 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gimlet-labs/gimlet-labs-2026-07-25T215821.png
security:
- kind: domain-security
  name: Gimlet Labs Domain Security
  slug: gimlet-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gimlet Labs Vulnerability Disclosure
  slug: gimlet-labs-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Gimlet Labs Trust Center
  slug: gimlet-labs-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
slug: gimlet-labs
tags:
- Company
- Artificial Intelligence
- AI Infrastructure
- Machine Learning
- Inference
- Agents
- Compilers
- GPU
- Serverless
website: https://gimletlabs.ai
---
