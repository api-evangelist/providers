---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Varosity AI provides generative AI models via a multi‑model API as described in the documentation.
  name: Varosity AI API
  slug: varosity-ai-api-2
- baseURL: https://varosity.ai
  baseurl_source: declared
  description: Varosity AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Varosity AI API
  slug: varosity-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/varosity-ai/capabilities/varosity-ai-capability-edges.yml
  title: Varosity AI Business Capability Map
  type: CapabilityMap
  url: capabilities/varosity-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/varosity-ai/plans/varosity-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varosity-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/rules/varosity-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/varosity-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/json-ld/varosity-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/varosity-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/varosity-ai/vocabulary/varosity-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/varosity-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/data-model/varosity-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/varosity-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/varosity-ai/cli/varosity-ai-cli.yml
  title: ''
  type: CLI
  url: cli/varosity-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/conventions/varosity-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/varosity-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/conventions/varosity-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/varosity-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/varosity-ai/conformance/varosity-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varosity-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/varosity-ai/llms/varosity-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varosity-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/varosity-ai/well-known/varosity-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/varosity-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/varosity-ai/hosts/varosity-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varosity-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/varosity-ai/vendors/varosity-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/varosity-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://varosity.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://varosity.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://varosity.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://varosity.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://varosity.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://varosity.ai/login
- group: company
  title: ''
  type: Blog
  url: https://varosity.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://varosity.ai/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://varosity.ai/docs
- group: auth
  href: https://artifacts.apis.io/varosity-ai/security/varosity-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varosity-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varosity.ai/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are JavaScript‑rendered single‑page apps, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://varosity.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Varosity AI provides a multi‑model generative AI service offering video, image, audio and voice generation through a single MCP‑compatible API. It supports over 70 models across categories such as text‑to‑image, text‑to‑video, speech synthesis and music creation, with transparent list‑price credits and no markup. Users can obtain an API key, set daily spending limits, and integrate the service via agents like Claude, Cursor, Grok Bot or custom MCP clients. Pricing starts at $12 per month for 1,500 credits, with higher tiers for larger workloads.
image: https://varosity.ai/opengraph-image
json_schemas:
- name: GetV1HeygenLibraryResponse
  property_count: 6
  slug: varosity-ai-get-v1-heygen-library-response
- name: GetV1JobsJobidResponse
  property_count: 7
  slug: varosity-ai-get-v1-jobs-jobid-response
- name: PostApiV1ImageGenerateRequest
  property_count: 5
  slug: varosity-ai-post-api-v1-image-generate-request
- name: PostMusicPollResponse
  property_count: 5
  slug: varosity-ai-post-music-poll-response
- name: PostV1VideoGenerateRequest
  property_count: 9
  slug: varosity-ai-post-v1-video-generate-request
- name: PostV1VideoGenerateResponse
  property_count: 8
  slug: varosity-ai-post-v1-video-generate-response
jsonld:
- class_count: 34
  name: Varosity Ai Context
  property_count: 31
  slug: varosity-ai-context
layout: provider
modified: '2026-11-27'
name: Varosity AI
nav: Providers
network: true
overview: 'Varosity AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Generative, Media, Video, and Image.


  The Varosity AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Varosity AI''s developer surface includes CLI, support, pricing, engineering blog, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Varosity AI Plans Pricing
  plan_count: 4
  slug: varosity-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Varosity AI API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: varosity-ai-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 37.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.13
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Varosity AI Domain Security
  slug: varosity-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: varosity-ai
tags:
- Artificial Intelligence
- Generative
- Media
- Video
- Image
- Audio
- Voice
website: https://varosity.ai/
---
