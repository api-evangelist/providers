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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: OpenAI‑compatible API endpoints at https://api.weio.ai/v1 as documented on the Weio API reference page.
  name: Weio API
  slug: weio-api
- baseURL: https://api.weio.ai
  baseurl_source: declared
  description: Weio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Weio API
  slug: weio-ai-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/weio-ai/capabilities/weio-ai-capability-edges.yml
  title: Weio Business Capability Map
  type: CapabilityMap
  url: capabilities/weio-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/weio-ai/plans/weio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weio-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weio-ai/rules/weio-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/weio-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/weio-ai/json-ld/weio-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weio-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/weio-ai/vocabulary/weio-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weio-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weio-ai/data-model/weio-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weio-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/weio-ai/changelog/weio-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/weio-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/weio-ai/conformance/weio-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weio-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weio-ai/llms/weio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weio-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/weio-ai/hosts/weio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weio-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/weio-ai/vendors/weio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weio-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/weio-ai/packages/weio-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/weio-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/weio-ai/packages/weio-ai-packages.yml
  title: ''
  type: Packages
  url: packages/weio-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://app.weio.ai/status
- group: auth
  title: ''
  type: Security
  url: https://weio.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.weio.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.weio.ai/changelog
- group: auth
  href: https://artifacts.apis.io/weio-ai/security/weio-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weio-ai/security/weio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weio.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://weio.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://weio.ai/api
- group: commercial
  title: ''
  type: Pricing
  url: https://weio.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weio.ai/privacy
coverage:
  checked: '2026-11-28'
  detail: API reference page is a JavaScript‑rendered site; no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.weio.ai/openapi.json
  - status: 404
    url: https://api.weio.ai/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Weio provides an AI-powered platform that enables developers to integrate conversational chat, request handling, and result generation via a simple OpenAI‑compatible /v1 API endpoint. Users can access a free browser‑based chat tier or choose paid plans starting at $5 per month for higher compute limits. The service offers model selection, team collaboration, and agent tools, all accessible through the Weio workspace and API. Documentation, pricing, and support are available on the website.
image: https://weio.ai/brand/og.png
json_schemas:
- name: GetV1AgentsResponse
  property_count: 1
  slug: weio-ai-get-v1-agents-response
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: weio-ai-post-v1-chat-completions-request
jsonld:
- class_count: 2
  name: Weio Ai Context
  property_count: 4
  slug: weio-ai-context
layout: provider
modified: '2026-11-28'
name: Weio
nav: Providers
network: true
overview: 'Weio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Chat and Compute Tiers.


  The Weio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weio''s developer surface includes changelog, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: Weio Plans Pricing
  plan_count: 8
  slug: weio-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Weio API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: weio-ai-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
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
    score: 25.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Weio Domain Security
  slug: weio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Weio Vulnerability Disclosure
  slug: weio-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: weio-ai
tags:
- AI Chat
- Compute Tiers
website: https://weio.ai/
---
