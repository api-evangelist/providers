---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Deuna API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Deuna API
  slug: deuna-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/deuna/capabilities/deuna-capability-edges.yml
  title: Deuna Business Capability Map
  type: CapabilityMap
  url: capabilities/deuna-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/deuna/rules/deuna-rules.yml
  title: ''
  type: Spectral
  url: rules/deuna-rules.yml
- group: design
  href: https://artifacts.apis.io/deuna/json-ld/deuna-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deuna-context.jsonld
- group: design
  href: https://artifacts.apis.io/deuna/vocabulary/deuna-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deuna-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deuna/data-model/deuna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deuna-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deuna/changelog/deuna-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deuna-changelog.yml
- group: design
  href: https://artifacts.apis.io/deuna/conventions/deuna-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deuna-conventions.yml
- group: design
  href: https://artifacts.apis.io/deuna/conventions/deuna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deuna-conventions.yml
- group: start
  href: https://artifacts.apis.io/deuna/sandbox/deuna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/deuna-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/deuna/authentication/deuna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deuna-authentication.yml
- group: design
  href: https://artifacts.apis.io/deuna/conformance/deuna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deuna-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deuna/llms/deuna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deuna-llms.txt
- group: agent
  href: https://artifacts.apis.io/deuna/well-known/deuna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deuna-well-known.yml
- group: other
  href: https://artifacts.apis.io/deuna/hosts/deuna-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deuna-hosts.yml
- group: other
  href: https://artifacts.apis.io/deuna/vendors/deuna-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deuna-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.deuna.com/hc/es
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deuna.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.deuna.com/media/deuna-origin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deuna.com/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/deuna/security/deuna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deuna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deuna.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deuna.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deuna.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.deuna.com/docs/deuna-usa-llc-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.deuna.com/docs/deuna-usa-llc-privacy-policy-us
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.deuna.com/api/mcp
  - status: 200
    url: https://www.deuna.com
  - status: 403
    url: https://equityzen.com/company/deuna
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Deuna provides an agentic operating system for commerce, offering a unified payments infrastructure, intelligence, and optimization tools. Their platform enables businesses to integrate checkout, subscriptions, tokenization, and advanced analytics, while supporting global connectivity and compliance. Deuna’s solutions aim to boost conversion rates, streamline reconciliation, and deliver actionable insights through AI-driven agents, helping merchants scale and innovate across markets.
image: https://cdn.prod.website-files.com/6a8c5235b238a3ee4fb01363/6af5e79ec756c1684a1c2e28_20261012_DEUNA_LinkedIn_logos_ok%20(2).png
json_schemas:
- name: GetMerchantsStoresPaymentsMethodsResponse
  property_count: 2
  slug: deuna-get-merchants-stores-payments-methods-response
- name: PatchSubscriptionsIdResponse
  property_count: 3
  slug: deuna-patch-subscriptions-id-response
- name: PostMerchantsCheckoutThemesRequest
  property_count: 2
  slug: deuna-post-merchants-checkout-themes-request
- name: PostSubscriptionsPlansResponse
  property_count: 3
  slug: deuna-post-subscriptions-plans-response
- name: PostSubscriptionsResponse
  property_count: 3
  slug: deuna-post-subscriptions-response
- name: PostUsersExternalAuthorizeResponse
  property_count: 2
  slug: deuna-post-users-external-authorize-response
jsonld:
- class_count: 22
  name: Deuna Context
  property_count: 7
  slug: deuna-context
layout: provider
modified: '2026-11-30'
name: Deuna
nav: Providers
network: true
overview: 'Deuna is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Payments Intelligence, Payment Optimization, Payment Infrastructure, and Subscription.


  The Deuna catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Deuna''s developer surface includes changelog, sandbox, authentication, support, getting-started guide, documentation, engineering blog, and 18 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Deuna API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: deuna-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 19.5
      score: 16.4
      weight: 0.15
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Deuna Authentication
  slug: deuna-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Deuna Domain Security
  slug: deuna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deuna
tags:
- Payments
- Payments Intelligence
- Payment Optimization
- Payment Infrastructure
- Subscription
- Marketplace Payments
website: https://www.deuna.com
---
