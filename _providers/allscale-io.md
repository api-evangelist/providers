---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://openapi.allscale.io
  baseurl_source: declared
  description: Partner API for accepting stablecoin payments through hosted checkout intents (create, get, poll status), sending auto-funded payouts through claim links (create, cancel/claim-back), and test routes f
  name: AllScale Open API
  slug: allscale-open-api
- description: Official remote Model Context Protocol server that lets AI assistants read wallet balances, transactions, invoices and claim links, create and send invoices, create checkout links, and prepare payment
  name: AllScale MCP Server
  slug: allscale-mcp-server
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/allscale-io/mcp/allscale-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allscale-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/allscale-io/rate-limits/allscale-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allscale-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/allscale-io/plans/allscale-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allscale-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/rules/allscale-io-rules.yml
  title: ''
  type: Spectral
  url: rules/allscale-io-rules.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/json-ld/allscale-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allscale-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/allscale-io/vocabulary/allscale-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allscale-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/allscale-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/data-model/allscale-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allscale-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/allscale-io/cli/allscale-io-cli.yml
  title: ''
  type: CLI
  url: cli/allscale-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/allscale-io/changelog/allscale-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/allscale-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/conventions/allscale-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allscale-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/conventions/allscale-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allscale-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/allscale-io/sandbox/allscale-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/allscale-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/allscale-io/authentication/allscale-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allscale-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allscale-io/scopes/allscale-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allscale-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/lifecycle/allscale-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allscale-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/errors/allscale-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allscale-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allscale-io/conformance/allscale-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allscale-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allscale-io/llms/allscale-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allscale-io-llms.txt
- group: other
  href: https://artifacts.apis.io/allscale-io/a2a/allscale-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allscale-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/allscale-io/mcp/allscale-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/allscale-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscale-io-security.txt
- group: auth
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscale-io-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscale-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscale-io-api-security.txt
- group: auth
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-allscale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscale-io-allscale-security.txt
- group: agent
  href: https://artifacts.apis.io/allscale-io/well-known/allscale-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allscale-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/allscale-io/hosts/allscale-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/allscale-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/allscale-io/integrations/allscale-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/allscale-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/allscale-io/vendors/allscale-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/allscale-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/allscale-io/packages/allscale-io-packages.yml
  title: ''
  type: SDKs
  url: packages/allscale-io-packages.yml
- group: build
  href: https://artifacts.apis.io/allscale-io/packages/allscale-io-packages.yml
  title: ''
  type: Packages
  url: packages/allscale-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/allscale-io/security/allscale-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allscale-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allscale-io/security/allscale-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allscale-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allscale.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.allscale.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.allscale.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.allscale.io/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.allscale.io/allscale-checkout/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.allscale.io/supplement-material/help-and-support
- group: company
  title: ''
  type: Blog
  url: https://www.allscale.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.allscale.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allscale-io
- group: build
  title: ''
  type: Postman
  url: https://developer.allscale.io/postman/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.allscale.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.allscale.io/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.allscale.io/agreement
- group: auth
  title: ''
  type: Security
  url: https://www.allscale.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.allscale.io/
created: '2026-12-24'
description: AllScale is a stablecoin payments platform for businesses and freelancers, offering a self-custodial wallet, invoicing, checkout, claim links, payroll and USD virtual accounts. The AllScale Open API lets a merchant platform accept USDT/USDC payments through hosted checkout intents and send payouts through claim links, with HMAC-SHA256 request signing and signed, retried webhooks. AllScale also ships an official remote MCP server, a command-line interface and a WooCommerce plugin.
image: https://cdn.prod.website-files.com/6779cec685b83bf2876d67f3/6a709d302f54fa584bb0b87b_5703e167e97e21a1e9145ca5f0d9fb24_Open%20Graph.avif
json_schemas:
- name: GetV1CheckoutIntentsCheckoutintentidResponse
  property_count: 28
  slug: allscale-io-get-v1-checkout-intents-checkoutintentid-response
- name: PostV1CheckoutIntentsRequest
  property_count: 10
  slug: allscale-io-post-v1-checkout-intents-request
- name: PostV1CheckoutIntentsResponse
  property_count: 10
  slug: allscale-io-post-v1-checkout-intents-response
- name: PostV1ClaimLinkAutoPayoutsClaimlinkidCancelResponse
  property_count: 7
  slug: allscale-io-post-v1-claim-link-auto-payouts-claimlinkid-cancel-response
- name: PostV1ClaimLinkAutoPayoutsRequest
  property_count: 8
  slug: allscale-io-post-v1-claim-link-auto-payouts-request
- name: PostV1ClaimLinkAutoPayoutsResponse
  property_count: 14
  slug: allscale-io-post-v1-claim-link-auto-payouts-response
jsonld:
- class_count: 11
  name: Allscale Io Context
  property_count: 60
  slug: allscale-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.allscale.io requiring OAuth; 15 tools listed.
  name: AllScale MCP Server
  slug: allscale-mcp-server
modified: '2026-12-24'
name: AllScale
nav: Providers
network: true
overview: 'AllScale is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Open API, and 1 more. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and Checkout.


  The AllScale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AllScale''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: AllScale Plans Pricing
  plan_count: 1
  slug: allscale-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: AllScale Rate Limits
  slug: allscale-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AllScale API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: allscale-io-rules
scopes:
- name: AllScale Scopes
  scope_count: 13
  slug: allscale-io-scopes
  summary_line: 13 scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    base: 53.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.82
  coverage:
    artifact_dirs: 30
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 90.7
    discoverability: 85.0
    operational_transparency: 61.9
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AllScale Authentication
  slug: allscale-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AllScale Domain Security
  slug: allscale-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AllScale Vulnerability Disclosure
  slug: allscale-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: allscale
  slug: allscale-io-allscale
  url: https://artifacts.apis.io/allscale-io/skills/allscale-io-allscale.md
slug: allscale-io
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- Checkout
- Payouts
- Invoicing
- Fintech
- MCP
website: https://allscale.io/
---
