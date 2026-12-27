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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.nomod.com
  baseurl_source: declared
  description: Nomod's REST API for creating hosted checkouts and payment links, retrieving charges and refunds, and receiving webhook events for payments at https://api.nomod.com/v1 using an X-API-KEY header creden
  name: Nomod API
  slug: nomod-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/nomod/plans/nomod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nomod-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nomod/rules/nomod-rules.yml
  title: ''
  type: Spectral
  url: rules/nomod-rules.yml
- group: design
  href: https://artifacts.apis.io/nomod/json-ld/nomod-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nomod-context.jsonld
- group: design
  href: https://artifacts.apis.io/nomod/vocabulary/nomod-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nomod-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nomod/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nomod/data-model/nomod-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nomod-data-model.yml
- group: design
  href: https://artifacts.apis.io/nomod/components/nomod-components.yml
  title: ''
  type: Components
  url: components/nomod-components.yml
- group: operate
  href: https://artifacts.apis.io/nomod/changelog/nomod-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nomod-changelog.yml
- group: design
  href: https://artifacts.apis.io/nomod/conventions/nomod-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nomod-conventions.yml
- group: design
  href: https://artifacts.apis.io/nomod/conventions/nomod-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nomod-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nomod/authentication/nomod-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nomod-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nomod/lifecycle/nomod-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nomod-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nomod/lifecycle/nomod-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nomod-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nomod/errors/nomod-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nomod-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nomod/conformance/nomod-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nomod-conformance.yml
- group: other
  href: https://artifacts.apis.io/nomod/overlays/nomod-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nomod-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nomod/llms/nomod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomod-llms.txt
- group: build
  href: https://artifacts.apis.io/nomod/mcp/nomod-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nomod-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nomod/mcp/nomod-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nomod-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nomod/well-known/nomod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomod-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomod/hosts/nomod-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nomod-hosts.yml
- group: build
  href: https://artifacts.apis.io/nomod/integrations/nomod-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nomod-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nomod/vendors/nomod-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nomod-vendors.yml
- group: build
  href: https://artifacts.apis.io/nomod/packages/nomod-packages.yml
  title: ''
  type: SDKs
  url: packages/nomod-packages.yml
- group: build
  href: https://artifacts.apis.io/nomod/packages/nomod-packages.yml
  title: ''
  type: Packages
  url: packages/nomod-packages.yml
- group: auth
  href: https://artifacts.apis.io/nomod/security/nomod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomod.com
- group: docs
  title: ''
  type: Documentation
  url: https://nomod.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nomod.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://nomod.com/docs/basics
- group: commercial
  title: ''
  type: Pricing
  url: https://nomod.com/en-ae/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.nomod.com/en/signin/
- group: start
  title: ''
  type: Login
  url: https://dashboard.nomod.com/en/signin/
- group: operate
  title: ''
  type: Support
  url: https://nomod.com/en-ae/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nomod.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://nomod.com/en-ae/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://nomod.com/en-ae/news
- group: company
  title: ''
  type: About
  url: https://nomod.com/en-ae/about
- group: company
  title: ''
  type: Careers
  url: https://nomod.com/en-ae/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomod.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomod.com/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://nomod.com/cookies
- group: other
  title: ''
  type: BrandAssets
  url: https://nomod.com/brand/nomod-brand-assets.zip
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/Nomod/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/nomodapp/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/nomod-card-payment-pos/id1541984830
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.nomod.next
- group: company
  title: ''
  type: CrunchbaseOrganization
  url: https://www.ycombinator.com/companies/nomod
created: '2026-12-23'
description: Nomod is a UAE-based payments platform that helps small businesses in the United Arab Emirates take card and digital wallet payments without a traditional card reader. Its products cover hosted checkout, shareable payment links, QR-code collection, in-person Tap to Pay on iPhone and Android, invoices and a Terminal Duo card machine, with integrations for Shopify, WooCommerce and Zapier and a REST API with webhooks for connecting Nomod to other systems. Nomod is operated by Nomod Inc., backed by Y Combinator, and licensed and regulated by the Central Bank of the UAE.
image: https://nomod.com/brand/nomod-share-image.jpg?v=4fd359905e
json_schemas:
- name: GetV1CheckoutIdResponse
  property_count: 12
  slug: nomod-get-v1-checkout-id-response
- name: GetV1LinksIdResponse
  property_count: 28
  slug: nomod-get-v1-links-id-response
- name: GetV1LinksResponse
  property_count: 4
  slug: nomod-get-v1-links-response
- name: PatchV1LinksIdEditResponse
  property_count: 28
  slug: nomod-patch-v1-links-id-edit-response
- name: PostV1CheckoutResponse
  property_count: 12
  slug: nomod-post-v1-checkout-response
- name: PostV1LinksResponse
  property_count: 28
  slug: nomod-post-v1-links-response
jsonld:
- class_count: 12
  name: Nomod Context
  property_count: 46
  slug: nomod-context
layout: provider
mcp_servers:
- description: Nomod publishes a hosted, OAuth-protected remote MCP server that connects an AI assistant to a Nomod merchant account. From chat an operator can query payments, payouts, customers, payment links and i
  name: Nomod MCP
  slug: nomod-mcp
modified: '2026-12-24'
name: Nomod
nav: Providers
network: true
overview: 'Nomod is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Point-of-Sale, Payment Links, Invoicing, and Hosted Checkout.


  The Nomod catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nomod''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Nomod Plans Pricing
  plan_count: 5
  slug: nomod-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Nomod Rate Limits
  slug: nomod-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nomod API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: nomod-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 46.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.43
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 52.9
    discoverability: 76.7
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nomod Authentication
  slug: nomod-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nomod Domain Security
  slug: nomod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-hosted-checkout
  slug: nomod-create-hosted-checkout
  url: https://artifacts.apis.io/nomod/skills/nomod-create-hosted-checkout.md
- name: reconcile-charges
  slug: nomod-reconcile-charges
  url: https://artifacts.apis.io/nomod/skills/nomod-reconcile-charges.md
- name: refund-checkout
  slug: nomod-refund-checkout
  url: https://artifacts.apis.io/nomod/skills/nomod-refund-checkout.md
- name: send-payment-link
  slug: nomod-send-payment-link
  url: https://artifacts.apis.io/nomod/skills/nomod-send-payment-link.md
slug: nomod
tags:
- Payments
- Point-of-Sale
- Payment Links
- Invoicing
- Hosted Checkout
- Tap to Pay
- Webhook
- Small Business
- United Arab Emirates
- Fintech
website: https://nomod.com
---
