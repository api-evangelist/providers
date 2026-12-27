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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 18.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.gpthuman.ai
  baseurl_source: declared
  description: 'GPTHuman AI API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GPTHuman AI API
  slug: gpthuman-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/gpthuman-ai/plans/gpthuman-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gpthuman-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gpthuman-ai/rules/gpthuman-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gpthuman-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gpthuman-ai/json-ld/gpthuman-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpthuman-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpthuman-ai/vocabulary/gpthuman-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpthuman-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gpthuman-ai/data-model/gpthuman-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpthuman-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/gpthuman-ai/conformance/gpthuman-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpthuman-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpthuman-ai/llms/gpthuman-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpthuman-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gpthuman-ai/a2a/gpthuman-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gpthuman-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/gpthuman-ai/hosts/gpthuman-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpthuman-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpthuman-ai/vendors/gpthuman-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpthuman-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpthuman.ai/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.gpthuman.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpthuman.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gpthuman.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.gpthuman.ai/login
- group: company
  title: ''
  type: Blog
  url: https://gpthuman.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gpthuman.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gpthuman.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gpthuman.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/gpthuman-ai/security/gpthuman-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpthuman-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpthuman.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gpthuman.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gpthuman.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.gpthuman.ai/mcp
  - status: 401
    url: https://api.gpthuman.ai/mcp
  - status: 200
    url: https://gpthuman.ai/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: GPTHuman provides an AI Humanizer platform that transforms AI‑generated text into natural, human‑like writing. It offers a suite of products—including an AI Humanizer, AI Detector, Paraphraser, and a developer API—for students, writers, and SEO professionals who need content that passes AI detection tools and meets language quality standards.
json_schemas:
- name: GetV1HumanizeResponse
  property_count: 16
  slug: gpthuman-ai-get-v1-humanize-response
- name: PostMcpRequest
  property_count: 4
  slug: gpthuman-ai-post-mcp-request
- name: PostV1HumanizeResponse
  property_count: 16
  slug: gpthuman-ai-post-v1-humanize-response
jsonld:
- class_count: 3
  name: Gpthuman Ai Context
  property_count: 19
  slug: gpthuman-ai-context
layout: provider
modified: '2026-11-10'
name: GPTHuman AI
nav: Providers
network: true
overview: 'GPTHuman AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Humanizer, AI Detector, Paraphraser, Developer API, and SEO.


  The GPTHuman AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GPTHuman AI''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: GPTHuman AI Plans Pricing
  plan_count: 4
  slug: gpthuman-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: GPTHuman AI API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: gpthuman-ai-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 41.2
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 36.6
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpthuman-ai/gpthuman-ai-2026-12-08T213029.png
security:
- kind: domain-security
  name: GPTHuman AI Domain Security
  slug: gpthuman-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gpthuman-ai
tags:
- AI Humanizer
- AI Detector
- Paraphraser
- Developer API
- SEO
website: https://gpthuman.ai/
---
