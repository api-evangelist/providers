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
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Morph Agentic Access
  operation_count: 3
  slug: morph-labs-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Infinibranch microVM (Firecracker) sandbox infrastructure for agents - a user-scoped API for managing instances and snapshots with sub-250ms branch, snapshot, and restore, command exec (including SSE)
  name: Morph Cloud Sandboxes API
  slug: morph-cloud-sandboxes-api
- baseURL: https://api.morphllm.com/v1
  baseurl_source: declared
  description: The Apply API from Morph — 1 operation(s) for apply.
  name: Morph Apply API
  slug: morph-labs-apply-api
- baseURL: https://api.morphllm.com/v1
  baseurl_source: declared
  description: The Embeddings API from Morph — 1 operation(s) for embeddings.
  name: Morph Embeddings API
  slug: morph-labs-embeddings-api
- baseURL: https://api.morphllm.com/v1
  baseurl_source: declared
  description: The Rerank API from Morph — 1 operation(s) for rerank.
  name: Morph Rerank API
  slug: morph-labs-rerank-api
artifact_total: 15
collections:
- collection_type: open
  name: Morph Apply API
  slug: open-morph-labs-apply-api
- collection_type: open
  name: Morph Apply Embeddings API
  slug: open-morph-labs-embeddings-api
- collection_type: open
  name: Morph Apply Rerank API
  slug: open-morph-labs-rerank-api
- collection_type: open
  name: Morph API
  slug: open-morph-labs
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.morphllm.com/pricing
- group: other
  href: https://artifacts.apis.io/morph-labs/capabilities/morph-labs-capability-edges.yml
  title: Morph Business Capability Map
  type: CapabilityMap
  url: capabilities/morph-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/morph-labs/agentic-access/morph-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/morph-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/morph-labs/security/morph-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morph-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/morph-labs/authentication/morph-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morph-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morphllm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morph-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/morph-labs
- group: company
  title: ''
  type: Website
  url: https://morphllm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morphllm.com
- group: commercial
  href: https://artifacts.apis.io/morph-labs/plans/morph-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morph-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/morph-labs/rate-limits/morph-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/morph-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/morph-labs/finops/morph-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/morph-labs-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/morphllm/morph-claude-code-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://morphllm.com/.well-known/agent-skills/index.json
created: '2026-06-20'
description: Morph builds fast models that improve AI coding agents. Its OpenAI-compatible API serves the Apply (Fast Apply) model that deterministically merges LLM-generated code edits into source files at 10,500+ tokens/second, plus code embeddings and reranking. Morph Cloud adds Infinibranch microVM sandboxes that snapshot, branch, and restore entire VM states in under 250ms for agent workloads.
finops:
- has_sources: true
  method: generated
  name: Morph Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: morph-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/morph-labs.png
layout: provider
modified: '2026-06-20'
name: Morph
nav: Providers
network: true
overview: 'Morph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Apply API, Embeddings API, Rerank API, and 1 more. Tagged areas include Artificial Intelligence, Code Editing, Fast Apply, Embeddings, and Sandbox.


  The Morph catalog on APIs.io includes 1 Spectral governance ruleset.


  Morph''s developer surface includes pricing, authentication, documentation, and 12 more developer resources.'
plans:
- name: Morph Plans Pricing
  plan_count: 21
  slug: morph-labs-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Morph Rate Limits
  slug: morph-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Morph API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: morph-labs-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.47
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 35.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/morph-labs/morph-labs-2026-06-20T185812.png
security:
- kind: authentication
  name: Morph Authentication
  slug: morph-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Morph Domain Security
  slug: morph-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: morph-labs
tags:
- Artificial Intelligence
- Code Editing
- Fast Apply
- Embeddings
- Sandbox
website: https://morphllm.com/
---
