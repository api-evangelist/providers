---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Marketplace API provides public endpoints for searching listings and GPU models, and authenticated endpoints for renting GPUs and managing rentals.
  name: Marketplace API
  slug: marketplace-api
- description: GPU Cloud API allows programmatic deployment, management, and termination of cloud GPU instances.
  name: GPU Cloud API
  slug: gpu-cloud-api
- baseURL: https://relay.gpusmarket.com
  baseurl_source: declared
  description: 'GPUs Market API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GPUs Market API
  slug: gpusmarket-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/gpusmarket-com/capabilities/gpusmarket-com-capability-edges.yml
  title: GPUs Market Business Capability Map
  type: CapabilityMap
  url: capabilities/gpusmarket-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gpusmarket-com/rules/gpusmarket-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gpusmarket-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gpusmarket-com/json-ld/gpusmarket-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpusmarket-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpusmarket-com/vocabulary/gpusmarket-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpusmarket-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gpusmarket-com/data-model/gpusmarket-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpusmarket-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gpusmarket-com/conformance/gpusmarket-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpusmarket-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpusmarket-com/llms/gpusmarket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpusmarket-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gpusmarket-com/hosts/gpusmarket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpusmarket-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpusmarket.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gpusmarket.com/
- group: start
  title: ''
  type: Sandbox
  url: https://gpusmarket.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpusmarket.com/privacy
- group: start
  title: ''
  type: Login
  url: https://gpusmarket.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://gpusmarket.com/docs/quickstart/claude-code
- group: auth
  href: https://artifacts.apis.io/gpusmarket-com/security/gpusmarket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpusmarket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpusmarket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gpusmarket.com/docs
- group: company
  title: ''
  type: Blog
  url: https://gpusmarket.com/blog
created: '2026-11-10'
description: GPUs Market is a peer‑to‑peer marketplace that enables users to rent GPU compute for AI workloads such as image generation, voice synthesis, video processing and large language models. The platform aggregates real hardware hosts ranging from Apple Silicon Macs to high‑end NVIDIA RTX 4090/5090, H200 and B200 GPUs, offering pay‑per‑second pricing. It aims to make AI compute accessible by allowing creators to tap into a distributed network of GPUs on demand, with transparent pricing and a focus on performance and flexibility.
image: https://gpusmarket.com/img/gpusmarket-og.png
json_schemas:
- name: GetApiV1GpuPodsPodidResponse
  property_count: 1
  slug: gpusmarket-com-get-api-v1-gpu-pods-podid-response
- name: GetApiV1GpuTypesResponse
  property_count: 1
  slug: gpusmarket-com-get-api-v1-gpu-types-response
- name: GetApiV1MarketplaceSearchResponse
  property_count: 1
  slug: gpusmarket-com-get-api-v1-marketplace-search-response
- name: PostApiV1GpuDeployResponse
  property_count: 1
  slug: gpusmarket-com-post-api-v1-gpu-deploy-response
- name: PostApiV1OllamaRentalidResponse
  property_count: 1
  slug: gpusmarket-com-post-api-v1-ollama-rentalid-response
- name: PostDeployRequest
  property_count: 3
  slug: gpusmarket-com-post-deploy-request
jsonld:
- class_count: 13
  name: Gpusmarket Com Context
  property_count: 11
  slug: gpusmarket-com-context
layout: provider
modified: '2026-11-10'
name: GPUs Market
nav: Providers
network: true
overview: 'GPUs Market is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, GPU, Marketplace, and Compute.


  The GPUs Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GPUs Market''s developer surface includes sandbox, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GPUs Market API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: gpusmarket-com-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpusmarket-com/gpusmarket-com-2026-12-08T213036.png
security:
- kind: domain-security
  name: GPUs Market Domain Security
  slug: gpusmarket-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gpusmarket-com
tags:
- Company
- Artificial Intelligence
- GPU
- Marketplace
- Compute
website: https://gpusmarket.com/
---
