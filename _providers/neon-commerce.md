---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Neon Commerce Agentic Access
  operation_count: 48
  slug: neon-commerce-agentic-access
  summary_line: 48 operations · 28 acting
api_count: 10
apis:
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Account API from Neon Commerce — 2 operation(s) for account.
  name: Neon Commerce Account API
  slug: neon-commerce-account-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Assets API from Neon Commerce — 4 operation(s) for assets.
  name: Neon Commerce Assets API
  slug: neon-commerce-assets-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Auth API from Neon Commerce — 1 operation(s) for auth.
  name: Neon Commerce Auth API
  slug: neon-commerce-auth-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Checkout API from Neon Commerce — 3 operation(s) for checkout.
  name: Neon Commerce Checkout API
  slug: neon-commerce-checkout-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Client API from Neon Commerce — 4 operation(s) for client.
  name: Neon Commerce Client API
  slug: neon-commerce-client-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Payouts API from Neon Commerce — 1 operation(s) for payouts.
  name: Neon Commerce Payouts API
  slug: neon-commerce-payouts-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Prices API from Neon Commerce — 1 operation(s) for prices.
  name: Neon Commerce Prices API
  slug: neon-commerce-prices-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Pricing Sheet API from Neon Commerce — 1 operation(s) for pricing sheet.
  name: Neon Commerce Pricing Sheet API
  slug: neon-commerce-pricing-sheet-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Purchases API from Neon Commerce — 6 operation(s) for purchases.
  name: Neon Commerce Purchases API
  slug: neon-commerce-purchases-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Reports API from Neon Commerce — 1 operation(s) for reports.
  name: Neon Commerce Reports API
  slug: neon-commerce-reports-api
- baseURL: https://status-api.neonpay.com
  baseurl_source: contract
  conformant_ops: 1
  description: The Status API from Neon Commerce — 1 operation(s) for status.
  name: Neon Commerce Status API
  slug: neon-commerce-status-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Storefront API from Neon Commerce — 9 operation(s) for storefront.
  name: Neon Commerce Storefront API
  slug: neon-commerce-storefront-api
- baseURL: https://api.neonpay.com
  baseurl_source: declared
  description: The Subscriptions API from Neon Commerce — 4 operation(s) for subscriptions.
  name: Neon Commerce Subscriptions API
  slug: neon-commerce-subscriptions-api
artifact_total: 35
asyncapis:
- description: ''
  name: Neon Commerce Webhooks Asyncapi
  slug: neon-commerce-webhooks-asyncapi
collections:
- collection_type: open
  name: Account API
  slug: open-neon-commerce-account-api
- collection_type: open
  name: Account Assets API
  slug: open-neon-commerce-assets-api
- collection_type: open
  name: Account Auth API
  slug: open-neon-commerce-auth-api
- collection_type: open
  name: Account Checkout API
  slug: open-neon-commerce-checkout-api
- collection_type: open
  name: Account Client API
  slug: open-neon-commerce-client-api
- collection_type: open
  name: Account Payouts API
  slug: open-neon-commerce-payouts-api
- collection_type: open
  name: Account Prices API
  slug: open-neon-commerce-prices-api
- collection_type: open
  name: Account Pricing Sheet API
  slug: open-neon-commerce-pricing-sheet-api
- collection_type: open
  name: Account Purchases API
  slug: open-neon-commerce-purchases-api
- collection_type: open
  name: Account Reports API
  slug: open-neon-commerce-reports-api
- collection_type: open
  name: Account Status API
  slug: open-neon-commerce-status-api
- collection_type: open
  name: Account Storefront API
  slug: open-neon-commerce-storefront-api
- collection_type: open
  name: Account Subscriptions API
  slug: open-neon-commerce-subscriptions-api
