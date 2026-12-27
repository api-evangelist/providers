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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Penlog provides an API for integrations, documented at the developer docs page. No machine‑readable contract was discovered despite probing common spec endpoints.
  name: Penlog API
  slug: penlog-api
- baseURL: https://mcp.penlog.app
  baseurl_source: declared
  description: 'Penlog API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Penlog API
  slug: penlog-app-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/penlog-app/plans/penlog-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/penlog-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/penlog-app/rules/penlog-app-rules.yml
  title: ''
  type: Spectral
  url: rules/penlog-app-rules.yml
- group: design
  href: https://artifacts.apis.io/penlog-app/json-ld/penlog-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/penlog-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/penlog-app/vocabulary/penlog-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penlog-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/penlog-app/data-model/penlog-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/penlog-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/penlog-app/authentication/penlog-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/penlog-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/penlog-app/conformance/penlog-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penlog-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penlog-app/llms/penlog-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penlog-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/penlog-app/well-known/penlog-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penlog-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/penlog-app/hosts/penlog-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penlog-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/penlog-app/vendors/penlog-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/penlog-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://penlog.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/penlog-app/security/penlog-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penlog-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penlog.app/
- group: docs
  title: ''
  type: Documentation
  url: https://penlog.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://penlog.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://penlog.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://penlog.app/terms
- group: operate
  title: ''
  type: Support
  url: https://penlog.app/support
- group: operate
  title: ''
  type: Changelog
  url: https://penlog.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://penlog.app/blog
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found after probing common spec URLs on the API host.
  evidence:
  - status: 0
    url: https://api.penlog.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Penlog is a handwritten daily journal app for iPad and Apple Pencil, allowing users to write notes by hand which are then searchable and can be integrated with Notion and AI assistants. Founded by Rick Thomas under RT Indianapolis Holdings LLC, the one‑person company launched on the App Store in June 2026. Penlog offers a free trial, premium features, and an API for integrations, emphasizing privacy and data ownership.
image: https://penlog.app/og-card.png
json_schemas:
- name: PostRequest
  property_count: 3
  slug: penlog-app-post-request
jsonld:
- class_count: 1
  name: Penlog App Context
  property_count: 3
  slug: penlog-app-context
layout: provider
modified: '2026-11-20'
name: Penlog
nav: Providers
network: true
overview: 'Penlog is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Journaling, and iOS.


  The Penlog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Penlog''s developer surface includes authentication, getting-started guide, documentation, pricing, support, changelog, engineering blog, and 14 more developer resources.'
plans:
- name: Penlog Plans Pricing
  plan_count: 2
  slug: penlog-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Penlog API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: penlog-app-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 51.2
    catalog_earned_first_party: 8.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
security:
- kind: authentication
  name: Penlog Authentication
  slug: penlog-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Penlog Domain Security
  slug: penlog-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: penlog-app
tags:
- Company
- Productivity
- Journaling
- iOS
website: https://penlog.app/
---
