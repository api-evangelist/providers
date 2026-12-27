---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FitLLM provides a free calculator to determine if a local LLM fits within GPU VRAM or Apple Silicon memory.
  name: FitLLM Agent API
  slug: fitllm-agent-api
- baseURL: https://fitllm.run
  baseurl_source: declared
  description: 'Will this local LLM fit this hardware? Auditable, architecture-aware memory estimates (MLA / sliding-window / hybrid-linear / MoE), with documented runtime/OS reserves. No auth, no key. Engine: MIT (g'
  name: FitLLM Agent API API
  slug: fitllm-agent-api-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/fitllm-run/rules/fitllm-run-rules.yml
  title: ''
  type: Spectral
  url: rules/fitllm-run-rules.yml
- group: design
  href: https://artifacts.apis.io/fitllm-run/errors/fitllm-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fitllm-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fitllm-run/conformance/fitllm-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fitllm-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fitllm-run/llms/fitllm-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitllm-run-llms.txt
- group: other
  href: https://artifacts.apis.io/fitllm-run/hosts/fitllm-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitllm-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitllm-run/vendors/fitllm-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitllm-run-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/click6067-ship-it/fitllm-engine/releases/tag/v2.22.0
- group: auth
  href: https://artifacts.apis.io/fitllm-run/security/fitllm-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitllm-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitllm.run/
- group: docs
  title: ''
  type: APIReference
  url: https://fitllm.run/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://fitllm.run/can-i-run/why-naive-vram-calculators-are-wrong
- group: start
  title: ''
  type: GettingStarted
  url: https://fitllm.run/can-i-run/why-naive-vram-calculators-are-wrong
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/click6067-ship-it/fitllm-engine
created: '2026-11-08'
description: FitLLM provides a free, auditable calculator that determines whether a local large language model (LLM) can fit within the VRAM of NVIDIA GPUs or the unified memory of Apple Silicon Macs. It accounts for model weights, quantization, KV‑cache size, attention types, and runtime overhead, offering accurate memory estimates for various architectures and configurations.
image: https://fitllm.run/api/og
layout: provider
modified: '2026-11-08'
name: FitLLM
nav: Providers
network: true
overview: 'FitLLM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Calculator, GPU, and Memory.


  The FitLLM catalog on APIs.io includes 1 Spectral governance ruleset.


  FitLLM''s developer surface includes changelog, API reference, documentation, getting-started guide, and 9 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: FitLLM API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: fitllm-run-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 26.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 37.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: FitLLM Domain Security
  slug: fitllm-run-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fitllm-run
tags:
- Artificial Intelligence
- LLM
- Calculator
- GPU
- Memory
website: https://fitllm.run/
---
