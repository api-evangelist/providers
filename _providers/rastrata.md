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
api_count: 1
apis:
- baseURL: https://rastrata.com
  baseurl_source: declared
  description: Rastrata API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Rastrata API
  slug: rastrata-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/rastrata/plans/rastrata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rastrata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rastrata/rules/rastrata-rules.yml
  title: ''
  type: Spectral
  url: rules/rastrata-rules.yml
- group: design
  href: https://artifacts.apis.io/rastrata/json-ld/rastrata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rastrata-context.jsonld
- group: design
  href: https://artifacts.apis.io/rastrata/vocabulary/rastrata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rastrata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rastrata/data-model/rastrata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rastrata-data-model.yml
- group: build
  href: https://artifacts.apis.io/rastrata/cli/rastrata-cli.yml
  title: ''
  type: CLI
  url: cli/rastrata-cli.yml
- group: design
  href: https://artifacts.apis.io/rastrata/conformance/rastrata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rastrata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rastrata/llms/rastrata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rastrata-llms.txt
- group: agent
  href: https://artifacts.apis.io/rastrata/well-known/rastrata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rastrata-well-known.yml
- group: other
  href: https://artifacts.apis.io/rastrata/hosts/rastrata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rastrata-hosts.yml
- group: other
  href: https://artifacts.apis.io/rastrata/vendors/rastrata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rastrata-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://rastrata.com/help/quickstart
- group: auth
  href: https://artifacts.apis.io/rastrata/security/rastrata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rastrata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rastrata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rastrata.com/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://rastrata.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rastrata.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rastrata.com/privacy/
coverage:
  checked: '2026-12-05'
  detail: MCP endpoint https://app.rastrata.com/mcp returns 401 Unauthorized, blocking access to any contract.
  evidence:
  - status: 401
    url: https://app.rastrata.com/mcp
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Rastrata provides open-source small‑business accounting software that lets businesses manage their books, track expenses, and integrate with payment processors like Stripe. The platform offers a remote MCP (Managed Cloud Platform) endpoint for developers to build extensions and automate workflows. Documentation includes guides for self‑hosting, connecting banks, and using the Stripe integration, while the public API is described in llms.txt and OpenAPI specifications.
image: https://rastrata.com/og/home.png
json_schemas:
- name: GetLiveResponse
  property_count: 1
  slug: rastrata-get-live-response
- name: GetReadyResponse
  property_count: 1
  slug: rastrata-get-ready-response
jsonld:
- class_count: 2
  name: Rastrata Context
  property_count: 1
  slug: rastrata-context
layout: provider
modified: '2026-12-05'
name: Rastrata
nav: Providers
network: true
overview: 'Rastrata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Open Source, Small Business, and Integration.


  The Rastrata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rastrata''s developer surface includes CLI, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Rastrata Plans Pricing
  plan_count: 1
  slug: rastrata-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Rastrata API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: rastrata-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rastrata Domain Security
  slug: rastrata-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rastrata
tags:
- Company
- Accounting
- Open Source
- Small Business
- Integration
website: https://rastrata.com/
---
