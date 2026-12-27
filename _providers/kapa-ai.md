---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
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
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: kapa.ai Agentic Access
  operation_count: 20
  slug: kapa-ai-agentic-access
  summary_line: 20 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: Activity, coverage gaps, and top questions.
  name: kapa.ai Analytics API
  slug: kapa-ai-analytics-api
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: Ask questions and create threads.
  name: kapa.ai Chat API
  slug: kapa-ai-chat-api
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: Submit reactions on answers.
  name: kapa.ai Feedback API
  slug: kapa-ai-feedback-api
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: Projects, integrations, and sources.
  name: kapa.ai Projects API
  slug: kapa-ai-projects-api
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: Semantic retrieval and keyword search.
  name: kapa.ai Retrieval API
  slug: kapa-ai-retrieval-api
- baseURL: https://api.kapa.ai/query/v1
  baseurl_source: declared
  description: List, retrieve, and continue conversations.
  name: kapa.ai Threads API
  slug: kapa-ai-threads-api
artifact_total: 21
collections:
- collection_type: open
  name: kapa.ai Query Analytics API
  slug: open-kapa-ai-analytics-api
- collection_type: open
  name: kapa.ai Query Analytics Chat API
  slug: open-kapa-ai-chat-api
- collection_type: open
  name: kapa.ai Query Analytics Feedback API
  slug: open-kapa-ai-feedback-api
- collection_type: open
  name: kapa.ai Query Analytics Projects API
  slug: open-kapa-ai-projects-api
- collection_type: open
  name: kapa.ai Query Analytics Retrieval API
  slug: open-kapa-ai-retrieval-api
- collection_type: open
  name: kapa.ai Query Analytics Threads API
  slug: open-kapa-ai-threads-api
- collection_type: open
  name: kapa.ai Query API
  slug: open-kapa-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kapa.ai/pricing
- group: other
  href: https://artifacts.apis.io/kapa-ai/capabilities/kapa-ai-capability-edges.yml
  title: kapa.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/kapa-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kapa-ai/agentic-access/kapa-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kapa-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kapa-ai/security/kapa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapa-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kapa-ai/authentication/kapa-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kapa-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kapa-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kapa-ai
- group: company
  title: ''
  type: Website
  url: https://www.kapa.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kapa.ai
- group: commercial
  href: https://artifacts.apis.io/kapa-ai/plans/kapa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kapa-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kapa-ai/rate-limits/kapa-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kapa-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kapa-ai/finops/kapa-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/kapa-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kapa.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kapa-ai/kapa-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kapa-ai/kapa-plugin
created: '2026-06-20'
description: kapa.ai is an AI assistant and answer platform that turns technical documentation, GitHub content, forums, and developer products into a retrieval-augmented chat experience. The kapa.ai Query API lets teams ask questions, run threaded conversations with streaming answers, perform semantic retrieval and search, and pull analytics over projects and threads via a REST interface authenticated with an X-API-KEY header.
finops:
- has_sources: true
  method: generated
  name: kapa.ai Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: kapa-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kapa-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at kapa-docs.mcp.kapa.ai over HTTP.
  name: kapa.ai MCP Server
  slug: kapa-ai
modified: '2026-06-20'
name: kapa.ai
nav: Providers
network: true
overview: 'kapa.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Chat API, Feedback API, and 3 more. Tagged areas include Artificial Intelligence, Answer Engine, RAG, Documentation, and Developer Tools.


  The kapa.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  kapa.ai''s developer surface includes pricing, authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: kapa.ai Plans Pricing
  plan_count: 3
  slug: kapa-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: kapa.ai Rate Limits
  slug: kapa-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: kapa.ai API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: kapa-ai-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/kapa-ai/kapa-ai-2026-06-20T183921.png
security:
- kind: authentication
  name: kapa.ai Authentication
  slug: kapa-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: kapa.ai Domain Security
  slug: kapa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kapa-ai
tags:
- Artificial Intelligence
- Answer Engine
- RAG
- Documentation
- Developer Tools
website: https://www.kapa.ai
---
