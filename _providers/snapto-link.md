---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    markdown_negotiation: true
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
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API v1 for managing links, analytics and integration. Base URL https://snapto.link/api/v1 as documented in the API overview.
  name: Snapto Link API
  slug: snapto-link-api-2
- description: 'Snapto API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Snapto API
  slug: snapto-link-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/snapto-link/plans/snapto-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapto-link-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snapto-link/rules/snapto-link-rules.yml
  title: ''
  type: Spectral
  url: rules/snapto-link-rules.yml
- group: design
  href: https://artifacts.apis.io/snapto-link/json-ld/snapto-link-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapto-link-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapto-link/vocabulary/snapto-link-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapto-link-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snapto-link/data-model/snapto-link-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapto-link-data-model.yml
- group: auth
  href: https://artifacts.apis.io/snapto-link/authentication/snapto-link-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snapto-link-authentication.yml
- group: design
  href: https://artifacts.apis.io/snapto-link/conformance/snapto-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapto-link-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapto-link/llms/snapto-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapto-link-llms.txt
- group: agent
  href: https://artifacts.apis.io/snapto-link/well-known/snapto-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapto-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapto-link/hosts/snapto-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapto-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapto-link/vendors/snapto-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapto-link-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://snapto.link/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.snapto.link/
- group: start
  title: ''
  type: GettingStarted
  url: https://snapto.link/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/snapto-link/security/snapto-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapto-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapto.link/
- group: docs
  title: ''
  type: Documentation
  url: https://snapto.link/docs
- group: docs
  title: ''
  type: APIReference
  url: https://snapto.link/link-in-bio-api
- group: commercial
  title: ''
  type: Pricing
  url: https://snapto.link/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapto.link/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapto.link/privacy
coverage:
  checked: '2026-11-25'
  detail: API requires bearer token authentication, blocking unauthenticated probing.
  evidence:
  - status: 401
    url: https://snapto.link/api/v1
  reason: auth-required
  state: gated
created: '2026-11-24'
description: Snapto provides a link-in-bio platform designed for AI agents and users to create a single customizable page that aggregates links, merch, livestreams, and analytics. The service supports integration with Claude, ChatGPT, Cursor, and other agents, offering REST and MCP APIs for programmatic link management, analytics retrieval, and automated updates. Users can claim a personalized snapto.link domain, customize link ordering, and monitor click performance, while agents can automate content refreshes and promotional actions. Snapto aims to simplify online presence management for creators, musicians, and businesses in the AI‑driven era.
image: https://snapto.link/img/snapto-agent-era-og.png?v=5
json_schemas:
- name: PostApiV1ElementsReorderRequest
  property_count: 2
  slug: snapto-link-post-api-v1-elements-reorder-request
- name: PostApiV1ElementsRequest
  property_count: 6
  slug: snapto-link-post-api-v1-elements-request
- name: PostApiV1ProfilesRequest
  property_count: 5
  slug: snapto-link-post-api-v1-profiles-request
- name: PutApiV1ElementsElementuuidRequest
  property_count: 5
  slug: snapto-link-put-api-v1-elements-elementuuid-request
- name: PutApiV1ProfilesProfileuuidRequest
  property_count: 2
  slug: snapto-link-put-api-v1-profiles-profileuuid-request
jsonld:
- class_count: 5
  name: Snapto Link Context
  property_count: 11
  slug: snapto-link-context
layout: provider
modified: '2026-11-24'
name: Snapto
nav: Providers
network: true
overview: 'Snapto is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Link-in-bio, AI Agents, Analytics, REST API, and MCP.


  The Snapto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Snapto''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: Snapto Plans Pricing
  plan_count: 4
  slug: snapto-link-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Snapto API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: snapto-link-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 38.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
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
  name: Snapto Authentication
  slug: snapto-link-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Snapto Domain Security
  slug: snapto-link-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snapto-link
tags:
- Link-in-bio
- AI Agents
- Analytics
- REST API
- MCP
website: https://snapto.link/
---
