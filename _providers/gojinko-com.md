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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.gojinko.com
  baseurl_source: declared
  description: 'Jinko API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Jinko API
  slug: gojinko-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Gojinko Com Webhooks
  slug: gojinko-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/gojinko-com/plans/gojinko-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gojinko-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/rules/gojinko-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gojinko-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/json-ld/gojinko-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gojinko-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gojinko-com/vocabulary/gojinko-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gojinko-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/asyncapi/gojinko-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gojinko-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/data-model/gojinko-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gojinko-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/gojinko-com/cli/gojinko-com-cli.yml
  title: ''
  type: CLI
  url: cli/gojinko-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/gojinko-com/changelog/gojinko-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gojinko-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gojinko-com/authentication/gojinko-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gojinko-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gojinko-com/lifecycle/gojinko-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gojinko-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/lifecycle/gojinko-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gojinko-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gojinko-com/conformance/gojinko-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gojinko-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gojinko-com/llms/gojinko-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gojinko-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gojinko-com/a2a/gojinko-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gojinko-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gojinko-com/well-known/gojinko-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gojinko-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gojinko-com/hosts/gojinko-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gojinko-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gojinko-com/vendors/gojinko-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gojinko-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gojinko.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://auth.gojinko.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gojinko.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gojinko.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jinkoso
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gojinko.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://gojinko.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gojinko.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gojinko.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gojinko.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gojinko.com`
- group: auth
  href: https://artifacts.apis.io/gojinko-com/security/gojinko-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gojinko-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gojinko.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gojinko.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.gojinko.com/.well-known/skills/index.json
created: '2026-11-10'
description: Jinko provides a travel infrastructure platform for personal AI agents, offering real‑time global flight inventory, search, comparison and booking capabilities through a single MCP. The service integrates with various travel providers and supports developers building agent‑centric travel applications. It emphasizes privacy, scalability, and seamless API access for automated travel workflows.
json_schemas:
- name: PostV1CheckoutResponse
  property_count: 13
  slug: gojinko-com-post-v1-checkout-response
- name: PostV1HotelCancelRequest
  property_count: 6
  slug: gojinko-com-post-v1-hotel-cancel-request
- name: PostV1HotelCancelResponse
  property_count: 11
  slug: gojinko-com-post-v1-hotel-cancel-response
- name: PostV1HotelSearchResponse
  property_count: 12
  slug: gojinko-com-post-v1-hotel-search-response
- name: PostV1LowestFareRequest
  property_count: 30
  slug: gojinko-com-post-v1-lowest-fare-request
- name: PostV1TripResponse
  property_count: 12
  slug: gojinko-com-post-v1-trip-response
jsonld:
- class_count: 20
  name: Gojinko Com Context
  property_count: 78
  slug: gojinko-com-context
layout: provider
modified: '2026-11-10'
name: Jinko
nav: Providers
network: true
overview: 'Jinko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Agents, Infrastructure, and Flights.


  The Jinko catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Jinko''s developer surface includes CLI, changelog, authentication, signup flow, pricing, engineering blog, API reference, and 25 more developer resources.'
plans:
- name: Jinko Plans Pricing
  plan_count: 3
  slug: gojinko-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Jinko API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: gojinko-com-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 62.1
    discoverability: 80.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gojinko-com/gojinko-com-2026-12-08T212741.png
security:
- kind: authentication
  name: Jinko Authentication
  slug: gojinko-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jinko Domain Security
  slug: gojinko-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gojinko-com
tags:
- Travel
- Booking
- Agents
- Infrastructure
- Flights
- Hotels
- Car Rentals
website: https://gojinko.com/
---
