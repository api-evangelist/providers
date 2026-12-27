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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API documented at SyntheticBrew developer reference.
  name: SyntheticBrew API
  slug: syntheticbrew-api
- description: SyntheticBrew getting started API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SyntheticBrew getting started API
  slug: getting-started-api
- description: SyntheticBrew integration API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SyntheticBrew integration API
  slug: integration-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/syntheticbrew-ai/capabilities/syntheticbrew-ai-capability-edges.yml
  title: SyntheticBrew Business Capability Map
  type: CapabilityMap
  url: capabilities/syntheticbrew-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/syntheticbrew-ai/plans/syntheticbrew-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syntheticbrew-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/syntheticbrew-ai/rules/syntheticbrew-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/syntheticbrew-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/syntheticbrew-ai/json-ld/syntheticbrew-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/syntheticbrew-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/syntheticbrew-ai/vocabulary/syntheticbrew-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/syntheticbrew-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/syntheticbrew-ai/data-model/syntheticbrew-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/syntheticbrew-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/syntheticbrew-ai/authentication/syntheticbrew-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syntheticbrew-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/syntheticbrew-ai/conformance/syntheticbrew-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syntheticbrew-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/syntheticbrew-ai/llms/syntheticbrew-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntheticbrew-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/syntheticbrew-ai/well-known/syntheticbrew-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntheticbrew-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntheticbrew-ai/hosts/syntheticbrew-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syntheticbrew-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/syntheticbrew-ai/vendors/syntheticbrew-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syntheticbrew-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syntheticbrew-ai/security/syntheticbrew-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntheticbrew-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syntheticbrew.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://syntheticbrew.ai/docs/getting-started/api-reference/
- group: company
  title: ''
  type: Blog
  url: https://syntheticbrew.ai/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://syntheticbrew.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://syntheticbrew.ai/docs/getting-started/bootstrap/
- group: start
  title: ''
  type: SignUp
  url: https://syntheticbrew.ai/register
- group: commercial
  title: ''
  type: Pricing
  url: https://syntheticbrew.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syntheticbrew.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syntheticbrew.ai/privacy/
- group: auth
  title: ''
  type: Security
  url: https://syntheticbrew.ai/features/ai-agent-security/
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation page contains HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://syntheticbrew.ai/docs/getting-started/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SyntheticBrew provides AI‑powered brewing automation tools that let developers integrate intelligent recipe generation, batch monitoring, and flavor optimization into their applications. The platform offers a secure workspace, customizable agents, and extensive analytics, enabling businesses to streamline beverage production and innovate with machine‑learning‑driven insights.
image: https://syntheticbrew.ai/social-card.png
json_schemas:
- name: GetApiV1SessionsResponse
  property_count: 6
  slug: syntheticbrew-ai-get-api-v1-sessions-response
- name: GetApiV1TasksResponse
  property_count: 5
  slug: syntheticbrew-ai-get-api-v1-tasks-response
- name: PostApiV1ModelsNameVerifyRequest
  property_count: 2
  slug: syntheticbrew-ai-post-api-v1-models-name-verify-request
- name: PostApiV1OauthTokenRequest
  property_count: 4
  slug: syntheticbrew-ai-post-api-v1-oauth-token-request
- name: PostApiV1SchemasNameChatRequest
  property_count: 6
  slug: syntheticbrew-ai-post-api-v1-schemas-name-chat-request
- name: PostApiV1SchemasNameChatResponse
  property_count: 6
  slug: syntheticbrew-ai-post-api-v1-schemas-name-chat-response
- name: PostApiV1SessionsRequest
  property_count: 5
  slug: syntheticbrew-ai-post-api-v1-sessions-request
- name: PostApiV1SessionsResponse
  property_count: 7
  slug: syntheticbrew-ai-post-api-v1-sessions-response
- name: PostApiV1TasksRequest
  property_count: 9
  slug: syntheticbrew-ai-post-api-v1-tasks-request
- name: PostApiV1TasksResponse
  property_count: 2
  slug: syntheticbrew-ai-post-api-v1-tasks-response
- name: PostOauthTokenRequest
  property_count: 4
  slug: syntheticbrew-ai-post-oauth-token-request
- name: PutApiV1SessionsIdRequest
  property_count: 3
  slug: syntheticbrew-ai-put-api-v1-sessions-id-request
- name: PutApiV1SessionsIdResponse
  property_count: 5
  slug: syntheticbrew-ai-put-api-v1-sessions-id-response
jsonld:
- class_count: 23
  name: Syntheticbrew Ai Context
  property_count: 42
  slug: syntheticbrew-ai-context
layout: provider
modified: '2026-11-26'
name: SyntheticBrew
nav: Providers
network: true
overview: 'SyntheticBrew is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including getting started API, integration API, and 1 more. Tagged areas include Company, Artificial Intelligence, Automation, Brewing, and Platform.


  The SyntheticBrew catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SyntheticBrew''s developer surface includes authentication, API reference, engineering blog, documentation, getting-started guide, signup flow, pricing, and 16 more developer resources.'
plans:
- name: SyntheticBrew Plans Pricing
  plan_count: 4
  slug: syntheticbrew-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SyntheticBrew API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 3
  slug: syntheticbrew-ai-rules
scopes:
- name: SyntheticBrew Scopes
  scope_count: 3
  slug: syntheticbrew-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.8
    developer_ergonomics: 41.9
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 42.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SyntheticBrew Authentication
  slug: syntheticbrew-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SyntheticBrew Domain Security
  slug: syntheticbrew-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: syntheticbrew-cloud-auth
  slug: syntheticbrew-ai-cloud-auth
  url: https://artifacts.apis.io/syntheticbrew-ai/skills/syntheticbrew-ai-cloud-auth.md
slug: syntheticbrew-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Brewing
- Platform
- Software-as-a-Service
website: https://syntheticbrew.ai/
---
