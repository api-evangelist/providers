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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: platform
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
    pagination_ratio: paginated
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
  score: 40.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: GraphQL API for Genlook virtual try‑on platform
  name: Genlook GraphQL API
  slug: genlook-graphql-api
- baseURL: https://api.genlook.app
  baseurl_source: declared
  description: 'Genlook tryon API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Genlook tryon API
  slug: tryon-api
- baseURL: https://api.genlook.app
  baseurl_source: declared
  description: 'Genlook virtual tryon API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Genlook virtual tryon API
  slug: virtual-tryon-api
artifact_total: 21
asyncapis:
- description: ''
  name: Genlook App Webhooks
  slug: genlook-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/genlook-app/plans/genlook-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genlook-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genlook-app/rules/genlook-app-rules.yml
  title: ''
  type: Spectral
  url: rules/genlook-app-rules.yml
- group: design
  href: https://artifacts.apis.io/genlook-app/json-ld/genlook-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genlook-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/genlook-app/vocabulary/genlook-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genlook-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genlook-app/asyncapi/genlook-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/genlook-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/genlook-app/data-model/genlook-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genlook-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/genlook-app/changelog/genlook-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/genlook-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/genlook-app/authentication/genlook-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genlook-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/genlook-app/conformance/genlook-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genlook-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genlook-app/llms/genlook-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genlook-app-llms.txt
- group: other
  href: https://artifacts.apis.io/genlook-app/a2a/genlook-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genlook-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/genlook-app/well-known/genlook-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genlook-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/genlook-app/hosts/genlook-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genlook-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/genlook-app/vendors/genlook-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genlook-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genlook.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genlook.app/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://genlook.app/press
- group: other
  title: ''
  type: Leadership
  url: https://genlook.app/authors/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genlookLabs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genlook.app/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://genlook.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://genlook.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://genlook.app/docs/tryon-api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genlook.app/
- group: auth
  href: https://artifacts.apis.io/genlook-app/security/genlook-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genlook-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genlook.app/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/genlooklabs/claude-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.genlook.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.genlook.app/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://demo.genlook.app/api/graphql
  - status: null
    url: https://demo.genlook.app/api/mcp
  - status: 401
    url: https://api.genlook.app/mcp
  - status: 200
    url: https://genlook.app/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Genlook provides AI-powered virtual try-on solutions for fashion e‑commerce platforms, enabling shoppers to upload a photo and instantly see how clothing items look on them. The service integrates with Shopify, WooCommerce and PrestaShop, offering a free plan and aiming to reduce returns and boost conversion rates for online retailers.
image: https://genlook.app/api/og/page?title=Genlook+-+AI-Powered+Virtual+Try-On+for+Fashion+Stores&description=AI+virtual+try-on+for+fashion+stores+on+Shopify%2C+WooCommerce+and+PrestaShop.+Shoppers+upload+a+photo+and+see+your+products+on+themselves+in+under+10+seconds.
json_schemas:
- name: DeleteShopperResponse
  property_count: 1
  slug: genlook-app-delete-shopper-response
- name: GetAvailabilityResponse
  property_count: 1
  slug: genlook-app-get-availability-response
- name: GetProductsResponse
  property_count: 14
  slug: genlook-app-get-products-response
- name: GetSettingsResponse
  property_count: 2
  slug: genlook-app-get-settings-response
- name: PostEventsRequest
  property_count: 2
  slug: genlook-app-post-events-request
- name: PostEventsResponse
  property_count: 1
  slug: genlook-app-post-events-response
- name: PostStorefrontV1EventsRequest
  property_count: 2
  slug: genlook-app-post-storefront-v1-events-request
- name: PostTryonV1BatchesRequest
  property_count: 1
  slug: genlook-app-post-tryon-v1-batches-request
- name: PostTryonV1ProductsRequest
  property_count: 4
  slug: genlook-app-post-tryon-v1-products-request
- name: PostTryonV1ProductsResponse
  property_count: 10
  slug: genlook-app-post-tryon-v1-products-response
- name: PostTryonV1TryOnRequest
  property_count: 2
  slug: genlook-app-post-tryon-v1-try-on-request
- name: PostTryonV1TryOnSyncRequest
  property_count: 2
  slug: genlook-app-post-tryon-v1-try-on-sync-request
jsonld:
- class_count: 20
  name: Genlook App Context
  property_count: 38
  slug: genlook-app-context
layout: provider
modified: '2026-11-09'
name: Genlook
nav: Providers
network: true
overview: 'Genlook is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including tryon API, virtual tryon API, and 1 more. Tagged areas include Artificial Intelligence, E-Commerce, Virtual Try-On, Fashion Tech, and Software-as-a-Service.


  The Genlook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Genlook''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Genlook Plans Pricing
  plan_count: 2
  slug: genlook-app-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Genlook API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: genlook-app-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 50.5
    discoverability: 82.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
screenshot: https://apis.io/screenshots/genlook-app/genlook-app-2026-12-08T211656.png
security:
- kind: authentication
  name: Genlook Authentication
  slug: genlook-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Genlook Domain Security
  slug: genlook-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genlook-app
tags:
- Artificial Intelligence
- E-Commerce
- Virtual Try-On
- Fashion Tech
- Software-as-a-Service
website: https://genlook.app/
---
