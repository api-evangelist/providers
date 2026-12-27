---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'InFlow API as documented publicly: 49 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: InFlow API
  slug: inflowpay-ai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/inflowpay-ai/capabilities/inflowpay-ai-capability-edges.yml
  title: InFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/inflowpay-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/inflowpay-ai/plans/inflowpay-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inflowpay-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inflowpay-ai/rules/inflowpay-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/inflowpay-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/inflowpay-ai/json-ld/inflowpay-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inflowpay-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/inflowpay-ai/vocabulary/inflowpay-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inflowpay-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inflowpay-ai/data-model/inflowpay-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inflowpay-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/inflowpay-ai/conformance/inflowpay-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inflowpay-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inflowpay-ai/llms/inflowpay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inflowpay-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/inflowpay-ai/well-known/inflowpay-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inflowpay-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/inflowpay-ai/hosts/inflowpay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inflowpay-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/inflowpay-ai/vendors/inflowpay-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inflowpay-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inflowpay.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inflowpay.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inflowpay.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.inflowpay.ai/news
- group: start
  title: ''
  type: Login
  url: https://app.inflowpay.ai/login/
- group: auth
  href: https://artifacts.apis.io/inflowpay-ai/security/inflowpay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inflowpay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inflowpay.ai/
coverage:
  checked: '2026-11-12'
  detail: Provider's documentation pages are HTML without a machine‑readable OpenAPI, AsyncAPI, GraphQL or other spec.
  evidence:
  - status: 404
    url: https://api.inflowpay.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: InFlow enables businesses to onboard and accept payments from AI agents autonomously. No forms to fill. No redirects. Zero friction. Unlock revenue from a new customer type with trusted identity, policy control, and seamless agent-initiated transactions.
image: https://cdn.prod.website-files.com/691cd864b6faec4718072f10/69303335388ec37302a2c6c8_a4133300056ada726a4baec4eb37d43f_Opengraph.png
json_schemas:
- name: GetV1ApprovalsApprovalidResponse
  property_count: 11
  slug: inflowpay-ai-get-v1-approvals-approvalid-response
- name: GetV1ApprovalsResponse
  property_count: 11
  slug: inflowpay-ai-get-v1-approvals-response
- name: GetV1Approvals123E4567E89B12D3A456426614174000ApproveRespons
  property_count: 11
  slug: inflowpay-ai-get-v1-approvals123-e4567-e89-b12-d3-a456426614174000-approve-respons
- name: GetV1Approvals123E4567E89B12D3A456426614174000DeclineRespons
  property_count: 11
  slug: inflowpay-ai-get-v1-approvals123-e4567-e89-b12-d3-a456426614174000-decline-respons
- name: PostV1ApprovalsApprovalidApproveResponse
  property_count: 11
  slug: inflowpay-ai-post-v1-approvals-approvalid-approve-response
- name: PostV1ApprovalsApprovalidDeclineResponse
  property_count: 11
  slug: inflowpay-ai-post-v1-approvals-approvalid-decline-response
jsonld:
- class_count: 8
  name: Inflowpay Ai Context
  property_count: 12
  slug: inflowpay-ai-context
layout: provider
modified: '2026-11-12'
name: InFlow
nav: Providers
network: true
overview: 'InFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Artificial Intelligence, Fintech, Commerce, and Automation.


  The InFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InFlow''s developer surface includes pricing and 17 more developer resources.'
plans:
- name: InFlow Plans Pricing
  plan_count: 2
  slug: inflowpay-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: InFlow API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: inflowpay-ai-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 26.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.37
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inflowpay-ai/inflowpay-ai-2026-12-08T220457.png
security:
- kind: domain-security
  name: InFlow Domain Security
  slug: inflowpay-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inflowpay-ai
tags:
- Payments
- Artificial Intelligence
- Fintech
- Commerce
- Automation
- Company
website: https://inflowpay.ai/
---
