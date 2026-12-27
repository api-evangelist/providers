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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Martian Agentic Access
  operation_count: 3
  slug: martian-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.withmartian.com/v1
  baseurl_source: declared
  description: The Chat Completions API from Martian — 1 operation(s) for chat completions.
  name: Martian Chat Completions API
  slug: martian-ai-chat-completions-api
- baseURL: https://api.withmartian.com/v1
  baseurl_source: declared
  description: The Messages API from Martian — 1 operation(s) for messages.
  name: Martian Messages API
  slug: martian-ai-messages-api
- baseURL: https://api.withmartian.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Martian — 1 operation(s) for models.
  name: Martian Models API
  slug: martian-ai-models-api
artifact_total: 15
asyncapis:
- description: AsyncAPI 2.6 description of the Martian Gateway's **chat completion streaming** surface. Martian does not publish a WebSocket API. The Martian Gateway is an OpenAI-compatible model router; its only as
  name: Martian Gateway Chat Completions Streaming (HTTP + SSE)
  slug: martian-ai-asyncapi
collections:
- collection_type: open
  name: Martian Gateway Chat Completions API
  slug: open-martian-ai-chat-completions-api
- collection_type: open
  name: Martian Gateway Chat Completions Messages API
  slug: open-martian-ai-messages-api
- collection_type: open
  name: Martian Gateway Chat Completions Models API
  slug: open-martian-ai-models-api
- collection_type: open
  name: Martian Gateway API
  slug: open-martian-ai
common:
- group: other
  href: https://artifacts.apis.io/martian-ai/capabilities/martian-ai-capability-edges.yml
  title: Martian Business Capability Map
  type: CapabilityMap
  url: capabilities/martian-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/martian-ai/agentic-access/martian-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/martian-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/martian-ai/security/martian-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martian-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/martian-ai/authentication/martian-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/martian-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withmartian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withmartian
- group: company
  title: ''
  type: Website
  url: https://www.withmartian.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withmartian.com
- group: commercial
  href: https://artifacts.apis.io/martian-ai/plans/martian-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/martian-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/martian-ai/rate-limits/martian-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/martian-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/martian-ai/finops/martian-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/martian-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.withmartian.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.withmartian.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withmartian.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withmartian.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.withmartian.com/resources/support
- group: start
  title: ''
  type: SignUp
  url: https://app.withmartian.com/
- group: start
  title: ''
  type: Login
  url: https://app.withmartian.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withmartian.com
- group: build
  href: https://artifacts.apis.io/martian-ai/packages/martian-ai-packages.yml
  title: ''
  type: Packages
  url: packages/martian-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/martian-ai/packages/martian-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/martian-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/martian-ai/conventions/martian-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/martian-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/martian-ai/errors/martian-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/martian-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/martian-ai/lifecycle/martian-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/martian-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/martian-ai/conformance/martian-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/martian-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/martian-ai/well-known/martian-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/martian-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/martian-ai/mcp/martian-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/martian-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/martian-ai/llms/martian-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/martian-ai-llms.txt
created: '2026-06-20'
description: Martian operates an LLM model router and gateway that dynamically routes each request to the best underlying model across providers for the optimal balance of quality, latency, and cost. The Martian Gateway exposes a drop-in, OpenAI-compatible REST API (and an Anthropic Messages-compatible surface) so applications can route across a large catalog of models by changing only the base URL.
finops:
- has_sources: true
  method: generated
  name: Martian Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: martian-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/martian-ai.png
layout: provider
modified: '2026-08-08'
name: Martian
nav: Providers
network: true
overview: 'Martian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Chat Completions API, Messages API, and Models API. Tagged areas include Artificial Intelligence, LLM, Model Router, Gateways, and Cost Optimization.


  The Martian catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Martian''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, signup flow, and 21 more developer resources.'
plans:
- name: Martian Plans Pricing
  plan_count: 3
  slug: martian-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Martian Rate Limits
  slug: martian-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Martian — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: martian-ai-asyncapi-spectral-rules
score:
  band: developing
  composite: 43.8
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
    base: 45.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 30
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 29.5
    contract_quality: 60.0
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/martian-ai/martian-ai-2026-07-25T230258.png
security:
- kind: authentication
  name: Martian Authentication
  slug: martian-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Martian Domain Security
  slug: martian-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: martian-ai
tags:
- Artificial Intelligence
- LLM
- Model Router
- Gateways
- Cost Optimization
website: https://www.withmartian.com
---
