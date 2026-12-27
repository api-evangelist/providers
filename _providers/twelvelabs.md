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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: TwelveLabs Agentic Access
  operation_count: 22
  slug: twelvelabs-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Generate text from video with Pegasus (analyze, gist, summarize).
  name: TwelveLabs Analyze API
  slug: twelvelabs-analyze-api
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Create multimodal Marengo embeddings.
  name: TwelveLabs Embed API
  slug: twelvelabs-embed-api
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Create and manage video indexes.
  name: TwelveLabs Indexes API
  slug: twelvelabs-indexes-api
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Any-to-video semantic search powered by Marengo.
  name: TwelveLabs Search API
  slug: twelvelabs-search-api
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Upload and index video via asynchronous indexing tasks.
  name: TwelveLabs Tasks API
  slug: twelvelabs-tasks-api
- baseURL: https://api.twelvelabs.io/v1.3
  baseurl_source: declared
  description: Manage videos within an index.
  name: TwelveLabs Videos API
  slug: twelvelabs-videos-api
artifact_total: 21
asyncapis:
- description: 'AsyncAPI 2.6 description of TwelveLabs'' **analyze (text generation) streaming** surface. TwelveLabs does not publish a WebSocket API. The only asynchronous / event-style transport documented for text '
  name: TwelveLabs Analyze Streaming (HTTP + NDJSON)
  slug: twelvelabs-asyncapi
collections:
- collection_type: open
  name: TwelveLabs Analyze API
  slug: open-twelvelabs-analyze-api
- collection_type: open
  name: TwelveLabs Analyze Embed API
  slug: open-twelvelabs-embed-api
- collection_type: open
  name: TwelveLabs Analyze Indexes API
  slug: open-twelvelabs-indexes-api
- collection_type: open
  name: TwelveLabs Analyze Search API
  slug: open-twelvelabs-search-api
- collection_type: open
  name: TwelveLabs Analyze Tasks API
  slug: open-twelvelabs-tasks-api
- collection_type: open
  name: TwelveLabs Analyze Videos API
  slug: open-twelvelabs-videos-api
- collection_type: open
  name: TwelveLabs API
  slug: open-twelvelabs
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.twelvelabs.io/pricing
- group: agent
  href: https://artifacts.apis.io/twelvelabs/agentic-access/twelvelabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twelvelabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/twelvelabs/security/twelvelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twelvelabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/twelvelabs/authentication/twelvelabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twelvelabs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twelvelabs-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twelvelabs
- group: company
  title: ''
  type: Website
  url: https://www.twelvelabs.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twelvelabs.io
- group: commercial
  href: https://artifacts.apis.io/twelvelabs/plans/twelvelabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twelvelabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/twelvelabs/rate-limits/twelvelabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twelvelabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twelvelabs/finops/twelvelabs-finops.yml
  title: ''
  type: FinOps
  url: finops/twelvelabs-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/twelvelabs-io/twelve-labs-claude-code-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.twelvelabs.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://twelvelabs.io/.well-known/agent-skills/index.json
created: '2026-06-20'
description: TwelveLabs builds video-understanding foundation models (Marengo for search and embeddings, Pegasus for analyzing video and generating text). The TwelveLabs API lets developers upload and index video, run any-to-video semantic search, generate text from video (titles, topics, hashtags, summaries, chapters, highlights, and open-ended analysis), and create multimodal embeddings over a REST interface authenticated with an x-api-key header.
finops:
- has_sources: true
  method: generated
  name: TwelveLabs Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: twelvelabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twelvelabs.png
layout: provider
modified: '2026-06-20'
name: TwelveLabs
nav: Providers
network: true
overview: 'TwelveLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analyze API, Embed API, Indexes API, and 3 more. Tagged areas include Artificial Intelligence, Video Understanding, Multi-Modal, Search, and Embeddings.


  The TwelveLabs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TwelveLabs'' developer surface includes pricing, authentication, documentation, and 11 more developer resources.'
plans:
- name: TwelveLabs Plans Pricing
  plan_count: 13
  slug: twelvelabs-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 9
  name: TwelveLabs Rate Limits
  slug: twelvelabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: TwelveLabs — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: twelvelabs-asyncapi-spectral-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 17.9
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 11.4
    contract_quality: 54.0
    developer_ergonomics: 35.3
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twelvelabs/twelvelabs-2026-06-20T195846.png
security:
- kind: authentication
  name: TwelveLabs Authentication
  slug: twelvelabs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TwelveLabs Domain Security
  slug: twelvelabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twelvelabs
tags:
- Artificial Intelligence
- Video Understanding
- Multi-Modal
- Search
- Embeddings
- Real-Time
website: https://www.twelvelabs.io
---
