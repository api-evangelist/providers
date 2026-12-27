---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible HTTP inference gateway. One client works against every upstream provider; per-workflow routing rules pick the model, provider, and infrastructure, with a layered exact/prefix/semanti
  name: Cumulus Inference Gateway
  slug: cumulus-inference-gateway
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://cumuluslabs.io/blog
- group: auth
  href: https://artifacts.apis.io/cumulus-labs/security/cumulus-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cumulus-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cumuluslabs.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cumuluslabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cumuluslabs.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cumuluslabs.io/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cumuluslabs.io/inference/overview/
- group: company
  title: ''
  type: Blog
  url: https://cumulus.blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cumulus-compute-labs
- group: operate
  title: ''
  type: Support
  url: mailto:founders@cumuluslabs.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cumuluslabs.io/terms-of-service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cumuluslabs.io/privacy-policy.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cumuluscomputelabs/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cumuluslabsio
- group: auth
  href: https://artifacts.apis.io/cumulus-labs/authentication/cumulus-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cumulus-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/cumulus-labs/conventions/cumulus-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cumulus-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cumulus-labs/conformance/cumulus-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cumulus-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/cumulus-labs/lifecycle/cumulus-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cumulus-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cumulus-labs/llms/cumulus-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cumulus-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cumulus-labs/terms/cumulus-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cumulus-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cumulus-labs/privacy/cumulus-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cumulus-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cumulus-labs/eligibility/cumulus-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cumulus-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cumulus-labs/ai-preferences/cumulus-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cumulus-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cumulus-labs/data-license/cumulus-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cumulus-labs-data-license.yml
created: '2026-07-17'
description: Cumulus Labs is a Y Combinator (W26) company building a unified inference platform for production AI. Cumulus consolidates the eight subsystems teams normally assemble from separate vendors — an OpenAI-compatible gateway, a per-workflow router, a layered prompt/KV cache, request-level observability, continuous shadow evaluation, one-click LoRA fine-tuning, custom open-weight hosting, and the proprietary Ion inference engine running on NVIDIA Grace and Blackwell GPUs — behind a single OpenAI-compatible API at api.cumuluslabs.io/v1. Ion's custom attention kernels deliver 30-50% more throughput than stock vLLM and SGLang, and the gateway is a drop-in replacement for the OpenAI, Anthropic, LangChain, LlamaIndex, and Vercel AI SDKs — change one line of configuration and keep your existing code.
image: https://cumuluslabs.io/cumulus-logo/Cumulus-White.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.cumuluslabs.io over HTTP.
  name: Cumulus Labs MCP Server
  slug: cumulus-labs
modified: '2026-10-06'
name: Cumulus Labs
nav: Providers
network: true
overview: 'Cumulus Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inference, LLM, AI Infrastructure, and GPU.


  Cumulus Labs'' developer surface includes engineering blog, documentation, getting-started guide, API reference, support, authentication, and 18 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 28.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cumulus-labs/cumulus-labs-2026-07-25T210923.png
security:
- kind: authentication
  name: Cumulus Labs Authentication
  slug: cumulus-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cumulus Labs Domain Security
  slug: cumulus-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cumulus-labs
tags:
- Company
- Inference
- LLM
- AI Infrastructure
- GPU
- Machine Learning
- Model Serving
- Fine-Tuning
- API Gateway
- Y Combinator
website: https://cumuluslabs.io/
---
