---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 35.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Rootstuff API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rootstuff API
  slug: rootstuff-io-api
artifact_total: 12
asyncapis:
- description: ''
  name: Rootstuff Io Webhooks
  slug: rootstuff-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/rootstuff-io/plans/rootstuff-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rootstuff-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rootstuff-io/rules/rootstuff-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rootstuff-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rootstuff-io/json-ld/rootstuff-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rootstuff-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rootstuff-io/vocabulary/rootstuff-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rootstuff-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rootstuff-io/asyncapi/rootstuff-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rootstuff-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rootstuff-io/data-model/rootstuff-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rootstuff-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rootstuff-io/changelog/rootstuff-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rootstuff-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/rootstuff-io/conformance/rootstuff-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rootstuff-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rootstuff-io/llms/rootstuff-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootstuff-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/rootstuff-io/well-known/rootstuff-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rootstuff-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rootstuff-io/hosts/rootstuff-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rootstuff-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/rootstuff-io/vendors/rootstuff-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rootstuff-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rootstuff.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rootstuff.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rootstuff
- group: company
  title: ''
  type: Blog
  url: https://rootstuff.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sentinel.rootstuff.io/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rootstuff.io/
- group: docs
  title: ''
  type: APIReference
  url: https://sentinel.rootstuff.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/rootstuff-io/security/rootstuff-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootstuff-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootstuff.io/
coverage:
  checked: '2026-11-23'
  detail: API spec URLs redirect to sentinel.rootstuff.io which serves only a JavaScript‑rendered dashboard with no machine‑readable OpenAPI/GraphQL contract.
  evidence:
  - status: 301
    url: https://api.rootstuff.io/openapi.json
  - status: 404
    url: https://sentinel.rootstuff.io/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Rootstuff is a web design and development studio based in West Chester, Pennsylvania. They specialize in custom WordPress websites, web applications, and long‑term maintenance for businesses and agencies. Their services include custom theme and plugin development, integration work, and engineering infrastructure to ensure fast, reliable, and maintainable web solutions. Rootstuff emphasizes invisible engineering that keeps sites running smoothly without frequent issues.
image: https://rootstuff.io/og-image.png
json_schemas:
- name: GetApiV1IncidentsResponse
  property_count: 7
  slug: rootstuff-io-get-api-v1-incidents-response
- name: GetApiWebhookEndpointsIdDeliveriesResponse
  property_count: 17
  slug: rootstuff-io-get-api-webhook-endpoints-id-deliveries-response
- name: GetApiWebhookEndpointsIdResponse
  property_count: 4
  slug: rootstuff-io-get-api-webhook-endpoints-id-response
- name: GetV1HealthResponse
  property_count: 5
  slug: rootstuff-io-get-v1-health-response
- name: PostApiV1AgentSignupRequest
  property_count: 5
  slug: rootstuff-io-post-api-v1-agent-signup-request
- name: PostHooksSentinelRequest
  property_count: 5
  slug: rootstuff-io-post-hooks-sentinel-request
jsonld:
- class_count: 20
  name: Rootstuff Io Context
  property_count: 38
  slug: rootstuff-io-context
layout: provider
modified: '2026-11-23'
name: Rootstuff
nav: Providers
network: true
overview: 'Rootstuff is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, WordPress, Custom Software, West Chester, and Agency.


  The Rootstuff catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rootstuff''s developer surface includes changelog, engineering blog, getting-started guide, documentation, API reference, and 16 more developer resources.'
plans:
- name: Rootstuff Plans Pricing
  plan_count: 4
  slug: rootstuff-io-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Rootstuff API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: rootstuff-io-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 33.2
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 35.9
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
- kind: domain-security
  name: Rootstuff Domain Security
  slug: rootstuff-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rootstuff-io
tags:
- Web Development
- WordPress
- Custom Software
- West Chester
- Agency
website: https://rootstuff.io/
---
