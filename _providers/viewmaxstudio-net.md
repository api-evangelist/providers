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
api_count: 2
apis:
- description: API for ViewMax Studio AI video generation platform
  name: ViewMax Studio API
  slug: viewmax-studio-api
- baseURL: https://viewmaxstudio.net
  baseurl_source: declared
  description: ViewMax Studio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: ViewMax Studio API
  slug: viewmaxstudio-net-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/viewmaxstudio-net/capabilities/viewmaxstudio-net-capability-edges.yml
  title: ViewMax Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/viewmaxstudio-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/viewmaxstudio-net/plans/viewmaxstudio-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viewmaxstudio-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viewmaxstudio-net/rules/viewmaxstudio-net-rules.yml
  title: ''
  type: Spectral
  url: rules/viewmaxstudio-net-rules.yml
- group: design
  href: https://artifacts.apis.io/viewmaxstudio-net/json-ld/viewmaxstudio-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viewmaxstudio-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/viewmaxstudio-net/vocabulary/viewmaxstudio-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viewmaxstudio-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viewmaxstudio-net/data-model/viewmaxstudio-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viewmaxstudio-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/viewmaxstudio-net/changelog/viewmaxstudio-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viewmaxstudio-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/viewmaxstudio-net/conformance/viewmaxstudio-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viewmaxstudio-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viewmaxstudio-net/llms/viewmaxstudio-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viewmaxstudio-net-llms.txt
- group: other
  href: https://artifacts.apis.io/viewmaxstudio-net/hosts/viewmaxstudio-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viewmaxstudio-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/viewmaxstudio-net/vendors/viewmaxstudio-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viewmaxstudio-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/viewmaxstudio-net/security/viewmaxstudio-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viewmaxstudio-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viewmaxstudio.net/
- group: docs
  title: ''
  type: Documentation
  url: https://viewmaxstudio.net/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://viewmaxstudio.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://viewmaxstudio.net/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viewmaxstudio.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viewmaxstudio.net/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://viewmaxstudio.net/roadmap
- group: operate
  title: ''
  type: Changelog
  url: https://viewmaxstudio.net/changelog
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.viewmaxstudio.net despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.viewmaxstudio.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: ViewMax Studio provides an AI-powered video generation platform that creates short-form videos, ads, and reels from a single text prompt. It automatically generates scripts, scenes, voiceovers, and captions, delivering ready-to-publish clips for YouTube Shorts, TikTok, Instagram Reels, and other social channels. The service offers various credit‑based pricing plans, supports multiple AI models, and includes commercial usage rights with paid subscriptions.
image: https://viewmaxstudio.net/og.png
json_schemas:
- name: GetApiV1CreditsResponse
  property_count: 1
  slug: viewmaxstudio-net-get-api-v1-credits-response
- name: GetApiV1ModelsResponse
  property_count: 2
  slug: viewmaxstudio-net-get-api-v1-models-response
- name: PostApiV1VideosRequest
  property_count: 2
  slug: viewmaxstudio-net-post-api-v1-videos-request
jsonld:
- class_count: 3
  name: Viewmaxstudio Net Context
  property_count: 5
  slug: viewmaxstudio-net-context
layout: provider
modified: '2026-11-28'
name: ViewMax Studio
nav: Providers
network: true
overview: 'ViewMax Studio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Short-form, and Ads.


  The ViewMax Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViewMax Studio''s developer surface includes changelog, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: ViewMax Studio Plans Pricing
  plan_count: 8
  slug: viewmaxstudio-net-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ViewMax Studio API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: viewmaxstudio-net-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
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
security:
- kind: domain-security
  name: ViewMax Studio Domain Security
  slug: viewmaxstudio-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viewmaxstudio-net
tags:
- Company
- Artificial Intelligence
- Video
- Short-form
- Ads
- Reels
website: https://viewmaxstudio.net/
---
