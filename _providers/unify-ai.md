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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Unify Agentic Access
  operation_count: 48
  slug: unify-ai-agentic-access
  summary_line: 48 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Send messages to and retrieve messages from assistants
  name: Unify Agent API
  slug: unify-ai-agent-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Create and manage AI assistants within your workspace
  name: Unify Assistants API
  slug: unify-ai-assistants-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Named sub-collections of logs within a project
  name: Unify Contexts API
  slug: unify-ai-contexts-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Structured logging — create, query, derive, and manage log entries
  name: Unify Logs API
  slug: unify-ai-logs-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Multi-user organization management
  name: Unify Organizations API
  slug: unify-ai-organizations-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Platform-level utilities including credits and user info
  name: Unify Platform API
  slug: unify-ai-platform-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Create and manage projects for organizing logs and contexts
  name: Unify Projects API
  slug: unify-ai-projects-api
- baseURL: https://api.unify.ai/v0
  baseurl_source: declared
  description: Collaboration spaces for grouping assistants
  name: Unify Spaces API
  slug: unify-ai-spaces-api
artifact_total: 38
collections:
- collection_type: postman
  name: Unify Universal Agent API
  slug: postman-unify-ai-agent-api
- collection_type: postman
  name: Unify Universal Agent Assistants API
  slug: postman-unify-ai-assistants-api
- collection_type: postman
  name: Unify Universal Agent Contexts API
  slug: postman-unify-ai-contexts-api
- collection_type: postman
  name: Unify Universal Agent Logs API
  slug: postman-unify-ai-logs-api
- collection_type: postman
  name: Unify Universal Agent Organizations API
  slug: postman-unify-ai-organizations-api
- collection_type: postman
  name: Unify Universal Agent Platform API
  slug: postman-unify-ai-platform-api
- collection_type: postman
  name: Unify Universal Agent Projects API
  slug: postman-unify-ai-projects-api
- collection_type: postman
  name: Unify Universal Agent Spaces API
  slug: postman-unify-ai-spaces-api
- collection_type: open
  name: Unify Universal Agent API
  slug: open-unify-ai-agent-api
- collection_type: open
  name: Unify Universal Agent Assistants API
  slug: open-unify-ai-assistants-api
- collection_type: open
  name: Unify Universal Agent Contexts API
  slug: open-unify-ai-contexts-api
- collection_type: open
  name: Unify Universal Agent Logs API
  slug: open-unify-ai-logs-api
- collection_type: open
  name: Unify Universal Agent Organizations API
  slug: open-unify-ai-organizations-api
- collection_type: open
  name: Unify Universal Agent Platform API
  slug: open-unify-ai-platform-api
- collection_type: open
  name: Unify Universal Agent Projects API
  slug: open-unify-ai-projects-api
- collection_type: open
  name: Unify Universal Agent Spaces API
  slug: open-unify-ai-spaces-api
common:
- group: other
  href: https://artifacts.apis.io/unify-ai/capabilities/unify-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/unify-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unify/overview
- group: agent
  href: https://artifacts.apis.io/unify-ai/agentic-access/unify-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unify-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unify-ai/security/unify-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unify-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unify-ai/security/unify-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unify-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unify-ai/security/unify-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unify-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unify-ai/authentication/unify-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unify-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://unify.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unify.ai
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/unifyai
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/letsunifyai
- group: company
  title: ''
  type: Blog
  url: https://unify.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://unify.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://statusgator.com/services/unify
- group: other
  title: ''
  type: X
  url: https://x.com/letsunifyai
- group: commercial
  href: https://artifacts.apis.io/unify-ai/plans/unify-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unify-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unify-ai/rate-limits/unify-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unify-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unify-ai/finops/unify-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/unify-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/unify-ai/vocabulary/unify-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unify-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unify-ai/json-ld/unify-ai-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/unify-ai-context.jsonld
created: '2026-06-12'
description: Unify is an LLM routing and model gateway platform that enables developers to access 100+ large language model providers through a single unified REST API and API key. The platform dynamically routes each prompt to the optimal model based on user-defined preferences across quality, speed, and cost dimensions, using live runtime benchmarks updated continuously across providers including OpenAI, Anthropic, Mistral, Together AI, Replicate, Groq, DeepSeek, and many more. Unify provides an observability dashboard for comparing model and provider performance, automatic fallback routing, and caching capabilities to reduce redundant API calls. Developers can benchmark models on their own prompts using standardized datasets and switch providers without rewriting application code using the unified model@provider endpoint syntax.
examples:
- key_count: 4
  name: Unify Create Log Example
  slug: unify-ai-create-log-example
- key_count: 4
  name: Unify Send Message Example
  slug: unify-ai-send-message-example
finops:
- has_sources: false
  method: generated
  name: Unify Finops
  primary_unit: ''
  service_category: ''
  slug: unify-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unify-ai.png
json_schemas:
- name: Unify Assistant
  property_count: 4
  slug: unify-ai-assistant
- name: Unify Log Entry
  property_count: 5
  slug: unify-ai-log
jsonld:
- class_count: 12
  name: Unify Ai Context
  property_count: 20
  slug: unify-ai-context
layout: provider
modified: '2026-06-12'
name: Unify
nav: Providers
network: true
overview: 'Unify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent API, Assistants API, Contexts API, and 5 more. Tagged areas include LLM, Artificial Intelligence, LLM Routing, Model Gateway, and AI Gateway.


  The Unify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unify''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Unify Plans Pricing
  plan_count: 3
  slug: unify-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Unify Rate Limits
  slug: unify-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: unify-ai-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.7
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 73.4
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/unify-ai/unify-ai-2026-06-20T200030.png
security:
- kind: authentication
  name: Unify Authentication
  slug: unify-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unify Domain Security
  slug: unify-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unify Vulnerability Disclosure
  slug: unify-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Unify Trust Center
  slug: unify-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: unify-ai
tags:
- LLM
- Artificial Intelligence
- LLM Routing
- Model Gateway
- AI Gateway
- OpenAI
- Anthropic
- Mistral
- Benchmarking
- Model Comparison
- AI Infrastructure
- Machine Learning
website: https://unify.ai
---
