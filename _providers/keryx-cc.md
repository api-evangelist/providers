---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Keryx provides an AI‑powered research platform with a remote MCP API for agents. No public OpenAPI or other machine‑readable contract was found despite rendered documentation pages.
  name: Keryx API
  slug: api
- description: 'Keryx API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Keryx API
  slug: keryx-cc-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/keryx-cc/plans/keryx-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keryx-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keryx-cc/rules/keryx-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/keryx-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/keryx-cc/json-ld/keryx-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keryx-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/keryx-cc/vocabulary/keryx-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keryx-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keryx-cc/data-model/keryx-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keryx-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/keryx-cc/conventions/keryx-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keryx-cc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/keryx-cc/authentication/keryx-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keryx-cc-authentication.yml
- group: design
  href: https://artifacts.apis.io/keryx-cc/conformance/keryx-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keryx-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keryx-cc/llms/keryx-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keryx-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/keryx-cc/hosts/keryx-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keryx-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/keryx-cc/vendors/keryx-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keryx-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keryx.cc/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://keryx.cc/status
- group: start
  title: ''
  type: SignUp
  url: https://keryx.cc/register
- group: start
  title: ''
  type: Sandbox
  url: https://keryx.cc/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keryx.cc/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keryx.cc/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://keryx.cc/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://keryx.cc/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/tang-vu/keryx/releases/download/v0.27.63/0xacee-voiceready-keryx-return-20261015.mp4
- group: docs
  title: ''
  type: APIReference
  url: https://keryx.cc/dev
- group: auth
  href: https://artifacts.apis.io/keryx-cc/security/keryx-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keryx-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keryx.cc/
created: '2026-11-13'
description: Keryx is an AI‑powered research platform that helps researchers, builders and writers obtain cited answers. It makes source material visible, tracks budget usage, and rewards creators for evidence. The service offers free trials, paid access for deeper sources, and integrates with the Arc blockchain for payments and verification. Keryx emphasizes transparency, open‑source components, and community‑driven development.
image: https://keryx.cc/opengraph-image?6c1cc206ed229dff
json_schemas:
- name: GetApiMeJobsResponse
  property_count: 6
  slug: keryx-cc-get-api-me-jobs-response
- name: GetApiMeRunAssignmentsResponse
  property_count: 6
  slug: keryx-cc-get-api-me-run-assignments-response
- name: PostApiAgentAskRequest
  property_count: 2
  slug: keryx-cc-post-api-agent-ask-request
- name: PostApiV1ChatCompletionsRequest
  property_count: 2
  slug: keryx-cc-post-api-v1-chat-completions-request
- name: PostApiV1ModelsRequest
  property_count: 3
  slug: keryx-cc-post-api-v1-models-request
jsonld:
- class_count: 5
  name: Keryx Cc Context
  property_count: 11
  slug: keryx-cc-context
layout: provider
modified: '2026-11-13'
name: Keryx
nav: Providers
network: true
overview: 'Keryx is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Platform, Open Source, and Blockchain.


  The Keryx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keryx''s developer surface includes authentication, signup flow, sandbox, pricing, getting-started guide, documentation, changelog, and 16 more developer resources.'
plans:
- name: Keryx Plans Pricing
  plan_count: 2
  slug: keryx-cc-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Keryx API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: keryx-cc-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keryx-cc/keryx-cc-2026-12-08T222718.png
security:
- kind: authentication
  name: Keryx Authentication
  slug: keryx-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keryx Domain Security
  slug: keryx-cc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: keryx-cc
tags:
- Artificial Intelligence
- Research
- Platform
- Open Source
- Blockchain
website: https://keryx.cc/
---
