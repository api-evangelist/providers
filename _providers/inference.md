---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible inference API for open-source, frontier, and custom language models — chat completions, batch/async inference, function calling, structured outputs, and vision — authenticated with a
  name: Inference.net API
  slug: inferencenet-api
artifact_total: 9
asyncapis:
- description: ''
  name: Inference Webhooks
  slug: inference-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/inference/security/inference-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inference-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inference.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.inference.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inference.net
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inference.net/api/api-quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inference.net/api/api-quickstart
- group: company
  title: ''
  type: Blog
  url: https://inference.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://inference.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://inference.net/register
- group: start
  title: ''
  type: Login
  url: https://inference.net/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inference.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inference.net/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/context-labs
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.inference.net
- group: auth
  href: https://artifacts.apis.io/inference/authentication/inference-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inference-authentication.yml
- group: operate
  href: https://artifacts.apis.io/inference/rate-limits/inference-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inference-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inference/plans/inference-plans.yml
  title: ''
  type: Plans
  url: plans/inference-plans.yml
- group: agent
  href: https://artifacts.apis.io/inference/mcp/inference-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inference-mcp.yml
- group: build
  href: https://artifacts.apis.io/inference/cli/inference-cli.yml
  title: ''
  type: CLI
  url: cli/inference-cli.yml
- group: build
  href: https://artifacts.apis.io/inference/packages/inference-packages.yml
  title: ''
  type: Packages
  url: packages/inference-packages.yml
- group: design
  href: https://artifacts.apis.io/inference/conventions/inference-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inference-conventions.yml
- group: design
  href: https://artifacts.apis.io/inference/lifecycle/inference-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inference-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inference/asyncapi/inference-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inference-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inference/conformance/inference-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inference-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inference/llms/inference-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inference-llms.txt
- group: commercial
  href: https://artifacts.apis.io/inference/terms/inference-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inference-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inference/privacy/inference-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inference-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inference/compliance/inference-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inference-compliance.yml
- group: other
  href: https://artifacts.apis.io/inference/eligibility/inference-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inference-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inference/ai-preferences/inference-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inference-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inference/data-license/inference-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inference-data-license.yml
created: '2026-07-17'
description: Inference (inference.net) is an AI infrastructure platform for AI-native teams. It offers an OpenAI-compatible inference API for open-source, frontier, and custom fine-tuned language models, alongside Catalyst — its observability, tracing, evaluation, training, and deployment platform. Developers call chat completions, batch/async inference, function calling, structured outputs, and vision endpoints at https://api.inference.net/v1 using a Bearer API key; route and monitor traffic through the Catalyst Gateway; fine-tune and deploy custom models; and optimize agents end to end with HALO. The platform ships a first-party CLI (inf), a hosted MCP server, and webhooks for asynchronous inference. Backed by Multicoin Capital.
finops:
- has_sources: true
  method: derived
  name: Inference Finops
  primary_unit: subscription
  service_category: ''
  slug: inference-finops
  template: false
image: https://inference.net/og/home.png
layout: provider
mcp_servers:
- description: 'The Inference MCP server lets compatible AI coding assistants query and operate Catalyst resources (projects, agents, models, datasets, rubrics, evals, training jobs, deployments, inferences, traces, '
  name: Inference MCP Server
  slug: inference
modified: '2026-07-19'
name: Inference
nav: Providers
network: true
overview: 'Inference is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Inference.


  The Inference catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Inference''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Inference Plans
  plan_count: 3
  slug: inference-plans
- name: Inference Price Estimates
  plan_count: 0
  slug: inference-price-estimates
random_paper: 23
rate_limits:
- limit_count: 4
  name: Inference Rate Limits
  slug: inference-rate-limits
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 54.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 90.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 55.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inference/inference-2026-07-25T222358.png
security:
- kind: authentication
  name: Inference Authentication
  slug: inference-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inference Domain Security
  slug: inference-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inference
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Inference
- Observability
- Model Training
- Model Deployment
- MCP
website: https://inference.net
---
