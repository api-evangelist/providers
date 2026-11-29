---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Targon Agentic Access
  operation_count: 6
  slug: targon-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.targon.com/v1
  baseurl_source: declared
  description: OpenAI-compatible legacy text completions.
  name: Targon Completions API
  slug: targon-completions-api
- baseURL: https://api.targon.com/v1
  baseurl_source: declared
  description: Image generation from a text prompt.
  name: Targon Images API
  slug: targon-images-api
- baseURL: https://api.targon.com/v1
  baseurl_source: declared
  description: List models available on Targon.
  name: Targon Models API
  slug: targon-models-api
- baseURL: https://api.targon.com/v1
  baseurl_source: declared
  description: Query-based search/retrieval.
  name: Targon Search API
  slug: targon-search-api
- baseURL: https://api.targon.com/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions.
  name: Targon Chat Completions API
  slug: targon-chat-completions-api
artifact_total: 19
asyncapis:
- description: AsyncAPI 2.6 description of Targon's **chat completion streaming** surface. Targon is a decentralized AI inference platform operated as Bittensor Subnet 4 by Manifold Labs. It does not publish a WebSo
  name: Targon Chat Completions Streaming (HTTP + SSE)
  slug: targon-asyncapi
collections:
- collection_type: open
  name: Targon Chat API
  slug: open-targon-chat-api
- collection_type: open
  name: Targon Chat Completions API
  slug: open-targon-completions-api
- collection_type: open
  name: Targon Chat Images API
  slug: open-targon-images-api
- collection_type: open
  name: Targon Chat Models API
  slug: open-targon-models-api
- collection_type: open
  name: Targon Chat Search API
  slug: open-targon-search-api
- collection_type: open
  name: Targon API
  slug: open-targon
common:
- group: other
  href: https://artifacts.apis.io/targon/capabilities/targon-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/targon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/targon/agentic-access/targon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/targon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/targon/security/targon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/targon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/targon/authentication/targon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/targon-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manifold-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manifold-labs
- group: company
  title: ''
  type: Website
  url: https://targon.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.targon.com
- group: commercial
  href: https://artifacts.apis.io/targon/plans/targon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/targon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/targon/rate-limits/targon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/targon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/targon/finops/targon-finops.yml
  title: ''
  type: FinOps
  url: finops/targon-finops.yml
created: '2026-06-21'
description: Targon is a decentralized AI inference platform operated as Bittensor Subnet 4 by Manifold Labs. It serves popular open models through an OpenAI-compatible REST API at https://api.targon.com/v1, where a marketplace of miners runs the inference and validators verify responses, giving developers chat, completions, image, and search endpoints over confidential, decentralized compute.
finops:
- has_sources: true
  method: generated
  name: Targon Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: targon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/targon.png
layout: provider
modified: '2026-06-21'
name: Targon
nav: Providers
network: true
overview: 'Targon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Completions API, Images API, Models API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Inference, Decentralized, and Bittensor.


  The Targon catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Targon''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Targon Plans Pricing
  plan_count: 2
  slug: targon-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Targon Rate Limits
  slug: targon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Targon — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: targon-asyncapi-spectral-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 59.9
    developer_ergonomics: 28.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/targon/targon-2026-09-02T162642.png
security:
- kind: authentication
  name: Targon Authentication
  slug: targon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Targon Domain Security
  slug: targon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: targon
tags:
- Artificial Intelligence
- LLM
- Inference
- Decentralized
- Bittensor
website: https://targon.com
---
