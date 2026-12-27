---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: StewAI provides a visual AI workflow builder with a developer SDK exposing REST endpoints for runs, storage, and recipes.
  name: StewAI SDK API
  slug: stewai-sdk-api
- baseURL: https://api.stewai.com
  baseurl_source: declared
  description: StewAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: StewAI API
  slug: stewai-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/stewai-com/rules/stewai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stewai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stewai-com/json-ld/stewai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stewai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stewai-com/vocabulary/stewai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stewai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stewai-com/data-model/stewai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stewai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/stewai-com/security/stewai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stewai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stewai-com/authentication/stewai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stewai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/stewai-com/conformance/stewai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stewai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stewai-com/llms/stewai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stewai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stewai-com/a2a/stewai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stewai-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/stewai-com/well-known/stewai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stewai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/stewai-com/well-known/stewai-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stewai-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/stewai-com/well-known/stewai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stewai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stewai-com/hosts/stewai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stewai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stewai-com/vendors/stewai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stewai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stewai-com/packages/stewai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stewai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stewai-com/packages/stewai-com-packages.yml
  title: ''
  type: Packages
  url: packages/stewai-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/stewai-com/security/stewai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stewai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stewai-com/security/stewai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stewai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stewai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stewai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://stewai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stewai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stewai.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://stewai.com/contact
created: '2026-11-26'
description: StewAI provides a visual AI workflow builder that enables agents like Claude, ChatGPT, and other large language models to execute complex, multi-step tasks through a marketplace of pre‑tested recipes. Users can browse, customize, and run recipes for market research, forecasting, consensus checks, and more, without needing an API key. The platform offers a plugin for popular AI assistants, a developer SDK, and a comprehensive documentation site covering quickstarts, core concepts, step types, and deployment options.
image: https://stewai.com/landing/og-card-plugin-first-20260922.png
json_schemas:
- name: PatchV1RecipesRecipeulidRequest
  property_count: 1
  slug: stewai-com-patch-v1-recipes-recipeulid-request
- name: PostV1RunsRequest
  property_count: 3
  slug: stewai-com-post-v1-runs-request
- name: PostV1RunsResponse
  property_count: 6
  slug: stewai-com-post-v1-runs-response
jsonld:
- class_count: 3
  name: Stewai Com Context
  property_count: 9
  slug: stewai-com-context
layout: provider
modified: '2026-11-26'
name: StewAI
nav: Providers
network: true
overview: 'StewAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Workflows, Marketplace, and Visual.


  The StewAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StewAI''s developer surface includes authentication, documentation, pricing, engineering blog, getting-started guide, support, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: StewAI API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: stewai-com-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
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
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: StewAI Authentication
  slug: stewai-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: StewAI Domain Security
  slug: stewai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StewAI Vulnerability Disclosure
  slug: stewai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stewai-com
tags:
- Artificial Intelligence
- Automation
- Workflows
- Marketplace
- Visual
website: https://stewai.com/
---
