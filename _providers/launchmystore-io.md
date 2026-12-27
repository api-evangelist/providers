---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.launchmystore.io
  baseurl_source: declared
  description: OAuth-scoped REST API for LaunchMyStore stores covering products, variants, collections, orders, refunds, fulfillments, customers, inventory, discounts, content, themes, metafields, webhooks, app bill
  name: LaunchMyStore Admin REST API
  slug: launchmystore-io-api
- description: Hosted remote Model Context Protocol server that lets AI assistants manage a LaunchMyStore store — products, orders, customers, discounts, content, themes, analytics and settings — over Streamable HTT
  name: LaunchMyStore MCP Server
  slug: launchmystore-io-mcp
artifact_total: 21
asyncapis:
- description: ''
  name: Launchmystore Io Webhooks
  slug: launchmystore-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/launchmystore-io/rate-limits/launchmystore-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchmystore-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchmystore-io/plans/launchmystore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchmystore-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/rules/launchmystore-io-rules.yml
  title: ''
  type: Spectral
  url: rules/launchmystore-io-rules.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/json-ld/launchmystore-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchmystore-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchmystore-io/vocabulary/launchmystore-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchmystore-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/launchmystore-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/asyncapi/launchmystore-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/launchmystore-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/data-model/launchmystore-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchmystore-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/launchmystore-io/cli/launchmystore-io-cli.yml
  title: ''
  type: CLI
  url: cli/launchmystore-io-cli.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/conventions/launchmystore-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/launchmystore-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/conventions/launchmystore-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/launchmystore-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/launchmystore-io/sandbox/launchmystore-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/launchmystore-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/launchmystore-io/authentication/launchmystore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchmystore-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/launchmystore-io/scopes/launchmystore-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/launchmystore-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.launchmystore.io/api-reference/overview
- group: design
  href: https://artifacts.apis.io/launchmystore-io/lifecycle/launchmystore-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchmystore-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/errors/launchmystore-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/launchmystore-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/launchmystore-io/conformance/launchmystore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchmystore-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/launchmystore-io/llms/launchmystore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchmystore-io-llms.txt
- group: other
  href: https://artifacts.apis.io/launchmystore-io/a2a/launchmystore-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/launchmystore-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/launchmystore-io/mcp/launchmystore-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/launchmystore-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/launchmystore-io/well-known/launchmystore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchmystore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchmystore-io/hosts/launchmystore-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchmystore-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/launchmystore-io/integrations/launchmystore-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/launchmystore-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/launchmystore-io/vendors/launchmystore-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchmystore-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/launchmystore-io/packages/launchmystore-io-packages.yml
  title: ''
  type: SDKs
  url: packages/launchmystore-io-packages.yml
- group: build
  href: https://artifacts.apis.io/launchmystore-io/packages/launchmystore-io-packages.yml
  title: ''
  type: Packages
  url: packages/launchmystore-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/launchmystore-io/security/launchmystore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchmystore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchmystore.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.launchmystore.io/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.launchmystore.io/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.launchmystore.io/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.launchmystore.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.launchmystore.io
- group: company
  title: ''
  type: Blog
  url: https://launchmystore.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchmystore
- group: commercial
  title: ''
  type: Pricing
  url: https://launchmystore.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.launchmystore.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.launchmystore.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchmystore.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchmystore.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://launchmystore.io/plugins
- group: other
  title: ''
  type: Subprocessors
  url: https://launchmystore.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://launchmystore.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://launchmystore.io/privacy-policy
created: '2026-12-25'
description: LaunchMyStore is an ecommerce platform from TradeFusion Technologies Pvt Ltd (India) for building and running online stores, with themes on its Liquid-compatible Aqua engine, payments, shipping, taxes, marketing and the Nova AI assistant. Developers build apps, extensions and WASM functions on a public app platform, call an OAuth-scoped REST Admin API under /api/v1 with webhooks, use the lms CLI, and connect AI assistants through a hosted remote MCP server with OAuth and a public onboarding server that creates stores from chat.
image: https://launchmystore.io/images/og/home.webp
json_schemas:
- name: GetApiV1Customers9B2F4C1E7D3A4E8BA1C52F6E8D9B0A14JsonRespons
  property_count: 1
  slug: launchmystore-io-get-api-v1-customers9-b2-f4-c1-e7-d3-a4-e8-ba1-c52-f6-e8-d9-b0-a14-json-respons
- name: GetApiV1DiscountsJsonResponse
  property_count: 5
  slug: launchmystore-io-get-api-v1-discounts-json-response
- name: GetApiV1ThemesThemeAbc123SettingsJsonResponse
  property_count: 8
  slug: launchmystore-io-get-api-v1-themes-theme-abc123-settings-json-response
- name: GetAppsBillingTransactionsResponse
  property_count: 5
  slug: launchmystore-io-get-apps-billing-transactions-response
- name: GetVariantsGetSingleVariantIdResponse
  property_count: 16
  slug: launchmystore-io-get-variants-get-single-variant-id-response
- name: PostWarehouseAddWarehouseRequest
  property_count: 13
  slug: launchmystore-io-post-warehouse-add-warehouse-request
jsonld:
- class_count: 120
  name: Launchmystore Io Context
  property_count: 151
  slug: launchmystore-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.launchmystore.io over streamable HTTP requiring OAuth; 139 tools listed.
  name: LaunchMyStore MCP Server
  slug: launchmystore
modified: '2026-12-25'
name: LaunchMyStore
nav: Providers
network: true
overview: 'LaunchMyStore is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Admin REST API, and 1 more. Tagged areas include Company, E-Commerce, Online Store, Commerce Platform, and Webhook.


  The LaunchMyStore catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LaunchMyStore''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: LaunchMyStore Plans Pricing
  plan_count: 3
  slug: launchmystore-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: LaunchMyStore Rate Limits
  slug: launchmystore-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: LaunchMyStore API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 6
  slug: launchmystore-io-rules
scopes:
- name: LaunchMyStore Scopes
  scope_count: 39
  slug: launchmystore-io-scopes
  summary_line: 39 scopes
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 54.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LaunchMyStore Authentication
  slug: launchmystore-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: LaunchMyStore Domain Security
  slug: launchmystore-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: launchmystore-fulfill-and-refund-order
  slug: launchmystore-io-fulfill-and-refund-order
  url: https://artifacts.apis.io/launchmystore-io/skills/launchmystore-io-fulfill-and-refund-order.md
- name: launchmystore-manage-catalog
  slug: launchmystore-io-manage-catalog
  url: https://artifacts.apis.io/launchmystore-io/skills/launchmystore-io-manage-catalog.md
- name: launchmystore-subscribe-to-webhooks
  slug: launchmystore-io-subscribe-to-webhooks
  url: https://artifacts.apis.io/launchmystore-io/skills/launchmystore-io-subscribe-to-webhooks.md
- name: tradefusiontechnologiespvtltd
  slug: launchmystore-io-tradefusiontechnologiespvtltd-provider
  url: https://artifacts.apis.io/launchmystore-io/skills/launchmystore-io-tradefusiontechnologiespvtltd-provider.md
slug: launchmystore-io
tags:
- Company
- E-Commerce
- Online Store
- Commerce Platform
- Webhook
- MCP
- App Platform
- Storefront
website: https://launchmystore.io/
---
