---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.keywordsai.co'', ''status'': 301, ''note'': ''declared website redirects to https://www.respan.ai/ — a different registrable domain (keywordsai.co -> respan.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Keywords AI Agentic Access
  operation_count: 20
  slug: keywordsai-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Datasets and dataset logs.
  name: Keywords AI Datasets API
  slug: keywordsai-datasets-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Output-scoring evaluators.
  name: Keywords AI Evaluators API
  slug: keywordsai-evaluators-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Prompt / model experiments.
  name: Keywords AI Experiments API
  slug: keywordsai-experiments-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: OpenAI-compatible LLM proxy (chat completions).
  name: Keywords AI Gateway API
  slug: keywordsai-gateway-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Asynchronous request / span logging.
  name: Keywords AI Logging API
  slug: keywordsai-logging-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Prompt and prompt-version management.
  name: Keywords AI Prompts API
  slug: keywordsai-prompts-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: Multi-turn conversation threads.
  name: Keywords AI Threads API
  slug: keywordsai-threads-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: OpenTelemetry-aligned distributed traces.
  name: Keywords AI Traces API
  slug: keywordsai-traces-api
- baseURL: https://api.keywordsai.co/api
  baseurl_source: declared
  description: End-user (customer) analytics.
  name: Keywords AI Users API
  slug: keywordsai-users-api
artifact_total: 29
asyncapis:
- description: AsyncAPI 2.6 description of Keywords AI's **chat completion streaming** surface on the OpenAI-compatible gateway. Keywords AI does not publish a WebSocket API. The only asynchronous / event-style tran
  name: Keywords AI Chat Completions Streaming (HTTP + SSE)
  slug: keywordsai-asyncapi
collections:
- collection_type: open
  name: Keywords AI Datasets API
  slug: open-keywordsai-datasets-api
- collection_type: open
  name: Keywords AI Datasets Evaluators API
  slug: open-keywordsai-evaluators-api
- collection_type: open
  name: Keywords AI Datasets Experiments API
  slug: open-keywordsai-experiments-api
- collection_type: open
  name: Keywords AI Datasets Gateway API
  slug: open-keywordsai-gateway-api
- collection_type: open
  name: Keywords AI Datasets Logging API
  slug: open-keywordsai-logging-api
- collection_type: open
  name: Keywords AI Datasets Prompts API
  slug: open-keywordsai-prompts-api
- collection_type: open
  name: Keywords AI Datasets Threads API
  slug: open-keywordsai-threads-api
- collection_type: open
  name: Keywords AI Datasets Traces API
  slug: open-keywordsai-traces-api
- collection_type: open
  name: Keywords AI Datasets Users API
  slug: open-keywordsai-users-api
- collection_type: open
  name: Keywords AI API
  slug: open-keywordsai
common:
- group: company
  title: ''
  type: Blog
  url: https://www.respan.ai/blog
- group: other
  href: https://artifacts.apis.io/keywordsai/capabilities/keywordsai-capability-edges.yml
  title: Keywords AI Business Capability Map
  type: CapabilityMap
  url: capabilities/keywordsai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keywordsai/agentic-access/keywordsai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keywordsai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keywordsai/security/keywordsai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keywordsai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keywordsai/security/keywordsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keywordsai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keywordsai/authentication/keywordsai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keywordsai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Keywords-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keywordsai
- group: company
  title: ''
  type: Website
  url: https://www.keywordsai.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keywordsai.co
- group: commercial
  href: https://artifacts.apis.io/keywordsai/plans/keywordsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keywordsai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keywordsai/rate-limits/keywordsai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keywordsai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keywordsai/finops/keywordsai-finops.yml
  title: ''
  type: FinOps
  url: finops/keywordsai-finops.yml
- group: other
  href: https://artifacts.apis.io/keywordsai/compliance/keywordsai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keywordsai-compliance.yml
created: '2026-06-20'
description: Keywords AI is an LLM observability and gateway platform. It exposes an OpenAI-compatible proxy (chat completions across 250+ models) plus REST APIs for request logging, prompt management, threads, evaluations, and traces - all under a single Bearer-authenticated API at https://api.keywordsai.co/api. (The company is rebranding to Respan; the keywordsai.co host and API remain active.)
finops:
- has_sources: true
  method: generated
  name: Keywords AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: keywordsai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keywordsai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.keywordsai.co over HTTP.
  name: Keywords AI MCP Server
  slug: keywordsai
modified: '2026-10-06'
name: Keywords AI
nav: Providers
network: true
overview: 'Keywords AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Datasets API, Evaluators API, Experiments API, and 6 more. Tagged areas include Artificial Intelligence, LLM, Observability, Gateways, and Monitoring.


  The Keywords AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Keywords AI''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Keywords AI Plans Pricing
  plan_count: 3
  slug: keywordsai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Keywords AI Rate Limits
  slug: keywordsai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Keywords AI — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: keywordsai-asyncapi-spectral-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 11.4
    contract_quality: 55.5
    developer_ergonomics: 15.1
    discoverability: 68.3
    operational_transparency: 11.9
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keywordsai/keywordsai-2026-06-20T184016.png
security:
- kind: authentication
  name: Keywords AI Authentication
  slug: keywordsai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Keywords AI Domain Security
  slug: keywordsai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Keywords AI Trust Center
  slug: keywordsai-trust-center
  summary_line: HIPAA, GDPR
slug: keywordsai
tags:
- Artificial Intelligence
- LLM
- Observability
- Gateways
- Monitoring
- Real-Time
website: https://www.keywordsai.co
---
