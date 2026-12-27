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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    pagination_ratio: false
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Magicweave platform, documented at the developer reference.
  name: Magicweave API
  slug: magicweave-api
- baseURL: https://edge.oasis.magicweave.xyz
  baseurl_source: declared
  description: 'Magicweave API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Magicweave API
  slug: magicweave-xyz-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/magicweave-xyz/plans/magicweave-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicweave-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/magicweave-xyz/rules/magicweave-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/magicweave-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/magicweave-xyz/json-ld/magicweave-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magicweave-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/magicweave-xyz/vocabulary/magicweave-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magicweave-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/magicweave-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magicweave-xyz/data-model/magicweave-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magicweave-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/magicweave-xyz/authentication/magicweave-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magicweave-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/magicweave-xyz/conformance/magicweave-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magicweave-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magicweave-xyz/llms/magicweave-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicweave-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/magicweave-xyz/well-known/magicweave-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicweave-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicweave-xyz/hosts/magicweave-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicweave-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicweave-xyz/vendors/magicweave-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicweave-xyz-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.magicweave.xyz/press/
- group: start
  title: ''
  type: Login
  url: https://control.oasis.magicweave.xyz/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magicweave.xyz/reference/rooms/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magicweave.xyz/getting-started/
- group: auth
  href: https://artifacts.apis.io/magicweave-xyz/security/magicweave-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicweave-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicweave.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magicweave.xyz
- group: company
  title: ''
  type: Blog
  url: https://www.magicweave.xyz/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magicweave.xyz/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magicweave.xyz/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.magicweave.xyz/contact.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.magicweave.xyz/pricing.html
coverage:
  checked: '2026-11-17'
  detail: Documentation pages return HTML shells and no OpenAPI or other machine‑readable contract was found despite probing common spec URLs.
  evidence:
  - status: 403
    url: https://api.magicweave.xyz/openapi.json
  - status: 403
    url: https://docs.magicweave.xyz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Magicweave provides a backend platform for AI‑generated games, offering shared player identity, a universal MagicCoin economy, and ready‑to‑use services such as leaderboards, shops, wallets, and analytics. Developers can quickly launch games without building infrastructure, leveraging a single sign‑on, cross‑game currency, and customizable rules, all managed through a unified dashboard and API.
image: https://www.magicweave.xyz/assets/og/og-default.png
json_schemas:
- name: GetV1RoomsRoomStateKeyResponse
  property_count: 7
  slug: magicweave-xyz-get-v1-rooms-room-state-key-response
- name: PostV1AuthCodeRequest
  property_count: 3
  slug: magicweave-xyz-post-v1-auth-code-request
- name: PostV1AuthProvidersRequest
  property_count: 2
  slug: magicweave-xyz-post-v1-auth-providers-request
- name: PostV1AuthProvidersResponse
  property_count: 4
  slug: magicweave-xyz-post-v1-auth-providers-response
- name: PostV1AuthRefreshResponse
  property_count: 5
  slug: magicweave-xyz-post-v1-auth-refresh-response
- name: PutV1RoomsRoomStateKeyRequest
  property_count: 2
  slug: magicweave-xyz-put-v1-rooms-room-state-key-request
jsonld:
- class_count: 27
  name: Magicweave Xyz Context
  property_count: 38
  slug: magicweave-xyz-context
layout: provider
modified: '2026-11-17'
name: Magicweave
nav: Providers
network: true
overview: 'Magicweave is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Backend, Artificial Intelligence, Platform, and Economy.


  The Magicweave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Magicweave''s developer surface includes authentication, API reference, getting-started guide, documentation, engineering blog, support, pricing, and 17 more developer resources.'
plans:
- name: Magicweave Plans Pricing
  plan_count: 5
  slug: magicweave-xyz-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Magicweave API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: magicweave-xyz-rules
scopes:
- name: Magicweave Scopes
  scope_count: 0
  slug: magicweave-xyz-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 39.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.81
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 52.8
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicweave-xyz/magicweave-xyz-2026-12-08T225745.png
security:
- kind: authentication
  name: Magicweave Authentication
  slug: magicweave-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Magicweave Domain Security
  slug: magicweave-xyz-domain-security
  summary_line: TLSv1.3
slug: magicweave-xyz
tags:
- Gaming
- Backend
- Artificial Intelligence
- Platform
- Economy
website: https://magicweave.xyz/
---
