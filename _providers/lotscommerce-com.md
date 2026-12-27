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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: LotsStore Agentic Access
  operation_count: 86
  slug: lotscommerce-com-agentic-access
  summary_line: 86 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lotsstore.app
  baseurl_source: declared
  description: 'REST API for running a LotsStore online store -- stores, products and variants, stock, categories and collections, orders and checkout, customers, promotions, payments, tax, shipping, team and custom '
  name: LotsStore API
  slug: lotsstore-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/agentic-access/lotscommerce-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotscommerce-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/conventions/lotscommerce-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lotscommerce-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/conventions/lotscommerce-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotscommerce-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/errors/lotscommerce-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotscommerce-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lotscommerce-com/integrations/lotscommerce-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lotscommerce-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lotscommerce-com/packages/lotscommerce-com-packages.yml
  title: ''
  type: SDKs
  url: packages/lotscommerce-com-packages.yml
- group: build
  href: https://artifacts.apis.io/lotscommerce-com/packages/lotscommerce-com-packages.yml
  title: ''
  type: Packages
  url: packages/lotscommerce-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/scopes/lotscommerce-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotscommerce-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/authentication/lotscommerce-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotscommerce-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/capabilities/lotscommerce-com-capability-edges.yml
  title: LotsStore Business Capability Map
  type: CapabilityMap
  url: capabilities/lotscommerce-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-www-security.txt
- group: operate
  href: https://artifacts.apis.io/lotscommerce-com/rate-limits/lotscommerce-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotscommerce-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lotscommerce-com/plans/lotscommerce-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotscommerce-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/rules/lotscommerce-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotscommerce-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/json-ld/lotscommerce-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotscommerce-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/vocabulary/lotscommerce-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotscommerce-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/data-model/lotscommerce-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotscommerce-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotscommerce-com/changelog/lotscommerce-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotscommerce-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotscommerce-com/conformance/lotscommerce-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotscommerce-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/llms/lotscommerce-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotscommerce-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-lotscommerce-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscommerce-com-lotscommerce-security.txt
- group: agent
  href: https://artifacts.apis.io/lotscommerce-com/well-known/lotscommerce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotscommerce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/hosts/lotscommerce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotscommerce-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotscommerce-com/vendors/lotscommerce-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotscommerce-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lotsstore.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsstore.app/changelog
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/security/lotscommerce-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotscommerce-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotscommerce-com/security/lotscommerce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotscommerce-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsstore.app/docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://lotsstore.app/help
- group: company
  title: ''
  type: Website
  url: https://lotsstore.app/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsstore.app/docs.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsstore.app/docs.md
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsstore.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://lotsstore.app/blog
- group: operate
  title: ''
  type: Support
  url: https://support.lotsstore.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lotsstore.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lotsstore.app/privacy
created: '2026-11-17'
description: LotsStore (renamed from LotsCommerce in October 2026, published by LotsTech) is a hosted online store builder that takes 0% of sales and pays merchants directly into their own Stripe or Razorpay account, with UPI and WhatsApp orders. Merchants manage products, variants, stock, orders, customers, discounts, payments, taxes, shipping and custom domains. The same capability registry is served as a REST API at api.lotsstore.app, described by a published OpenAPI 3.1 document, and as a remote Model Context Protocol server over Streamable HTTP with OAuth 2.1 (PKCE and dynamic client registration), listed in the official MCP Registry.
image: https://lotsstore.app/og-image.png
json_schemas:
- name: GetApiV1LotsstoreStoresIdShippingSettingsResponse
  property_count: 7
  slug: lotscommerce-com-get-api-v1-lotsstore-stores-id-shipping-settings-response
- name: PatchApiV1LotsstoreStoresIdCustomersCustomeridTaxRequest
  property_count: 3
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-customers-customerid-tax-request
- name: PatchApiV1LotsstoreStoresIdShippingSettingsRequest
  property_count: 2
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-shipping-settings-request
- name: PatchApiV1LotsstoreStoresIdTaxSettingsRequest
  property_count: 3
  slug: lotscommerce-com-patch-api-v1-lotsstore-stores-id-tax-settings-request
- name: PostApiV1LotsstoreStoresIdPromotionsRequest
  property_count: 4
  slug: lotscommerce-com-post-api-v1-lotsstore-stores-id-promotions-request
- name: PostApiV1LotsstoreStoresIdTeamRequest
  property_count: 2
  slug: lotscommerce-com-post-api-v1-lotsstore-stores-id-team-request
jsonld:
- class_count: 31
  name: Lotscommerce Com Context
  property_count: 44
  slug: lotscommerce-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lotsstore.app requiring OAuth; 88 tools listed.
  name: LotsStore MCP server
  slug: lotsstore-mcp-server
modified: '2026-12-18'
name: LotsStore
nav: Providers
network: true
overview: 'LotsStore publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Software-as-a-Service, Store Builder, and Low Commission.


  The LotsStore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsStore''s developer surface includes authentication, changelog, documentation, API reference, pricing, engineering blog, support, and 35 more developer resources.'
plans:
- name: LotsStore Plans Pricing
  plan_count: 4
  slug: lotscommerce-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: LotsStore Rate Limits
  slug: lotscommerce-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LotsStore API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 4
  slug: lotscommerce-com-rules
scopes:
- name: LotsStore Scopes
  scope_count: 6
  slug: lotscommerce-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.95
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 47.3
    developer_ergonomics: 48.8
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lotscommerce-com/lotscommerce-com-2026-12-08T225352.png
security:
- kind: authentication
  name: LotsStore Authentication
  slug: lotscommerce-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsStore Domain Security
  slug: lotscommerce-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsStore Vulnerability Disclosure
  slug: lotscommerce-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lots-store
  slug: lotscommerce-com-lots-store
  url: https://artifacts.apis.io/lotscommerce-com/skills/lotscommerce-com-lots-store.md
slug: lotscommerce-com
tags:
- E-Commerce
- Software-as-a-Service
- Store Builder
- Low Commission
website: https://lotsstore.app/
---
