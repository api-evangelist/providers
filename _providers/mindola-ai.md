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
    cli: quarter
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.mindola.ai
  baseurl_source: declared
  description: 'Mindola API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mindola API
  slug: mindola-ai-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/mindola-ai/plans/mindola-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindola-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mindola-ai/rules/mindola-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mindola-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mindola-ai/json-ld/mindola-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mindola-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mindola-ai/vocabulary/mindola-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindola-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mindola-ai/data-model/mindola-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mindola-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mindola-ai/cli/mindola-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mindola-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/mindola-ai/conformance/mindola-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindola-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mindola-ai/llms/mindola-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindola-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mindola-ai/well-known/mindola-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindola-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindola-ai/hosts/mindola-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindola-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindola-ai/vendors/mindola-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindola-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindola.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindola.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mindola.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mindola.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://mindola.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mindola.ai/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/mindola-ai/security/mindola-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindola-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindola.ai/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://mindola.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mindola provides a digital twin platform that transforms an organization’s knowledge base into an interactive AI persona. Users can ask questions and receive answers in the company’s own voice, with responses grounded solely in the organization’s proprietary material. The service aims to enhance customer support, internal knowledge sharing, and brand engagement by delivering accurate, context‑aware information through a conversational interface.
image: https://mindola.ai/og-card.png
json_schemas:
- name: GetApiAccountApiKeysResponse
  property_count: 3
  slug: mindola-ai-get-api-account-api-keys-response
- name: GetApiV1LensesResponse
  property_count: 4
  slug: mindola-ai-get-api-v1-lenses-response
- name: PostApiAccountApiKeysResponse
  property_count: 3
  slug: mindola-ai-post-api-account-api-keys-response
- name: PostApiV1LensesRequest
  property_count: 3
  slug: mindola-ai-post-api-v1-lenses-request
- name: PostApiV1LensesResponse
  property_count: 4
  slug: mindola-ai-post-api-v1-lenses-response
- name: PostMcpLensRequest
  property_count: 3
  slug: mindola-ai-post-mcp-lens-request
jsonld:
- class_count: 7
  name: Mindola Ai Context
  property_count: 12
  slug: mindola-ai-context
layout: provider
modified: '2026-11-18'
name: Mindola
nav: Providers
network: true
overview: 'Mindola is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Digital Twin, Knowledge Base, Customer Service, and Conversational AI.


  The Mindola catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mindola''s developer surface includes CLI, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Mindola Plans Pricing
  plan_count: 3
  slug: mindola-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Mindola API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mindola-ai-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 17.9
      score: 12.2
      weight: 0.15
    base: 35.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mindola Domain Security
  slug: mindola-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mindola-ai
tags:
- Artificial Intelligence
- Digital Twin
- Knowledge Base
- Customer Service
- Conversational AI
- Company
website: https://mindola.ai/
---
