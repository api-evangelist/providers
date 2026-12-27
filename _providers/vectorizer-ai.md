---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.vectorizer.ai/api/v1
  baseurl_source: declared
  description: Account status and API credit information.
  name: Vectorizer.AI Account API
  slug: vectorizer-ai-account-api
- baseURL: https://api.vectorizer.ai/api/v1
  baseurl_source: declared
  description: Vectorize images, download retained results, and delete retained images.
  name: Vectorizer.AI Vectorization API
  slug: vectorizer-ai-vectorization-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/vectorizer-ai/security/vectorizer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vectorizer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vectorizer.ai
created: '2026-08-28'
description: 'Vectorizer.AI converts raster bitmap images into vector artwork through a production HTTP API, returning SVG, PDF, EPS, DXF and PNG. The API is small and single-purpose: four operations covering vectorization, download of a previously vectorized result, deletion, and an account endpoint for checking subscription and credit state. Authentication is HTTP Basic, using an API Id as the username and an API Secret as the password. The company publishes its own APIs.json discovery document at vectorizer.ai/apis.json and a first-party OpenAPI 3.0.3 description at vectorizer.ai/api/openapi.json, alongside official SDKs, a cross-platform CLI, a public Postman workspace, and separately documented error codes and rate limits. The service is operated by Cedar Lake Ventures, Inc.'
image: https://d1j8j7mb8gx2ao.cloudfront.net/p/assets/images/open-graph_7edfc602c1a14fb37dcd46e3fa5503f1.png
layout: provider
modified: '2026-09-16'
name: Vectorizer.AI
nav: Providers
network: true
overview: 'Vectorizer.AI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Account API and Vectorization API. Tagged areas include image vectorization, raster to vector, Image Conversion, SVG, and PDF.


  The Vectorizer.AI catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Vectorizer.AI API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: vectorizer-ai-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 62.8
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 35.4
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vectorizer-ai/vectorizer-ai-2026-09-02T165542.png
security:
- kind: domain-security
  name: Vectorizer.AI Domain Security
  slug: vectorizer-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vectorizer-ai
tags:
- image vectorization
- raster to vector
- Image Conversion
- SVG
- PDF
- EPS
- DXF
website: https://vectorizer.ai
---
