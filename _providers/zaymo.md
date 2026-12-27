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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Zaymo Agentic Access
  operation_count: 11
  slug: zaymo-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 2
apis:
- description: 'Remote MCP connector that lets Claude and other MCP-capable assistants query Zaymo analytics (email revenue, reactivations, swaps, campaign comparisons) and act in Zaymo: edit or restore templates, ma'
  name: Zaymo MCP Server
  slug: zaymo-mcp-server
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for executing custom actions from email buttons
  name: Zaymo Custom Actions API
  slug: zaymo-custom-actions-api
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for customer subscription management portal
  name: Zaymo Customer Portal API
  slug: zaymo-customer-portal-api
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for retrieving discount information
  name: Zaymo Discounts API
  slug: zaymo-discounts-api
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for reactivating cancelled subscriptions
  name: Zaymo Reactivate API
  slug: zaymo-reactivate-api
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for swapping a customer's current subscription product
  name: Zaymo Swap Up API
  slug: zaymo-swap-up-api
- baseURL: https://api.your-domain.com/example/
  baseurl_source: declared
  description: Endpoints for managing product upsells in emails
  name: Zaymo Upsells API
  slug: zaymo-upsells-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/zaymo/overlays/zaymo-custom-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zaymo-custom-integration-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zaymo/mcp/zaymo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zaymo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zaymo/agentic-access/zaymo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zaymo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zaymo/rate-limits/zaymo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zaymo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zaymo/plans/zaymo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaymo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zaymo/rules/zaymo-rules.yml
  title: ''
  type: Spectral
  url: rules/zaymo-rules.yml
- group: design
  href: https://artifacts.apis.io/zaymo/json-ld/zaymo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zaymo-context.jsonld
- group: design
  href: https://artifacts.apis.io/zaymo/vocabulary/zaymo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zaymo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zaymo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zaymo/data-model/zaymo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zaymo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zaymo/changelog/zaymo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zaymo-changelog.yml
- group: design
  href: https://artifacts.apis.io/zaymo/conventions/zaymo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zaymo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.rippling.com/trust-center/trust-center-0aa80065-8dd8
- group: auth
  href: https://artifacts.apis.io/zaymo/authentication/zaymo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaymo-authentication.yml
- group: design
  href: https://artifacts.apis.io/zaymo/errors/zaymo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zaymo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zaymo/conformance/zaymo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zaymo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zaymo/llms/zaymo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaymo-llms.txt
- group: agent
  href: https://artifacts.apis.io/zaymo/llms/zaymo-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaymo-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/zaymo/a2a/zaymo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zaymo-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zaymo/well-known/zaymo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaymo-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaymo/hosts/zaymo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zaymo-hosts.yml
- group: build
  href: https://artifacts.apis.io/zaymo/integrations/zaymo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zaymo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zaymo/vendors/zaymo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zaymo-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zaymo.com/security
- group: company
  title: ''
  type: Website
  url: https://www.zaymo.com
- group: auth
  href: https://artifacts.apis.io/zaymo/security/zaymo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zaymo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zaymo/security/zaymo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaymo-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zaymo.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zaymo.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zaymo.com/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.zaymo.com
- group: company
  title: ''
  type: Blog
  url: https://www.zaymo.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.zaymo.com/auth/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.zaymo.com/auth/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zaymo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zaymo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zaymo.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zaymo.com/privacy
created: '2026-12-24'
description: Zaymo provides a design tool that adds interactive blocks to existing email templates, enabling customers to buy products, swap or manage subscriptions, and leave reviews directly within the email. The service works alongside a brand’s existing email service provider and integrates with e‑commerce platforms such as Shopify, Loop Subscriptions, Recharge, Skio, Stay AI, and Ordergroove. It targets direct‑to‑consumer brands and agencies that send marketing emails and want to increase in‑email engagement and revenue.
image: https://www.zaymo.com/opengraph.png
json_schemas:
- name: AddProductRequest
  property_count: 5
  slug: zaymo-add-product-request
- name: CurrentSubscriptionResponse
  property_count: 2
  slug: zaymo-current-subscription-response
- name: CustomActionRequest
  property_count: 2
  slug: zaymo-custom-action-request
- name: DiscountResponse
  property_count: 2
  slug: zaymo-discount-response
- name: ReactivateSubscriptionRequest
  property_count: 3
  slug: zaymo-reactivate-subscription-request
- name: SwapProductRequest
  property_count: 4
  slug: zaymo-swap-product-request
jsonld:
- class_count: 17
  name: Zaymo Context
  property_count: 20
  slug: zaymo-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.zaymo.com over streamable HTTP requiring OAuth.
  name: Zaymo MCP connector
  slug: zaymo-mcp-connector
modified: '2026-12-24'
name: Zaymo
nav: Providers
network: true
overview: 'Zaymo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Custom Actions API, Customer Portal API, Discounts API, and 4 more. Tagged areas include Interactive Email, Subscription, E-Commerce, Marketing, and AMP Email.


  The Zaymo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zaymo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Zaymo Plans Pricing
  plan_count: 2
  slug: zaymo-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 6
  name: Zaymo Rate Limits
  slug: zaymo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Zaymo API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: zaymo-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zaymo Authentication
  slug: zaymo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zaymo Domain Security
  slug: zaymo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zaymo Trust Center
  slug: zaymo-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: implement-zaymo-subscription-portal
  slug: zaymo-implement-subscription-portal
  url: https://artifacts.apis.io/zaymo/skills/zaymo-implement-subscription-portal.md
- name: implement-zaymo-upsell-endpoints
  slug: zaymo-implement-upsell-endpoints
  url: https://artifacts.apis.io/zaymo/skills/zaymo-implement-upsell-endpoints.md
slug: zaymo
tags:
- Interactive Email
- Subscription
- E-Commerce
- Marketing
- AMP Email
- Email
- Shopify
- Klaviyo
- MCP
- Upsells
website: https://www.zaymo.com
---
