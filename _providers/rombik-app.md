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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: rombik Agentic Access
  operation_count: 15
  slug: rombik-app-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Cli API from rombik — 2 operation(s) for cli.
  name: rombik Cli API
  slug: rombik-app-cli-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Me API from rombik — 1 operation(s) for me.
  name: rombik Me API
  slug: rombik-app-me-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Oauth API from rombik — 3 operation(s) for oauth.
  name: rombik OAuth API
  slug: rombik-app-oauth-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Openapi.json API from rombik — 1 operation(s) for openapi.json.
  name: rombik Openapi.json API
  slug: rombik-app-openapi-json-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Products API from rombik — 1 operation(s) for products.
  name: rombik Products API
  slug: rombik-app-products-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The R API from rombik — 2 operation(s) for r.
  name: rombik R API
  slug: rombik-app-r-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Render API from rombik — 2 operation(s) for render.
  name: rombik Render API
  slug: rombik-app-render-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Rombik Format.md API from rombik — 1 operation(s) for rombik format.md.
  name: rombik Rombik Format.md API
  slug: rombik-app-rombik-format-md-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Skill.md API from rombik — 1 operation(s) for skill.md.
  name: rombik Skill.md API
  slug: rombik-app-skill-md-api
- baseURL: https://rombik.app/api/v1
  baseurl_source: declared
  description: The Top Up API from rombik — 1 operation(s) for top up.
  name: rombik Top Up API
  slug: rombik-app-top-up-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/rombik-app/capabilities/rombik-app-capability-edges.yml
  title: rombik Business Capability Map
  type: CapabilityMap
  url: capabilities/rombik-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rombik-app/agentic-access/rombik-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rombik-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rombik-app/plans/rombik-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rombik-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rombik-app/rules/rombik-app-rules.yml
  title: ''
  type: Spectral
  url: rules/rombik-app-rules.yml
- group: design
  href: https://artifacts.apis.io/rombik-app/json-ld/rombik-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rombik-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/rombik-app/vocabulary/rombik-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rombik-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rombik-app/data-model/rombik-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rombik-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/rombik-app/cli/rombik-app-cli.yml
  title: ''
  type: CLI
  url: cli/rombik-app-cli.yml
- group: design
  href: https://artifacts.apis.io/rombik-app/errors/rombik-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rombik-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rombik-app/conformance/rombik-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rombik-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rombik-app/llms/rombik-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rombik-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/rombik-app/well-known/rombik-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rombik-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/rombik-app/hosts/rombik-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rombik-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/rombik-app/vendors/rombik-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rombik-app-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://rombik.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/rombik-app/scopes/rombik-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rombik-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rombik-app/authentication/rombik-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rombik-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rombik-app/security/rombik-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rombik-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rombik.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rombik.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://doc.rombik.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://doc.rombik.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rombik.app/privacy
created: '2026-11-23'
description: Rombik is a Ukrainian service that generates block diagrams and structograms from source code according to the DSTU 19.701-90 standard. Founded by Olexiy Odarchuk, it supports multiple programming languages (Python, JavaScript, C++, etc.) and offers free basic previews, with paid plans for advanced features. The platform provides an online editor, Telegram bot integration, and downloadable SVG/Word/Visio outputs, aiming to reduce manual diagramming effort for students and developers.
image: https://rombik.app/og-image.png
json_schemas:
- name: BatchRequest
  property_count: 8
  slug: rombik-app-batch-request
- name: BatchResponse
  property_count: 10
  slug: rombik-app-batch-response
- name: Me
  property_count: 10
  slug: rombik-app-me
- name: OAuthTokenRequest
  property_count: 6
  slug: rombik-app-oauth-token-request
- name: RenderRequest
  property_count: 14
  slug: rombik-app-render-request
- name: TopupResponse
  property_count: 10
  slug: rombik-app-topup-response
jsonld:
- class_count: 15
  name: Rombik App Context
  property_count: 92
  slug: rombik-app-context
layout: provider
modified: '2026-11-23'
name: rombik
nav: Providers
network: true
overview: 'rombik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cli API, Me API, OAuth API, and 7 more. Tagged areas include CLI and Telegram Bot.


  The rombik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rombik''s developer surface includes CLI, API reference, authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: rombik Plans Pricing
  plan_count: 9
  slug: rombik-app-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: rombik API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 1
  slug: rombik-app-rules
scopes:
- name: rombik Scopes
  scope_count: 4
  slug: rombik-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 68.3
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: rombik Authentication
  slug: rombik-app-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: rombik Domain Security
  slug: rombik-app-domain-security
  summary_line: TLSv1.3
slug: rombik-app
tags:
- CLI
- Telegram Bot
website: https://rombik.app/
---
