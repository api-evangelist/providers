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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://pro.releasepad.io/api/v2/manage
  baseurl_source: declared
  description: JSON REST API for creating, updating, scheduling and publishing changelog posts written in Markdown, managing post categories, listing products, and reading post and changelog view analytics, authenti
  name: ReleasePad Management API
  slug: releasepad-management-api
- description: Hosted remote MCP server (Streamable HTTP with OAuth login) that lets AI assistants list products, search, create, publish, schedule and delete changelog posts, manage categories, upload images and re
  name: ReleasePad MCP Server
  slug: releasepad-mcp-server
artifact_total: 15
asyncapis:
- description: ''
  name: Releasepad Io Webhooks
  slug: releasepad-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/releasepad-io/plans/releasepad-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/releasepad-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/rules/releasepad-io-rules.yml
  title: ''
  type: Spectral
  url: rules/releasepad-io-rules.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/json-ld/releasepad-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/releasepad-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/releasepad-io/vocabulary/releasepad-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/releasepad-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/asyncapi/releasepad-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/releasepad-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/data-model/releasepad-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/releasepad-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/conventions/releasepad-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/releasepad-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/releasepad-io/authentication/releasepad-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/releasepad-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/errors/releasepad-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/releasepad-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/releasepad-io/conformance/releasepad-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/releasepad-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/releasepad-io/llms/releasepad-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/releasepad-io-llms.txt
- group: build
  href: https://artifacts.apis.io/releasepad-io/mcp/releasepad-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/releasepad-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/releasepad-io/well-known/releasepad-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/releasepad-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/releasepad-io/hosts/releasepad-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/releasepad-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/releasepad-io/vendors/releasepad-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/releasepad-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.releasepad.io/blog/add-changelog-to-website/
- group: auth
  href: https://artifacts.apis.io/releasepad-io/security/releasepad-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/releasepad-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.releasepad.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.releasepad.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.releasepad.io/api/
- group: company
  title: ''
  type: Blog
  url: https://www.releasepad.io/blog/
- group: start
  title: ''
  type: Login
  url: https://pro.releasepad.io/account/login
- group: start
  title: ''
  type: SignUp
  url: https://pro.releasepad.io/account/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.releasepad.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.releasepad.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.releasepad.io/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.releasepad.io/help/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pro.releasepad.io/en/releasepad
created: '2026-12-18'
description: 'ReleasePad is release notes and changelog software that writes product updates for teams: type a sentence, ask an AI assistant through its hosted MCP server, or connect GitHub so pushes are drafted into release notes that wait for approval, then publish to an embeddable in-app widget, a hosted public changelog page and a Markdown feed for AI assistants. Developers can drive it through the Management API, a JSON REST API at pro.releasepad.io/api/v2/manage authenticated with account API keys (paid plans), public read endpoints for published posts and widget configuration, and webhooks that POST the post object on post.created, post.published and post.deleted.'
image: https://www.releasepad.io/assets/images/og/home.webp
json_schemas:
- name: GetApiV2ManageProductsProductidResponse
  property_count: 1
  slug: releasepad-io-get-api-v2-manage-products-productid-response
- name: GetApiV2ProductsTokenPostsIdResponse
  property_count: 12
  slug: releasepad-io-get-api-v2-products-token-posts-id-response
- name: GetApiV2ProductsTokenPostsResponse
  property_count: 11
  slug: releasepad-io-get-api-v2-products-token-posts-response
- name: GetApiV2ProductsTokenWidgetResponse
  property_count: 7
  slug: releasepad-io-get-api-v2-products-token-widget-response
- name: PostApiV2ProductsTokenChangelogViewResponse
  property_count: 1
  slug: releasepad-io-post-api-v2-products-token-changelog-view-response
- name: PostApiV2ProductsTokenPostsIdViewRequest
  property_count: 1
  slug: releasepad-io-post-api-v2-products-token-posts-id-view-request
jsonld:
- class_count: 7
  name: Releasepad Io Context
  property_count: 22
  slug: releasepad-io-context
layout: provider
modified: '2026-12-18'
name: ReleasePad
nav: Providers
network: true
overview: 'ReleasePad is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Management API, and 1 more. Tagged areas include Changelog, Release Notes, Product Updates, Developer Tools, and Software-as-a-Service.


  The ReleasePad catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ReleasePad''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, signup flow, pricing, and 21 more developer resources.'
plans:
- name: ReleasePad Plans Pricing
  plan_count: 2
  slug: releasepad-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: ReleasePad Rate Limits
  slug: releasepad-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ReleasePad API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 1
  slug: releasepad-io-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 41.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ReleasePad Authentication
  slug: releasepad-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ReleasePad Domain Security
  slug: releasepad-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: releasepad-io
tags:
- Changelog
- Release Notes
- Product Updates
- Developer Tools
- Software-as-a-Service
- MCP
- Webhook
website: https://www.releasepad.io
---
