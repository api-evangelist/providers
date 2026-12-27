---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    agentic_commerce: self
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ToolRouter REST API for discovering and calling AI tools.
  name: ToolRouter API
  slug: toolrouter-api
- baseURL: https://api.toolrouter.com
  baseurl_source: declared
  description: 'ToolRouter REST API for discovering and calling AI tools. Stable endpoints use the /v1 path; lifecycle policy: https://toolrouter.com/docs/api-lifecycle.'
  name: ToolRouter API API
  slug: toolrouter-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/toolrouter-com/rules/toolrouter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/toolrouter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/toolrouter-com/json-ld/toolrouter-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolrouter-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolrouter-com/vocabulary/toolrouter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolrouter-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolrouter-com/conformance/toolrouter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolrouter-com-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolrouter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolrouter.com/privacy
- group: commercial
  href: https://artifacts.apis.io/toolrouter-com/plans/toolrouter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toolrouter-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toolrouter-com/data-model/toolrouter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolrouter-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/toolrouter-com/cli/toolrouter-com-cli.yml
  title: ''
  type: CLI
  url: cli/toolrouter-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/toolrouter-com/authentication/toolrouter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toolrouter-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://toolrouter.com/docs/markdown/api-lifecycle
- group: design
  href: https://artifacts.apis.io/toolrouter-com/lifecycle/toolrouter-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toolrouter-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toolrouter-com/errors/toolrouter-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolrouter-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/toolrouter-com/llms/toolrouter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolrouter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/toolrouter-com/well-known/toolrouter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toolrouter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/toolrouter-com/hosts/toolrouter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolrouter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolrouter-com/vendors/toolrouter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolrouter-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://toolrouter.com/press
- group: start
  title: ''
  type: Login
  url: https://toolrouter.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://toolrouter.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://toolrouter.com/docs/markdown/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.toolrouter.com`
- group: auth
  href: https://artifacts.apis.io/toolrouter-com/security/toolrouter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolrouter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolrouter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://toolrouter.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://toolrouter.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://toolrouter.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://toolrouter.com/blog
created: '2026-11-26'
description: ToolRouter is an AI‑powered marketplace that connects large language models with a curated catalog of over 400 tools, enabling developers to integrate capabilities such as image generation, video creation, web search, data extraction, and more into their applications via a unified REST API. The platform offers pricing plans, documentation, and developer resources for building custom tool integrations and automating workflows.
image: https://toolrouter.com/opengraph-image?v=3
json_schemas:
- name: AssetMeta
  property_count: 7
  slug: toolrouter-com-asset-meta
- name: MachineTopUpResult
  property_count: 8
  slug: toolrouter-com-machine-top-up-result
- name: ProvisionResponse
  property_count: 6
  slug: toolrouter-com-provision-response
- name: RequirementsResponse
  property_count: 1
  slug: toolrouter-com-requirements-response
- name: ToolCallResult
  property_count: 7
  slug: toolrouter-com-tool-call-result
- name: Tool
  property_count: 7
  slug: toolrouter-com-tool
jsonld:
- class_count: 16
  name: Toolrouter Com Context
  property_count: 49
  slug: toolrouter-com-context
layout: provider
modified: '2026-11-26'
name: ToolRouter
nav: Providers
network: true
overview: 'ToolRouter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Marketplace, Tools, Integration, and Developers.


  The ToolRouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ToolRouter''s developer surface includes CLI, authentication, changelog, getting-started guide, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: ToolRouter Plans Pricing
  plan_count: 6
  slug: toolrouter-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ToolRouter API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 3
  slug: toolrouter-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 55.8
    discoverability: 85.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ToolRouter Authentication
  slug: toolrouter-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ToolRouter Domain Security
  slug: toolrouter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toolrouter-com
tags:
- Artificial Intelligence
- Marketplace
- Tools
- Integration
- Developers
website: https://toolrouter.com/
---
