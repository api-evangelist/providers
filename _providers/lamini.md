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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Lamini Agentic Access
  operation_count: 32
  slug: lamini-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: Text embedding generation.
  name: Lamini Embeddings API
  slug: lamini-embeddings-api
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: Classify text into categories.
  name: Lamini Classifier API
  slug: lamini-classifier-api
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: Run inference on your tuned models or base open source models.
  name: Lamini Completions API
  slug: lamini-completions-api
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: The memory rag API from Lamini — 5 operation(s) for memory rag.
  name: Lamini memory rag API
  slug: lamini-memory-rag-api
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: Manages models stored on your Lamini Platform.
  name: Lamini model management API
  slug: lamini-model-management-api
- baseURL: https://api.lamini.ai
  baseurl_source: declared
  description: Create and manage model training jobs.
  name: Lamini Train API
  slug: lamini-train-api
artifact_total: 19
collections:
- collection_type: open
  name: Lamini Platform Classify API
  slug: open-lamini-classify-api
- collection_type: open
  name: Lamini Platform Classify Embeddings API
  slug: open-lamini-embeddings-api
- collection_type: open
  name: Lamini Platform Classify Fine-Tuning API
  slug: open-lamini-fine-tuning-api
- collection_type: open
  name: Lamini Platform Classify Inference API
  slug: open-lamini-inference-api
- collection_type: open
  name: Lamini Classify Platform API
  slug: open-lamini-platform-api
- collection_type: open
  name: Lamini Platform API
  slug: open-lamini
common:
- group: other
  href: https://artifacts.apis.io/lamini/capabilities/lamini-capability-edges.yml
  title: Lamini Business Capability Map
  type: CapabilityMap
  url: capabilities/lamini-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lamini/agentic-access/lamini-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lamini-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lamini/security/lamini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamini-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lamini/authentication/lamini-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lamini-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lamini-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lamini-ai
- group: company
  title: ''
  type: Website
  url: https://www.lamini.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lamini.ai
- group: commercial
  href: https://artifacts.apis.io/lamini/plans/lamini-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lamini-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lamini/rate-limits/lamini-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lamini-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lamini/finops/lamini-finops.yml
  title: ''
  type: FinOps
  url: finops/lamini-finops.yml
created: '2026-06-20'
description: Lamini is an enterprise LLM platform for fine-tuning, tuning, and serving custom open models. Its Memory Tuning approach embeds factual recall into models to reduce hallucination, and the platform exposes a REST API for inference (completions), fine-tuning jobs, classification, and embeddings over open base models, deployable in Lamini's cloud, on-demand GPU cluster, or on-premises.
finops:
- has_sources: true
  method: generated
  name: Lamini Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: lamini-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lamini.png
layout: provider
modified: '2026-06-20'
name: Lamini
nav: Providers
network: true
overview: 'Lamini publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Embeddings API, Classifier API, Completions API, and 3 more. Tagged areas include Artificial Intelligence, LLM, Fine-Tuning, Memory Tuning, and Inference.


  The Lamini catalog on APIs.io includes 1 Spectral governance ruleset.


  Lamini''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Lamini Plans Pricing
  plan_count: 2
  slug: lamini-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Lamini Rate Limits
  slug: lamini-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Lamini API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 9
  slug: lamini-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lamini/lamini-2026-06-20T184254.png
security:
- kind: authentication
  name: Lamini Authentication
  slug: lamini-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lamini Domain Security
  slug: lamini-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lamini
tags:
- Artificial Intelligence
- LLM
- Fine-Tuning
- Memory Tuning
- Inference
website: https://www.lamini.ai
---
