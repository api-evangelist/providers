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
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Lecto Agentic Access
  operation_count: 5
  slug: lecto-ai-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: Lecto Translation API provides endpoints for text, JSON and HTML translation powered by LLMs.
  name: Lecto Translation API
  slug: lecto-translation-api
- baseURL: https://api.lecto.ai/
  baseurl_source: declared
  description: The Account API from Lecto, for account.
  name: Lecto Account API
  slug: lecto-ai-account-api
- baseURL: https://api.lecto.ai/
  baseurl_source: declared
  description: The JSON API from Lecto, for json.
  name: Lecto JSON API
  slug: lecto-ai-json-api
- baseURL: https://api.lecto.ai/
  baseurl_source: declared
  description: The Text API from Lecto, for text.
  name: Lecto Text API
  slug: lecto-ai-text-api
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/lecto-ai/json-ld/lecto-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lecto-ai-context.jsonld
- group: build
  href: https://artifacts.apis.io/lecto-ai/packages/lecto-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lecto-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lecto-ai/packages/lecto-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lecto-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/lecto-ai/agentic-access/lecto-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lecto-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lecto-ai/plans/lecto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lecto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lecto-ai/rules/lecto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lecto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lecto-ai/vocabulary/lecto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lecto-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lecto-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lecto-ai/data-model/lecto-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lecto-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lecto-ai/errors/lecto-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lecto-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lecto-ai/conformance/lecto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lecto-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/lecto-ai/hosts/lecto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lecto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lecto-ai/vendors/lecto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lecto-ai-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.lecto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lecto.ai/
- group: auth
  href: https://artifacts.apis.io/lecto-ai/authentication/lecto-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lecto-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lecto-ai/security/lecto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lecto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lecto.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://lecto.statuspage.io/
- group: other
  title: ''
  type: Marketplace
  url: https://rapidapi.com/lecto-lecto-default/api/lecto-translation/
created: '2026-12-15'
description: Lecto provides a fast, LLM‑powered translation API that supports text, JSON and HTML translation, offering per‑text notes, formality control and glossary integration. The service enables developers to add multilingual capabilities to applications with simple REST endpoints, handling a wide range of languages and delivering high‑quality, context‑aware translations powered by large language models. Lecto aims to simplify internationalization for software products, allowing seamless content adaptation across global markets.
json_schemas:
- name: account_info
  property_count: 6
  slug: lecto-ai-account-info
- name: json_post_request
  property_count: 4
  slug: lecto-ai-json-post-request
- name: json_response
  property_count: 4
  slug: lecto-ai-json-response
- name: supported_languages
  property_count: 1
  slug: lecto-ai-supported-languages
- name: text_detect_request
  property_count: 1
  slug: lecto-ai-text-detect-request
- name: text_detect_response
  property_count: 2
  slug: lecto-ai-text-detect-response
- name: text_post_request
  property_count: 3
  slug: lecto-ai-text-post-request
- name: text_response
  property_count: 3
  slug: lecto-ai-text-response
jsonld:
- class_count: 12
  name: Lecto Ai Context
  property_count: 23
  slug: lecto-ai-context
layout: provider
modified: '2026-12-15'
name: Lecto
nav: Providers
network: true
overview: 'Lecto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, JSON API, Text API, and 1 more. Tagged areas include Company, Translation, LLM, and Multilingual.


  The Lecto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lecto''s developer surface includes engineering blog, documentation, authentication, and 17 more developer resources.'
plans:
- name: Lecto Plans Pricing
  plan_count: 7
  slug: lecto-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lecto API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: lecto-ai-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 83.7
    developer_ergonomics: 32.0
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lecto Authentication
  slug: lecto-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lecto Domain Security
  slug: lecto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: translation
  slug: lecto-ai-translation
  url: https://artifacts.apis.io/lecto-ai/skills/lecto-ai-translation.md
slug: lecto-ai
tags:
- Company
- Translation
- LLM
- Multilingual
website: https://lecto.ai/
---
