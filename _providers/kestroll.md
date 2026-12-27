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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kestroll MCP provides AI video editing tools via a set of HTTP endpoints as documented in the MCP reference.
  name: Kestroll MCP
  slug: kestroll-mcp
- baseURL: https://api.kestroll.com
  baseurl_source: declared
  description: Kestroll API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Kestroll API
  slug: kestroll-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/kestroll/plans/kestroll-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kestroll-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kestroll/rules/kestroll-rules.yml
  title: ''
  type: Spectral
  url: rules/kestroll-rules.yml
- group: design
  href: https://artifacts.apis.io/kestroll/json-ld/kestroll-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kestroll-context.jsonld
- group: design
  href: https://artifacts.apis.io/kestroll/vocabulary/kestroll-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kestroll-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kestroll/data-model/kestroll-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kestroll-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kestroll/authentication/kestroll-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kestroll-authentication.yml
- group: design
  href: https://artifacts.apis.io/kestroll/conformance/kestroll-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kestroll-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kestroll/llms/kestroll-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kestroll-llms.txt
- group: agent
  href: https://artifacts.apis.io/kestroll/well-known/kestroll-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kestroll-well-known.yml
- group: other
  href: https://artifacts.apis.io/kestroll/hosts/kestroll-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kestroll-hosts.yml
- group: build
  href: https://artifacts.apis.io/kestroll/packages/kestroll-packages.yml
  title: ''
  type: SDKs
  url: packages/kestroll-packages.yml
- group: build
  href: https://artifacts.apis.io/kestroll/packages/kestroll-packages.yml
  title: ''
  type: Packages
  url: packages/kestroll-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kestroll.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kestroll.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kestroll.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.kestroll.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.kestroll.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.kestroll.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kestroll.com/docs/agent-quickstart
- group: auth
  href: https://artifacts.apis.io/kestroll/security/kestroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kestroll-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kestroll.com/
coverage:
  checked: '2026-12-18'
  detail: MCP documentation provides interactive UI but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.kestroll.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Kestroll is an AI‑powered video editing platform that transforms raw footage into polished, on‑demand video content. Users point the engine at any media they have captured, describe the desired outcome, and the service automatically assembles, trims, adds effects, and renders a finished video. The small team delivers capabilities that scale to the output of much larger production houses, targeting creators, marketers, and enterprises seeking fast, cost‑effective video generation.
image: https://www.kestroll.com/og-autopilot.png
json_schemas:
- name: PostAppMcpRequest
  property_count: 4
  slug: kestroll-post-app-mcp-request
- name: PostAuthMagicLinkRequest
  property_count: 1
  slug: kestroll-post-auth-magic-link-request
- name: PostOauthAccountsVerifyRequest
  property_count: 3
  slug: kestroll-post-oauth-accounts-verify-request
- name: PostOauthDeviceAuthorizationRequest
  property_count: 2
  slug: kestroll-post-oauth-device-authorization-request
- name: PostOauthRegisterRequest
  property_count: 1
  slug: kestroll-post-oauth-register-request
- name: PostOauthTokenRequest
  property_count: 3
  slug: kestroll-post-oauth-token-request
jsonld:
- class_count: 6
  name: Kestroll Context
  property_count: 12
  slug: kestroll-context
layout: provider
modified: '2026-12-18'
name: Kestroll
nav: Providers
network: true
overview: 'Kestroll is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Editing, Artificial Intelligence, and Motion Graphics.


  The Kestroll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kestroll''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Kestroll Plans Pricing
  plan_count: 5
  slug: kestroll-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Kestroll API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: kestroll-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 36.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.62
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
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 36.6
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kestroll Authentication
  slug: kestroll-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kestroll Domain Security
  slug: kestroll-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kestroll
tags:
- Video Editing
- Artificial Intelligence
- Motion Graphics
website: https://www.kestroll.com/
---
