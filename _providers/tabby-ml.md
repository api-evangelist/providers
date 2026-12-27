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
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Tabby Agentic Access
  operation_count: 8
  slug: tabby-ml-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Code completion endpoint powering Tabby's IDE plugins.
  name: Tabby Completions API
  slug: tabby-ml-completions-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Client telemetry event logging.
  name: Tabby Events API
  slug: tabby-ml-events-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Server health and settings.
  name: Tabby Health API
  slug: tabby-ml-health-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Doc ingestion into the Answer Engine knowledge base.
  name: Tabby Ingestion API
  slug: tabby-ml-ingestion-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Model registry configured on the server.
  name: Tabby Models API
  slug: tabby-ml-models-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: OpenAI-compatible chat completions and inline chat / Answer Engine.
  name: Tabby Chat Completions API
  slug: tabby-ml-chat-completions-api
artifact_total: 20
collections:
- collection_type: open
  name: Tabby Server Chat API
  slug: open-tabby-ml-chat-api
- collection_type: open
  name: Tabby Server Chat Completions API
  slug: open-tabby-ml-completions-api
- collection_type: open
  name: Tabby Server Chat Events API
  slug: open-tabby-ml-events-api
- collection_type: open
  name: Tabby Server Chat Health API
  slug: open-tabby-ml-health-api
- collection_type: open
  name: Tabby Server Chat Ingestion API
  slug: open-tabby-ml-ingestion-api
- collection_type: open
  name: Tabby Server Chat Models API
  slug: open-tabby-ml-models-api
- collection_type: open
  name: Tabby Server API
  slug: open-tabby-ml
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tabbyml.com/pricing
- group: other
  href: https://artifacts.apis.io/tabby-ml/capabilities/tabby-ml-capability-edges.yml
  title: Tabby Business Capability Map
  type: CapabilityMap
  url: capabilities/tabby-ml-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tabby-ml/agentic-access/tabby-ml-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tabby-ml-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tabby-ml/security/tabby-ml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabby-ml-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tabby-ml/authentication/tabby-ml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tabby-ml-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TabbyML
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tabbyml
- group: company
  title: ''
  type: Website
  url: https://www.tabbyml.com
- group: docs
  title: ''
  type: Documentation
  url: https://tabby.tabbyml.com/docs/welcome/
- group: commercial
  href: https://artifacts.apis.io/tabby-ml/plans/tabby-ml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabby-ml-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tabby-ml/rate-limits/tabby-ml-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabby-ml-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tabby-ml/finops/tabby-ml-finops.yml
  title: ''
  type: FinOps
  url: finops/tabby-ml-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tabbyml.com/blog
created: '2026-07-11'
description: Tabby is an open-source, self-hosted AI coding assistant - a privacy-first alternative to GitHub Copilot from TabbyML (Apache-2.0). You run the Tabby server yourself (Docker, a consumer-grade GPU, or your own cloud); there is no shared multi-tenant API and no external calls to third parties. The server exposes an OpenAPI-documented REST surface (Swagger UI at /swagger-ui, spec at /api-docs/openapi.json) for code completion, OpenAI-compatible chat completions, an Answer Engine backed by a doc-ingestion knowledge base, health, model registry, and telemetry events. Because it is self-hosted, the base URL is your own instance (default http://localhost:8080). TabbyML also offers hosted Team and Enterprise plans.
finops:
- has_sources: true
  method: generated
  name: Tabby Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: tabby-ml-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tabby-ml.png
layout: provider
modified: '2026-07-11'
name: Tabby
nav: Providers
network: true
overview: 'Tabby publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Completions API, Events API, Health API, and 3 more. Tagged areas include AI Coding Assistant, Code Completion, Open Source, Developer Tools, and LLM.


  The Tabby catalog on APIs.io includes 1 Spectral governance ruleset.


  Tabby''s developer surface includes pricing, authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Tabby Plans Pricing
  plan_count: 7
  slug: tabby-ml-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Tabby Rate Limits
  slug: tabby-ml-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Tabby API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: tabby-ml-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 31.4
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tabby-ml/tabby-ml-2026-09-02T161703.png
security:
- kind: authentication
  name: Tabby Authentication
  slug: tabby-ml-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tabby Domain Security
  slug: tabby-ml-domain-security
  summary_line: TLSv1.3
slug: tabby-ml
tags:
- AI Coding Assistant
- Code Completion
- Open Source
- Developer Tools
- LLM
- Artificial Intelligence
- Self-Hosted
- Code Generation
- Copilot Alternative
website: https://www.tabbyml.com
---
