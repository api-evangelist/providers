---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for TRMNL platform providing plugin and integration capabilities.
  name: TRMNL API
  slug: trmnl-api
- baseURL: https://trmnl.com
  baseurl_source: declared
  description: TRMNL API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TRMNL API
  slug: trmnl-com-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/trmnl-com/rate-limits/trmnl-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trmnl-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trmnl-com/plans/trmnl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trmnl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trmnl-com/rules/trmnl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trmnl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trmnl-com/json-ld/trmnl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trmnl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trmnl-com/vocabulary/trmnl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trmnl-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trmnl-com/data-model/trmnl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trmnl-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/trmnl-com/cli/trmnl-com-cli.yml
  title: ''
  type: CLI
  url: cli/trmnl-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/trmnl-com/authentication/trmnl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trmnl-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trmnl-com/conformance/trmnl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trmnl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trmnl-com/llms/trmnl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trmnl-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trmnl-com/well-known/trmnl-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trmnl-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/trmnl-com/well-known/trmnl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trmnl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trmnl-com/hosts/trmnl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trmnl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trmnl-com/vendors/trmnl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trmnl-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trmnl.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.trmnl.com
- group: operate
  title: ''
  type: Roadmap
  url: https://trmnl.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trmnl.com/privacy
- group: start
  title: ''
  type: Login
  url: https://trmnl.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usetrmnl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trmnl.com/developers
- group: company
  title: ''
  type: Blog
  url: https://trmnl.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trmnl.com/go/partners/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trmnl.com/
- group: docs
  title: ''
  type: APIReference
  url: https://trmnl.com/api-docs
- group: auth
  href: https://artifacts.apis.io/trmnl-com/security/trmnl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trmnl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trmnl.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://shop.trmnl.com/api/graphql
  - status: null
    url: https://shop.trmnl.com/api/mcp
  - status: 401
    url: https://trmnl.com/mcp
  - status: 200
    url: https://trmnl.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: TRMNL (TRMNL Holdings LLC) builds ePaper dashboard devices that provide focused, glanceable information without distraction. Founded in 2023, the company offers a developer platform for creating plugins, integrations, and custom displays. Their mission is to enhance productivity while respecting user privacy, storing minimal data and encrypting credentials. The platform includes open-source firmware, a CLI, and extensive documentation for both hobbyists and enterprises.
image: https://trmnl.com/assets/og/default-ed847437.png
json_schemas:
- name: GetApiDevicesResponse
  property_count: 12
  slug: trmnl-com-get-api-devices-response
- name: GetApiDisplayCurrentResponse
  property_count: 4
  slug: trmnl-com-get-api-display-current-response
- name: GetRecipesJsonResponse
  property_count: 8
  slug: trmnl-com-get-recipes-json-response
- name: PostApiAsyncCallbacksAsdfqwerty1234Request
  property_count: 1
  slug: trmnl-com-post-api-async-callbacks-asdfqwerty1234-request
- name: PostOidcTokenRequest
  property_count: 6
  slug: trmnl-com-post-oidc-token-request
- name: PostOidcTokenResponse
  property_count: 7
  slug: trmnl-com-post-oidc-token-response
jsonld:
- class_count: 9
  name: Trmnl Com Context
  property_count: 39
  slug: trmnl-com-context
layout: provider
modified: '2026-11-27'
name: TRMNL
nav: Providers
network: true
overview: 'TRMNL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E Paper, Dashboards, and Open Source.


  The TRMNL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TRMNL''s developer surface includes CLI, authentication, support, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: TRMNL Plans Pricing
  plan_count: 12
  slug: trmnl-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: TRMNL Rate Limits
  slug: trmnl-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: TRMNL API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 2
  slug: trmnl-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 45.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.96
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 65.1
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 47.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TRMNL Authentication
  slug: trmnl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TRMNL Domain Security
  slug: trmnl-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trmnl-com
tags:
- E Paper
- Dashboards
- Open Source
website: https://trmnl.com/
---
