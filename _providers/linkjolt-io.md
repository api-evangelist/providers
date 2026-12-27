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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.linkjolt.io/api/v1
  baseurl_source: declared
  description: 'The LinkJolt Developer API is a JSON REST API at https://www.linkjolt.io/api/v1 for managing an affiliate program programmatically: campaigns, affiliates and invitations, conversions and leads, coupon'
  name: LinkJolt API
  slug: linkjolt-io-api
- description: 'Hosted remote MCP server (Streamable HTTP) that lets Claude, ChatGPT, Cursor, VS Code, Windsurf and other MCP clients read and run a LinkJolt affiliate program: setup status, campaigns, affiliates, co'
  name: LinkJolt MCP Server
  slug: linkjolt-io-mcp-server
- description: 'A second hosted MCP connector for people who promote programs on LinkJolt: promotion kits, programs, earnings, leads, sales and payout status, signed in with the affiliate account over OAuth.'
  name: LinkJolt for Affiliates MCP Server
  slug: linkjolt-io-affiliate-mcp-server
artifact_total: 18
asyncapis:
- description: ''
  name: Linkjolt Io Webhooks
  slug: linkjolt-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/linkjolt-io/asyncapi/linkjolt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linkjolt-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/linkjolt-io/rate-limits/linkjolt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkjolt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkjolt-io/plans/linkjolt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkjolt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/rules/linkjolt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/linkjolt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/json-ld/linkjolt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkjolt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkjolt-io/vocabulary/linkjolt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkjolt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkjolt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/data-model/linkjolt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkjolt-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/linkjolt-io/changelog/linkjolt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkjolt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/conventions/linkjolt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linkjolt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/conventions/linkjolt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkjolt-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/linkjolt-io/sandbox/linkjolt-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/linkjolt-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/linkjolt-io/authentication/linkjolt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkjolt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkjolt-io/scopes/linkjolt-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linkjolt-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/lifecycle/linkjolt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkjolt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/errors/linkjolt-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkjolt-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linkjolt-io/conformance/linkjolt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkjolt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkjolt-io/llms/linkjolt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkjolt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/linkjolt-io/mcp/linkjolt-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/linkjolt-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/linkjolt-io/mcp/linkjolt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkjolt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linkjolt-io/well-known/linkjolt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkjolt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkjolt-io/hosts/linkjolt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkjolt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkjolt-io/integrations/linkjolt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkjolt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linkjolt-io/vendors/linkjolt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linkjolt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/linkjolt-io/packages/linkjolt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/linkjolt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/linkjolt-io/packages/linkjolt-io-packages.yml
  title: ''
  type: Packages
  url: packages/linkjolt-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/linkjolt-io/security/linkjolt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkjolt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linkjolt.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.linkjolt.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.linkjolt.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.linkjolt.io/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.linkjolt.io/developers/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.linkjolt.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.linkjolt.io/developers/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linkjolt.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.linkjolt.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.linkjolt.io/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkjolt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkjolt.io/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Efesop/linkjolt-mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.linkjolt.io/privacy
created: '2026-12-25'
description: 'LinkJolt is affiliate software for SaaS and subscription businesses that also finds affiliates: the blogs, YouTube channels, newsletters, podcasts and social profiles already promoting competitors. It tracks referrals through links and coupon codes, pays commissions automatically through Stripe Connect, checks for fraud and charges 0% transaction fees, with tracking for Stripe, Paddle, Polar, Creem, Dodo Payments, Chargebee, Lemon Squeezy, Gumroad, GoPay, Shopify, WooCommerce and Apple In-App Purchases. Developers get a REST Developer API (campaigns, affiliates, conversions, leads, coupons, payouts, affiliate teams, outbound webhooks), a hosted remote MCP server with OAuth sign-in and an npm stdio relay, and published Agent Skills.'
image: https://www.linkjolt.io/favicon.ico
json_schemas:
- name: GetApiV1ConversionsIdResponse
  property_count: 19
  slug: linkjolt-io-get-api-v1-conversions-id-response
- name: PatchApiV1CouponsIdRequest
  property_count: 6
  slug: linkjolt-io-patch-api-v1-coupons-id-request
- name: PostApiV1CampaignsResponse
  property_count: 2
  slug: linkjolt-io-post-api-v1-campaigns-response
- name: PostApiV1CouponsResponse
  property_count: 1
  slug: linkjolt-io-post-api-v1-coupons-response
- name: PostApiV1TeamsIdGoalsRequest
  property_count: 16
  slug: linkjolt-io-post-api-v1-teams-id-goals-request
- name: PostApiV1TeamsIdOverridesRequest
  property_count: 5
  slug: linkjolt-io-post-api-v1-teams-id-overrides-request
jsonld:
- class_count: 103
  name: Linkjolt Io Context
  property_count: 158
  slug: linkjolt-io-context
layout: provider
mcp_servers:
- description: 'LinkJolt operates a hosted remote MCP server at https://www.linkjolt.io/api/mcp (Streamable HTTP; MCP revisions 2024-11-05 through 2025-06-18 plus the stateless 2026-07-28 revision), authenticated by '
  name: LinkJolt MCP Server
  slug: linkjolt
modified: '2026-12-25'
name: LinkJolt
nav: Providers
network: true
overview: 'LinkJolt is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliate Marketing, Referral Programs, Partner Programs, Software-as-a-Service, and Payments.


  The LinkJolt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LinkJolt''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: LinkJolt Plans Pricing
  plan_count: 4
  slug: linkjolt-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: LinkJolt Rate Limits
  slug: linkjolt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LinkJolt API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 5
  slug: linkjolt-io-rules
scopes:
- name: LinkJolt Scopes
  scope_count: 1
  slug: linkjolt-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 72.1
    discoverability: 80.0
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LinkJolt Authentication
  slug: linkjolt-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LinkJolt Domain Security
  slug: linkjolt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkjolt-io
tags:
- Affiliate Marketing
- Referral Programs
- Partner Programs
- Software-as-a-Service
- Payments
- Commissions
- MCP
- Webhook
website: https://www.linkjolt.io/
---
