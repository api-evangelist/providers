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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://openapi.gency.ai
  baseurl_source: declared
  description: 'REST API for the GENCY AI product detail page platform: list, create and rename workspaces; obtain presigned image upload URLs; create clothing products that GENCY turns into AI-generated detail page '
  name: GENCY OpenAPI
  slug: gency-ai-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/gency-ai/mcp/gency-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gency-ai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/gency-ai/plans/gency-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gency-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/rules/gency-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gency-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/json-ld/gency-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gency-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gency-ai/vocabulary/gency-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gency-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gency-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/data-model/gency-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gency-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/gency-ai/cli/gency-ai-cli.yml
  title: ''
  type: CLI
  url: cli/gency-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/gency-ai/changelog/gency-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gency-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/conventions/gency-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gency-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gency-ai/authentication/gency-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gency-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gency-ai/scopes/gency-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gency-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/lifecycle/gency-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gency-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/errors/gency-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gency-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gency-ai/conformance/gency-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gency-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gency-ai/llms/gency-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gency-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/gency-ai/mcp/gency-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gency-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gency-ai/well-known/gency-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gency-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gency-ai/hosts/gency-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gency-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gency-ai/vendors/gency-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gency-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/gency-ai/packages/gency-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/gency-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/gency-ai/packages/gency-ai-packages.yml
  title: ''
  type: Packages
  url: packages/gency-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://gency.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gency.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gency.ai/en/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gency.ai/en/developers/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gency.ai/llm/guides/quickstart.md
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.gency.ai/en/faq/
- group: company
  title: ''
  type: Blog
  url: https://docs.gency.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gency.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gency.ai/en/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gency.ai/en/terms/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gency.ai/en/terms/info
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/studiolabai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@GENCY-n5i
- group: auth
  href: https://artifacts.apis.io/gency-ai/security/gency-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gency-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gency.ai/en/terms/info
created: '2026-12-24'
description: 'GENCY is an AI service operated by STUDIO LAB Inc. ((주)스튜디오랩, Seoul) that automatically builds e-commerce product detail pages from product photos: it picks a template, lays out the images, writes product copy and generates AI product and model imagery for fashion and jewelry sellers. Its developer platform (developers.gency.ai) exposes the GENCY OpenAPI at openapi.gency.ai for managing workspaces, uploading images, creating AI-generated products, changing review status, reading team, member, template and credit data, with OAuth 2.0 (PKCE) or X-API-Key authentication, HMAC-signed webhooks, and an official stdio MCP server (@gency-ai/gency-mcp).'
image: https://gency.ai/assets/images/og.png
json_schemas:
- name: GetOpenapiV1ProductsResponse
  property_count: 14
  slug: gency-ai-get-openapi-v1-products-response
- name: GetOpenapiV1TeamResponse
  property_count: 3
  slug: gency-ai-get-openapi-v1-team-response
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 9
  slug: gency-ai-get-well-known-oauth-authorization-server-response
- name: PostApiV2ProductsFashionRequest
  property_count: 3
  slug: gency-ai-post-api-v2-products-fashion-request
- name: PostOauthRevokeRequest
  property_count: 3
  slug: gency-ai-post-oauth-revoke-request
- name: PostOpenapiV1ProductsRequest
  property_count: 12
  slug: gency-ai-post-openapi-v1-products-request
jsonld:
- class_count: 19
  name: Gency Ai Context
  property_count: 56
  slug: gency-ai-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 26 tools listed.
  name: GENCY MCP server
  slug: gency-mcp-server
modified: '2026-12-24'
name: GENCY
nav: Providers
network: true
overview: 'GENCY is listed with 1 API on the [APIs.io](https://apis.io/) network: OpenAPI. Tagged areas include Company, Artificial Intelligence, Image Generation, E-Commerce, and Product Content.


  The GENCY catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GENCY''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: GENCY Plans Pricing
  plan_count: 4
  slug: gency-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: GENCY Rate Limits
  slug: gency-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GENCY API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: gency-ai-rules
scopes:
- name: GENCY Scopes
  scope_count: 5
  slug: gency-ai-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 17.9
      score: 29.5
      weight: 0.15
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.2
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 21.4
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GENCY Authentication
  slug: gency-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GENCY Domain Security
  slug: gency-ai-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: gency-create-ai-product
  slug: gency-ai-create-ai-product
  url: https://artifacts.apis.io/gency-ai/skills/gency-ai-create-ai-product.md
- name: gency-review-products
  slug: gency-ai-review-products
  url: https://artifacts.apis.io/gency-ai/skills/gency-ai-review-products.md
slug: gency-ai
tags:
- Company
- Artificial Intelligence
- Image Generation
- E-Commerce
- Product Content
- Fashion
- MCP
- OAuth
- Webhook
- South Korea
website: https://gency.ai/
---
