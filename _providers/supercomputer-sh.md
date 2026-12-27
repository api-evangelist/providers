---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: half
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GPU compute API for AI agents, documented at the CLI reference page.
  name: Supercomputer API
  slug: supercomputer-api
- baseURL: https://api.supercomputer.sh
  baseurl_source: declared
  description: Supercomputer API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Supercomputer API
  slug: supercomputer-sh-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/supercomputer-sh/plans/supercomputer-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supercomputer-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supercomputer-sh/rules/supercomputer-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/supercomputer-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/supercomputer-sh/json-ld/supercomputer-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supercomputer-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/supercomputer-sh/vocabulary/supercomputer-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supercomputer-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supercomputer-sh/data-model/supercomputer-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supercomputer-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/supercomputer-sh/cli/supercomputer-sh-cli.yml
  title: ''
  type: CLI
  url: cli/supercomputer-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/supercomputer-sh/conformance/supercomputer-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supercomputer-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supercomputer-sh/llms/supercomputer-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supercomputer-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/supercomputer-sh/well-known/supercomputer-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supercomputer-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/supercomputer-sh/hosts/supercomputer-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supercomputer-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/supercomputer-sh/vendors/supercomputer-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supercomputer-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/supercomputer-sh/packages/supercomputer-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/supercomputer-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/supercomputer-sh/packages/supercomputer-sh-packages.yml
  title: ''
  type: Packages
  url: packages/supercomputer-sh-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://supercomputer.sh/security
- group: auth
  href: https://artifacts.apis.io/supercomputer-sh/security/supercomputer-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercomputer-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supercomputer.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://supercomputer.sh/docs
- group: docs
  title: ''
  type: APIReference
  url: https://supercomputer.sh/docs/api-reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://supercomputer.sh/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://supercomputer.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://supercomputer.sh/sign-up?redirect_url=%2Fdashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supercomputer.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supercomputer.sh/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found.
  evidence:
  - status: 200
    url: https://supercomputer.sh/docs/api-reference/cli
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Supercomputer provides on-demand GPU compute for AI agents via a simple MCP interface. Users can start GPU jobs from any AI assistant, selecting from a range of GPU models such as T4, A10G, L40S, and H100. The platform offers transparent pricing, a developer-friendly documentation site, and quick-start guides to integrate GPU acceleration into agent workflows without managing infrastructure.
image: https://supercomputer.sh/opengraph-image.jpg?opengraph-image.0wdyx5u31afl0.jpg
json_schemas:
- name: GetV1BillingBalanceResponse
  property_count: 8
  slug: supercomputer-sh-get-v1-billing-balance-response
- name: GetV1SessionsSidResponse
  property_count: 9
  slug: supercomputer-sh-get-v1-sessions-sid-response
- name: PostV1BillingCheckoutRequest
  property_count: 3
  slug: supercomputer-sh-post-v1-billing-checkout-request
- name: PostV1CopyGroupsRequest
  property_count: 12
  slug: supercomputer-sh-post-v1-copy-groups-request
- name: PutV1BillingAutorefillRequest
  property_count: 5
  slug: supercomputer-sh-put-v1-billing-autorefill-request
- name: PutV1BillingAutorefillResponse
  property_count: 8
  slug: supercomputer-sh-put-v1-billing-autorefill-response
jsonld:
- class_count: 50
  name: Supercomputer Sh Context
  property_count: 97
  slug: supercomputer-sh-context
layout: provider
modified: '2026-11-26'
name: Supercomputer
nav: Providers
network: true
overview: 'Supercomputer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GPU Compute, AI Agents, and Business inference.


  The Supercomputer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supercomputer''s developer surface includes CLI, documentation, API reference, getting-started guide, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Supercomputer Plans Pricing
  plan_count: 3
  slug: supercomputer-sh-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Supercomputer API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: supercomputer-sh-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 38.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 39.3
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
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supercomputer Domain Security
  slug: supercomputer-sh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: supercomputer-sh
tags:
- GPU Compute
- AI Agents
- Business inference
website: https://supercomputer.sh/
---
