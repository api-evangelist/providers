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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Translation API providing AI‑powered translation management.
  name: Localhero Translation API
  slug: localhero-translation-api
- baseURL: https://api.localhero.ai
  baseurl_source: declared
  description: 'Localhero.ai API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Localhero.ai API
  slug: localhero-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/localhero-ai/plans/localhero-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localhero-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localhero-ai/rules/localhero-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/localhero-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/localhero-ai/json-ld/localhero-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/localhero-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/localhero-ai/vocabulary/localhero-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/localhero-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/localhero-ai/data-model/localhero-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localhero-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/localhero-ai/cli/localhero-ai-cli.yml
  title: ''
  type: CLI
  url: cli/localhero-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/localhero-ai/conformance/localhero-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localhero-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/localhero-ai/llms/localhero-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localhero-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/localhero-ai/well-known/localhero-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localhero-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/localhero-ai/hosts/localhero-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localhero-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/localhero-ai/vendors/localhero-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localhero-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/localhero-ai/packages/localhero-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/localhero-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/localhero-ai/packages/localhero-ai-packages.yml
  title: ''
  type: Packages
  url: packages/localhero-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://localhero.ai/status
- group: auth
  title: ''
  type: Security
  url: https://localhero.ai/security
- group: start
  title: ''
  type: Login
  url: https://localhero.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/localheroai
- group: auth
  href: https://artifacts.apis.io/localhero-ai/security/localhero-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/localhero-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/localhero-ai/security/localhero-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localhero-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localhero.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://localhero.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://localhero.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://localhero.ai/support
- group: company
  title: ''
  type: Blog
  url: https://localhero.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localhero.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localhero.ai/terms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/localheroai/agent-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://localhero.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://localhero.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host.
  evidence:
  - status: 404
    url: https://api.localhero.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Localhero.ai provides a lightweight translation management system (TMS) that integrates directly into pull requests. It uses on‑brand AI translations, allowing developers to review and tweak translations within the code review workflow. The platform supports multiple frameworks such as React, Vue, Django, and Ruby on Rails, and offers features like glossary management, brand voice configuration, and AI‑powered quality insights. Localhero.ai aims to simplify global shipping of software by automating translation updates directly in the development pipeline.
image: https://localhero.ai/assets/og-image-c21abd91.png
json_schemas:
- name: PostApiV1ProjectsProjectidSuggestRequest
  property_count: 3
  slug: localhero-ai-post-api-v1-projects-projectid-suggest-request
- name: PostApiV1ProjectsProjectidSuggestResponse
  property_count: 3
  slug: localhero-ai-post-api-v1-projects-projectid-suggest-response
jsonld:
- class_count: 2
  name: Localhero Ai Context
  property_count: 6
  slug: localhero-ai-context
layout: provider
modified: '2026-11-17'
name: Localhero.ai
nav: Providers
network: true
overview: 'Localhero.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Translation, Artificial Intelligence, Developer Tools, and Localization.


  The Localhero.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Localhero.ai''s developer surface includes CLI, documentation, pricing, support, engineering blog, and 24 more developer resources.'
plans:
- name: Localhero.ai Plans Pricing
  plan_count: 7
  slug: localhero-ai-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Localhero.ai API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: localhero-ai-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 40.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 25.0
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 43.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localhero-ai/localhero-ai-2026-12-08T225116.png
security:
- kind: domain-security
  name: Localhero.ai Domain Security
  slug: localhero-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Localhero.ai Vulnerability Disclosure
  slug: localhero-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: localhero-ai
tags:
- Company
- Translation
- Artificial Intelligence
- Developer Tools
- Localization
website: https://localhero.ai/
---
