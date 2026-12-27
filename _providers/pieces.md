---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Pieces Agentic Access
  operation_count: 28
  slug: pieces-agentic-access
  summary_line: 28 operations · 13 acting
api_count: 1
apis:
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Application registration and sessions.
  name: Pieces Applications API
  slug: pieces-applications-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Saved snippets stored in the local Pieces OS database.
  name: Pieces Assets API
  slug: pieces-assets-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Copilot conversations and their messages.
  name: Pieces Conversations API
  slug: pieces-conversations-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Fragment representations that back each asset.
  name: Pieces Formats API
  slug: pieces-formats-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Local and cloud LLMs available to Pieces OS.
  name: Pieces Models API
  slug: pieces-models-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Pieces Copilot generative engine (question, relevance, stream).
  name: Pieces QGPT API
  slug: pieces-qgpt-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Local user context.
  name: Pieces User API
  slug: pieces-user-api
- baseURL: http://localhost:1000
  baseurl_source: declared
  description: Health and version of the local Pieces OS instance.
  name: Pieces Well Known API
  slug: pieces-well-known-api
artifact_total: 24
asyncapis:
- description: 'AsyncAPI 2.6 description of the Pieces Copilot **QGPT streaming** surface. Pieces runs **on-device**. Pieces OS is a local process that serves its API over the loopback interface at `http://localhost:'
  name: Pieces Copilot (QGPT) Streaming (On-Device WebSocket)
  slug: pieces-asyncapi
collections:
- collection_type: open
  name: Pieces OS Local Applications API
  slug: open-pieces-applications-api
- collection_type: open
  name: Pieces OS Local Applications Assets API
  slug: open-pieces-assets-api
- collection_type: open
  name: Pieces OS Local Applications Conversations API
  slug: open-pieces-conversations-api
- collection_type: open
  name: Pieces OS Local Applications Formats API
  slug: open-pieces-formats-api
- collection_type: open
  name: Pieces OS Local Applications Models API
  slug: open-pieces-models-api
- collection_type: open
  name: Pieces OS Local Applications QGPT API
  slug: open-pieces-qgpt-api
- collection_type: open
  name: Pieces OS Local Applications User API
  slug: open-pieces-user-api
- collection_type: open
  name: Pieces OS Local Applications Well Known API
  slug: open-pieces-well-known-api
- collection_type: open
  name: Pieces OS Local API
  slug: open-pieces
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://pieces.app/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://pieces.app/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/pieces/agentic-access/pieces-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pieces-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pieces/security/pieces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pieces-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pieces-app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpieces
- group: company
  title: ''
  type: Website
  url: https://pieces.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pieces.app
- group: commercial
  href: https://artifacts.apis.io/pieces/plans/pieces-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pieces-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pieces/rate-limits/pieces-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pieces-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pieces/finops/pieces-finops.yml
  title: ''
  type: FinOps
  url: finops/pieces-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pieces.app/blog
created: '2026-06-20'
description: Pieces is an on-device AI developer assistant and long-term memory tool. Pieces OS runs locally on the developer's machine and exposes a documented local REST API at http://localhost:1000 covering saved snippets (assets), the Pieces Copilot (QGPT) question/stream endpoints, local and cloud models, formats, applications, conversations, and workspace context. The same on-device API powers official OpenAPI-generated SDKs for Python, TypeScript, Dart, Kotlin, and C#.
finops:
- has_sources: true
  method: generated
  name: Pieces Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: pieces-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pieces.png
layout: provider
modified: '2026-10-06'
name: Pieces
nav: Providers
network: true
overview: 'Pieces publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Applications API, Assets API, Conversations API, and 5 more. Tagged areas include Artificial Intelligence, Developer Tools, On-Device, Local API, and Long-Term Memory.


  The Pieces catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pieces'' developer surface includes pricing, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Pieces Plans Pricing
  plan_count: 2
  slug: pieces-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Pieces Rate Limits
  slug: pieces-rate-limits
rules:
- authorship: generated
  effective_rule_count: 28
  extends:
  - spectral:asyncapi
  name: Pieces — asyncapi rules
  rule_count: 1
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 1
  slug: pieces-asyncapi-spectral-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.8
    catalog_earned_first_party: 8.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 11.4
    contract_quality: 40.5
    developer_ergonomics: 19.8
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pieces/pieces-2026-06-20T191813.png
security:
- kind: domain-security
  name: Pieces Domain Security
  slug: pieces-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pieces
tags:
- Artificial Intelligence
- Developer Tools
- On-Device
- Local API
- Long-Term Memory
- Real-Time
website: https://pieces.app
---