common:
- group: other
  href: https://artifacts.apis.io/neon-commerce/capabilities/neon-commerce-capability-edges.yml
  title: Neon Commerce Business Capability Map
  type: CapabilityMap
  url: capabilities/neon-commerce-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/overlays/neon-commerce-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neon-commerce-account-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/neon-commerce/security/neon-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neon-commerce-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/agentic-access/neon-commerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neon-commerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neon-commerce/authentication/neon-commerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neon-commerce-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.neonpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.neonpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neonpay.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neonpay.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neonpay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.neonpay.com
- group: company
  title: ''
  type: Blog
  url: https://www.neonpay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.neonpay.com/docs/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.neonpay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neonpay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neonpay.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neon-xyz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neonpay
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.neonpay.com/changelog
- group: agent
  href: https://artifacts.apis.io/neon-commerce/llms/neon-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neon-commerce-llms.txt
- group: design
  href: https://artifacts.apis.io/neon-commerce/conventions/neon-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neon-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/errors/neon-commerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neon-commerce-problem-types.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/errors/neon-commerce-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/neon-commerce-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/neon-commerce/sandbox/neon-commerce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/neon-commerce-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/neon-commerce/changelog/neon-commerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neon-commerce-changelog.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/lifecycle/neon-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neon-commerce-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/neon-commerce/lifecycle/neon-commerce-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/neon-commerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/asyncapi/neon-commerce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/neon-commerce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/data-model/neon-commerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neon-commerce-data-model.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/mcp/neon-commerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neon-commerce-mcp.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/packages/neon-commerce-packages.yml
  title: ''
  type: Packages
  url: packages/neon-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/neon-commerce/packages/neon-commerce-packages.yml
  title: ''
  type: SDKs
  url: packages/neon-commerce-packages.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/components/neon-commerce-components.yml
  title: ''
  type: Components
  url: components/neon-commerce-components.yml
- group: design
  href: https://artifacts.apis.io/neon-commerce/conformance/neon-commerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neon-commerce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neon-commerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/privacy/neon-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neon-commerce-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/neon-commerce/terms/neon-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neon-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neon-commerce/eligibility/neon-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neon-commerce-eligibility.yml
created: '2026-07-17'
description: Neon Commerce (Neon) is the direct-to-consumer commerce and payments platform for mobile and PC game developers, backed by a16z Games, Thrive Capital, Griffin Gaming Partners and Ribbit Capital. Neon lets studios launch a branded web storefront (Neon Shop), embed or host checkout (Neon Checkout), and accept global payments across 50+ markets and 30+ payment methods as merchant of record — shifting revenue away from app-store fees to owned direct-to-consumer channels. The Neon API (base https://api.neonpay.com) exposes storefront/offer/item management, checkout and subscription creation, purchase and refund lookups, payouts, reports, player authentication, brand/inventory image assets, and a full webhook/callback event surface, with sandbox and production environments scoped by API key.
image: https://www.neonpay.com/api/media/file/meta-image-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 48 tools listed. A candidate, not confirmed as published by the provider.
  name: Neon Commerce MCP Server
  slug: neon-commerce
modified: '2026-07-20'
name: Neon Commerce
nav: Providers
network: true
overview: 'Neon Commerce publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Assets API, Auth API, and 10 more. Tagged areas include Commerce, Payments, Gaming, Checkout, and Storefront.


  The Neon Commerce catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Neon Commerce''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Neon Commerce API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: neon-commerce-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.04
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neon-commerce/neon-commerce-2026-08-17T082605.png
security:
- kind: authentication
  name: Neon Commerce Authentication
  slug: neon-commerce-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Neon Commerce Domain Security
  slug: neon-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Refund and reconcile a Neon purchase
  slug: neon-commerce-refund-and-reconcile
- name: Sell a game item with Neon Checkout
  slug: neon-commerce-sell-via-checkout
- name: Set up a Neon storefront catalog
  slug: neon-commerce-setup-storefront
slug: neon-commerce
tags:
- Commerce
- Payments
- Gaming
- Checkout
- Storefront
- Direct to Consumer
- Subscription
- Merchant of Record
- Game Monetization
- Company
website: https://www.neonpay.com/
---
