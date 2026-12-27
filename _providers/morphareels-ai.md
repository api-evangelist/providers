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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic API for Morpha video editor
  name: Morpha API
  slug: morpha-api
artifact_total: 10
common:
- group: operate
  title: ''
  type: Support
  url: https://morphareels.ai/support
- group: agent
  href: https://artifacts.apis.io/morphareels-ai/llms/morphareels-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morphareels-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/morphareels-ai/well-known/morphareels-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morphareels-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/morphareels-ai/hosts/morphareels-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morphareels-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/morphareels-ai/vendors/morphareels-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morphareels-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://morphareels.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://morphareels.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/morphareels-ai/security/morphareels-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morphareels-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morphareels.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://morphareels.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://morphareels.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://morphareels.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morphareels.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morphareels.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morphareels
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://morphareels.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Morpha is an AI-driven video editor for short-form social video, offering a programmatic API that lets developers generate, edit, and render Reels, TikToks, and Shorts. Users can ask Claude to create video content and then fine‑tune it in the browser, with free rendering. The platform provides multilingual support and integrates with popular tools, targeting creators and businesses seeking automated video production.
image: https://morphareels.ai/og-card.png
json_schemas:
- name: GetApiTrashResponse
  property_count: 7
  slug: morphareels-ai-get-api-trash-response
- name: PostApiToolNameRequest
  property_count: 2
  slug: morphareels-ai-post-api-tool-name-request
- name: PostApiToolRequest
  property_count: 3
  slug: morphareels-ai-post-api-tool-request
- name: PostApiUploadAssetProjectidRequest
  property_count: 2
  slug: morphareels-ai-post-api-upload-asset-projectid-request
- name: PostApiUploadAssetProjectidResponse
  property_count: 4
  slug: morphareels-ai-post-api-upload-asset-projectid-response
- name: PostApiUploadAssetRequest
  property_count: 1
  slug: morphareels-ai-post-api-upload-asset-request
jsonld:
- class_count: 8
  name: Morphareels Ai Context
  property_count: 16
  slug: morphareels-ai-context
layout: provider
modified: '2026-11-19'
name: Morpha
nav: Providers
network: true
overview: 'Morpha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Editor, Reels, and Company.


  The Morpha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Morpha''s developer surface includes support, getting-started guide, documentation, API reference, pricing, and 10 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Morpha API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: morphareels-ai-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 17.5
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
  name: Morpha Domain Security
  slug: morphareels-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: morphareels-ai
tags:
- Artificial Intelligence
- Video
- Editor
- Reels
- Company
website: https://morphareels.ai/
---
