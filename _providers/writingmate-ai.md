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
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Writingmate provides an OpenAI‑compatible API for chat, image and video generation, file handling and automation agents.
  name: Writingmate API
  slug: writingmate-api
- baseURL: https://writingmate.ai
  baseurl_source: declared
  description: Writingmate API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Writingmate API
  slug: writingmate-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/writingmate-ai/capabilities/writingmate-ai-capability-edges.yml
  title: Writingmate Business Capability Map
  type: CapabilityMap
  url: capabilities/writingmate-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/writingmate-ai/plans/writingmate-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writingmate-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/writingmate-ai/rules/writingmate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/writingmate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/writingmate-ai/json-ld/writingmate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/writingmate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/writingmate-ai/vocabulary/writingmate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/writingmate-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/writingmate-ai/data-model/writingmate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/writingmate-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/writingmate-ai/conformance/writingmate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/writingmate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/writingmate-ai/llms/writingmate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writingmate-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/writingmate-ai/well-known/writingmate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/writingmate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/writingmate-ai/hosts/writingmate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/writingmate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/writingmate-ai/vendors/writingmate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/writingmate-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://writingmate.ai/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://writingmate.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://writingmate.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/writingmate
- group: auth
  href: https://artifacts.apis.io/writingmate-ai/security/writingmate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writingmate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://writingmate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://writingmate.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://writingmate.ai/docs/chat-ai-models/openai-compatible-api
- group: start
  title: ''
  type: GettingStarted
  url: https://writingmate.ai/docs/getting-started/get-started-with-writingmate
- group: commercial
  title: ''
  type: Pricing
  url: https://writingmate.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://writingmate.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://writingmate.ai/docs/security-and-privacy/writingmate-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://writingmate.ai/docs/security-and-privacy/writingmate-privacy-policy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI or other machine‑readable contract discovered despite accessible documentation.
  evidence:
  - status: 404
    url: https://api.writingmate.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Writingmate is an all‑in‑one AI platform that unifies access to over 350 AI models and tools, offering chat, research, image and video generation, file handling, web search, and automation agents. It targets writers, developers, marketers, researchers and enterprises, providing transparent pricing, privacy‑focused data handling, and integrations with thousands of external services, all from a single web‑based workspace.
image: https://framerusercontent.com/images/o3jSWiFI4Xm7CF3jUPVswpKqiU.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: writingmate-ai-post-api-mcp-request
- name: PostApiOpenaiV1ChatCompletionsRequest
  property_count: 2
  slug: writingmate-ai-post-api-openai-v1-chat-completions-request
- name: PostApiOpenaiV1ImagesEditsRequest
  property_count: 4
  slug: writingmate-ai-post-api-openai-v1-images-edits-request
- name: PostApiOpenaiV1ImagesGenerationsRequest
  property_count: 3
  slug: writingmate-ai-post-api-openai-v1-images-generations-request
- name: PostApiOpenaiV1VideosRequest
  property_count: 4
  slug: writingmate-ai-post-api-openai-v1-videos-request
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: writingmate-ai-post-v1-chat-completions-request
jsonld:
- class_count: 15
  name: Writingmate Ai Context
  property_count: 12
  slug: writingmate-ai-context
layout: provider
modified: '2026-11-28'
name: Writingmate
nav: Providers
network: true
overview: 'Writingmate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Writing, Productivity, Software-as-a-Service, and Platform.


  The Writingmate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Writingmate''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Writingmate Plans Pricing
  plan_count: 3
  slug: writingmate-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Writingmate API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: writingmate-ai-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 37.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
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
  name: Writingmate Domain Security
  slug: writingmate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: writingmate-ai
tags:
- Artificial Intelligence
- Writing
- Productivity
- Software-as-a-Service
- Platform
website: https://writingmate.ai/
---
