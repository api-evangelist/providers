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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://compute.x402layer.cc/pods/v1
  baseurl_source: declared
  description: Singularity Layer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Singularity Layer API
  slug: x402layer-cc-api
artifact_total: 12
asyncapis:
- description: ''
  name: X402Layer Cc Webhooks
  slug: x402layer-cc-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/x402layer-cc/plans/x402layer-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/x402layer-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/x402layer-cc/rules/x402layer-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/x402layer-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/x402layer-cc/json-ld/x402layer-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/x402layer-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/x402layer-cc/vocabulary/x402layer-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x402layer-cc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/x402layer-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/x402layer-cc/asyncapi/x402layer-cc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/x402layer-cc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/x402layer-cc/data-model/x402layer-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/x402layer-cc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/x402layer-cc/authentication/x402layer-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x402layer-cc-authentication.yml
- group: design
  href: https://artifacts.apis.io/x402layer-cc/conformance/x402layer-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x402layer-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x402layer-cc/llms/x402layer-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x402layer-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/x402layer-cc/a2a/x402layer-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/x402layer-cc-a2a.yml
- group: auth
  href: https://artifacts.apis.io/x402layer-cc/well-known/x402layer-cc-staking-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/x402layer-cc-staking-security.txt
- group: agent
  href: https://artifacts.apis.io/x402layer-cc/well-known/x402layer-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/x402layer-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/x402layer-cc/hosts/x402layer-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x402layer-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/x402layer-cc/vendors/x402layer-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x402layer-cc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singularitylayer.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singularitylayer.cc/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.singularitylayer.cc/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.singularitylayer.cc/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.x402layer.cc/user-guide/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.x402layer.cc/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.x402layer.cc/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/x402layer-cc/security/x402layer-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x402layer-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://x402layer.cc/
coverage:
  checked: '2026-11-29'
  detail: Documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://docs.x402layer.cc/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Singularity Layer provides a decentralized AI compute and infrastructure platform that enables developers and creators to deploy always‑on AI agents, sell API endpoints, and run confidential inference on a multi‑chain network. The service includes a no‑code studio, marketplace, and payment rails that settle in USDC via the x402 protocol, targeting builders of autonomous agent‑driven applications.
image: https://www.singularitylayer.cc/og.png
json_schemas:
- name: GetPodsIdResponse
  property_count: 1
  slug: x402layer-cc-get-pods-id-response
- name: PatchPodsV1PodsIdRequest
  property_count: 9
  slug: x402layer-cc-patch-pods-v1-pods-id-request
- name: PatchPodsV1PodsIdResponse
  property_count: 7
  slug: x402layer-cc-patch-pods-v1-pods-id-response
- name: PostPodsV1PodsIdActionsRequest
  property_count: 1
  slug: x402layer-cc-post-pods-v1-pods-id-actions-request
- name: PostPodsV1PodsIdActionsResponse
  property_count: 5
  slug: x402layer-cc-post-pods-v1-pods-id-actions-response
jsonld:
- class_count: 5
  name: X402Layer Cc Context
  property_count: 15
  slug: x402layer-cc-context
layout: provider
modified: '2026-11-28'
name: Singularity Layer
nav: Providers
network: true
overview: 'Singularity Layer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Compute, Decentralized AI, Marketplace, Payments, and Cloud GPU.


  The Singularity Layer catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Singularity Layer''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: Singularity Layer Plans Pricing
  plan_count: 3
  slug: x402layer-cc-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Singularity Layer API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: x402layer-cc-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 19.5
      score: 22.2
      weight: 0.15
    base: 41.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 48.1
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Singularity Layer Authentication
  slug: x402layer-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Singularity Layer Domain Security
  slug: x402layer-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: x402layer-cc
tags:
- AI Compute
- Decentralized AI
- Marketplace
- Payments
- Cloud GPU
- No‑code Studio
website: https://x402layer.cc/
---
