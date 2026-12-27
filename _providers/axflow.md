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
    auth_clarity: false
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
    operation_distinctiveness: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Chat API from Axflow — 1 operation(s) for chat.
  name: Axflow Chat API
  slug: axflow-chat-api
- description: The Openai API from Axflow — 1 operation(s) for openai.
  name: Axflow Openai API
  slug: axflow-openai-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/axflow/rules/axflow-rules.yml
  title: ''
  type: Spectral
  url: rules/axflow-rules.yml
- group: design
  href: https://artifacts.apis.io/axflow/json-ld/axflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/axflow/vocabulary/axflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/axflow/data-model/axflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/axflow/conformance/axflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axflow-conformance.yml
- group: other
  href: https://artifacts.apis.io/axflow/hosts/axflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/axflow/vendors/axflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/axflow/packages/axflow-packages.yml
  title: ''
  type: SDKs
  url: packages/axflow-packages.yml
- group: build
  href: https://artifacts.apis.io/axflow/packages/axflow-packages.yml
  title: ''
  type: Packages
  url: packages/axflow-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axflow
- group: auth
  href: https://artifacts.apis.io/axflow/security/axflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axflow.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://studio.axflow.dev
- group: docs
  title: ''
  type: Documentation
  url: https://studio.axflow.dev
- group: company
  title: ''
  type: Blog
  url: https://axflow.dev/blog/
- group: start
  title: ''
  type: SignUp
  url: https://studio.axflow.dev
coverage:
  checked: '2026-10-16'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.axflow.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Axflow provides AI tooling for the future, offering a platform that integrates large language models, agents, and AI-driven workflows. The service focuses on enabling developers and enterprises to build, deploy, and manage AI-powered applications with ease, featuring customizable pipelines, tool integrations, and collaborative features.
image: https://axflow.dev/OG.png
json_schemas:
- name: PostApiChatRequest
  property_count: 1
  slug: axflow-post-api-chat-request
- name: PostApiChatResponse
  property_count: 1
  slug: axflow-post-api-chat-response
- name: PostApiOpenaiChatRequest
  property_count: 1
  slug: axflow-post-api-openai-chat-request
- name: PostApiOpenaiChatResponse
  property_count: 1
  slug: axflow-post-api-openai-chat-response
jsonld:
- class_count: 4
  name: Axflow Context
  property_count: 3
  slug: axflow-context
layout: provider
modified: '2026-10-16'
name: Axflow
nav: Providers
network: true
overview: 'Axflow is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Chat API and Openai API. Tagged areas include Company, Artificial Intelligence, Tooling, Platform, and LLM.


  The Axflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axflow''s developer surface includes documentation, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Axflow API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: axflow-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 17.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axflow/axflow-2026-11-03T121439.png
security:
- kind: domain-security
  name: Axflow Domain Security
  slug: axflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axflow
tags:
- Company
- Artificial Intelligence
- Tooling
- Platform
- LLM
website: https://axflow.dev/
---
