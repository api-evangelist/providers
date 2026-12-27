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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Vertov MCP (Machine Control Protocol) as documented in the MCP documentation.
  name: Vertov MCP API
  slug: vertov-mcp-api
- baseURL: https://vertov.app
  baseurl_source: declared
  description: Vertov API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Vertov API
  slug: vertov-app-api
artifact_total: 13
asyncapis:
- description: ''
  name: Vertov App Webhooks
  slug: vertov-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/vertov-app/plans/vertov-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vertov-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vertov-app/rules/vertov-app-rules.yml
  title: ''
  type: Spectral
  url: rules/vertov-app-rules.yml
- group: design
  href: https://artifacts.apis.io/vertov-app/json-ld/vertov-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertov-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertov-app/vocabulary/vertov-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertov-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vertov-app/asyncapi/vertov-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vertov-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vertov-app/data-model/vertov-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertov-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vertov-app/changelog/vertov-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vertov-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vertov-app/authentication/vertov-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertov-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/vertov-app/conformance/vertov-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertov-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vertov-app/llms/vertov-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertov-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/vertov-app/well-known/vertov-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertov-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vertov-app/well-known/vertov-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertov-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertov-app/hosts/vertov-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertov-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertov-app/vendors/vertov-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vertov-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertov.app/terms
- group: operate
  title: ''
  type: Support
  url: https://vertov.app/support
- group: auth
  title: ''
  type: Security
  url: https://vertov.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertov.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vertov.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://vertov.app/newsroom
- group: start
  title: ''
  type: Login
  url: https://vertov.app/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://vertov.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://vertov.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://vertov.app/docs/api
- group: auth
  href: https://artifacts.apis.io/vertov-app/security/vertov-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vertov-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vertov-app/security/vertov-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertov-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertov.app
- group: docs
  title: ''
  type: Documentation
  url: https://vertov.app/docs/mcp
coverage:
  checked: '2026-12-09'
  detail: Documentation is HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://vertov.app/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: Vertov provides a screen recording tool designed for teams that work with AI agents. It captures video of user interactions, generates transcripts with timestamps, and creates shareable links without requiring user accounts. The platform emphasizes AI‑enhanced editing, allowing agents to annotate, summarize, and search recordings. Vertov targets collaborative workflows, remote troubleshooting, and knowledge sharing in AI‑augmented environments, offering pricing based on stored video hours and a free tier for light usage.
image: https://vertov.app/landing/og-teams-en.png
json_schemas:
- name: GetApiV1VideosResponse
  property_count: 9
  slug: vertov-app-get-api-v1-videos-response
- name: PostApiV1VideosResponse
  property_count: 2
  slug: vertov-app-post-api-v1-videos-response
- name: PostHooksVertovRequest
  property_count: 3
  slug: vertov-app-post-hooks-vertov-request
- name: PostHooksVertovResponse
  property_count: 1
  slug: vertov-app-post-hooks-vertov-response
jsonld:
- class_count: 4
  name: Vertov App Context
  property_count: 6
  slug: vertov-app-context
layout: provider
modified: '2026-12-09'
name: Vertov
nav: Providers
network: true
overview: 'Vertov is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screen Recorder, Artificial Intelligence, Collaboration, and Video.


  The Vertov catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vertov''s developer surface includes changelog, authentication, support, pricing, engineering blog, API reference, documentation, and 21 more developer resources.'
plans:
- name: Vertov Plans Pricing
  plan_count: 4
  slug: vertov-app-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Vertov API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: vertov-app-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 41.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 31.0
  previous_composite: 43.3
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vertov Authentication
  slug: vertov-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vertov Domain Security
  slug: vertov-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vertov Vulnerability Disclosure
  slug: vertov-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vertov-app
tags:
- Company
- Screen Recorder
- Artificial Intelligence
- Collaboration
- Video
website: https://vertov.app
---
