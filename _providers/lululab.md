---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Lululab Agentic Access
  operation_count: 24
  slug: lululab-agentic-access
  summary_line: 24 operations · 9 acting
api_count: 1
apis:
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: The Billing API from Lululab, for billing.
  name: Lululab Billing API
  slug: lululab-billing-api
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: Submit an asynchronous workflow task and retrieve its result.
  name: Lululab Creative tasks API
  slug: lululab-creative-tasks-api
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: The Files and assets API from Lululab, for files and assets.
  name: Lululab Files and assets API
  slug: lululab-files-and-assets-api
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: Upload product photos and estimate credits.
  name: Lululab Getting started API
  slug: lululab-getting-started-api
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: The Language models API from Lululab, for language models.
  name: Lululab Language models API
  slug: lululab-language-models-api
- baseURL: https://customer.lululab.ai
  baseurl_source: declared
  description: The Models and references API from Lululab, for models and references.
  name: Lululab Models and references API
  slug: lululab-models-and-references-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/lululab/agentic-access/lululab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lululab-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lululab/rules/lululab-rules.yml
  title: ''
  type: Spectral
  url: rules/lululab-rules.yml
- group: design
  href: https://artifacts.apis.io/lululab/json-ld/lululab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lululab-context.jsonld
- group: design
  href: https://artifacts.apis.io/lululab/vocabulary/lululab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lululab-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lululab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lululab/data-model/lululab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lululab-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lululab/changelog/lululab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lululab-changelog.yml
- group: design
  href: https://artifacts.apis.io/lululab/conventions/lululab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lululab-conventions.yml
- group: design
  href: https://artifacts.apis.io/lululab/conventions/lululab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lululab-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lululab/authentication/lululab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lululab-authentication.yml
- group: design
  href: https://artifacts.apis.io/lululab/errors/lululab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lululab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lululab/conformance/lululab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lululab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lululab/llms/lululab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lululab-llms.txt
- group: other
  href: https://artifacts.apis.io/lululab/a2a/lululab-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lululab-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lululab/well-known/lululab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lululab-well-known.yml
- group: other
  href: https://artifacts.apis.io/lululab/hosts/lululab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lululab-hosts.yml
- group: other
  href: https://artifacts.apis.io/lululab/vendors/lululab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lululab-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lululab.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lululab.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lululab.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lululab.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.lululab.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lululab.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lululab.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lululab.ai/reference
- group: auth
  href: https://artifacts.apis.io/lululab/security/lululab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lululab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lululab.ai
created: '2026-12-15'
description: LuluLab provides an AI video ad remix engine for ecommerce and direct‑to‑consumer brands. Users upload a reference video and product assets to generate brand‑ready TikTok and Instagram ads, with features such as batch video creation, UGC‑style videos, and AI‑driven video translation and upscaling.
image: https://static.lululab.ai/site/lululab-wordmark-20261117.png
json_schemas:
- name: AssetRecordModel
  property_count: 19
  slug: lululab-asset-record-model
- name: ChatCompletionRequest
  property_count: 6
  slug: lululab-chat-completion-request
- name: ChatCompletion
  property_count: 8
  slug: lululab-chat-completion
- name: TaskRequest
  property_count: 0
  slug: lululab-task-request
- name: Task
  property_count: 13
  slug: lululab-task
- name: ViralHookModel
  property_count: 24
  slug: lululab-viral-hook-model
jsonld:
- class_count: 44
  name: Lululab Context
  property_count: 139
  slug: lululab-context
layout: provider
modified: '2026-12-15'
name: Lululab
nav: Providers
network: true
overview: 'Lululab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing API, Creative tasks API, Files and assets API, and 3 more. Tagged areas include AI Video, Ad Remix, E-Commerce, DTC Brands, and TikTok Ads.


  The Lululab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lululab''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lululab API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 8
  slug: lululab-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lululab Authentication
  slug: lululab-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lululab Domain Security
  slug: lululab-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: lululab-getting-started-workflow
  slug: lululab-getting-started-workflow
  url: https://artifacts.apis.io/lululab/skills/lululab-getting-started-workflow.md
- name: lululab-language-models-chat
  slug: lululab-language-models-chat
  url: https://artifacts.apis.io/lululab/skills/lululab-language-models-chat.md
- name: lululab-save-and-retrieve-asset
  slug: lululab-save-and-retrieve-asset
  url: https://artifacts.apis.io/lululab/skills/lululab-save-and-retrieve-asset.md
- name: lululab-submit-task
  slug: lululab-submit-task
  url: https://artifacts.apis.io/lululab/skills/lululab-submit-task.md
slug: lululab
tags:
- AI Video
- Ad Remix
- E-Commerce
- DTC Brands
- TikTok Ads
website: https://www.lululab.ai
---
