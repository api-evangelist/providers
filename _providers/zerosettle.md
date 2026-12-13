---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Configurable cancel flow with retention offers
  name: ZeroSettle Cancel Flow API
  slug: zerosettle-cancel-flow-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Create checkout sessions and payment intents for web purchases
  name: ZeroSettle Checkout API
  slug: zerosettle-checkout-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Query user entitlements (active purchases and subscriptions)
  name: ZeroSettle Entitlements API
  slug: zerosettle-entitlements-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Track SDK analytics events
  name: ZeroSettle Events API
  slug: zerosettle-events-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Switch & Save migration tracking
  name: ZeroSettle Migration API
  slug: zerosettle-migration-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Fetch the product catalog for your app
  name: ZeroSettle Products API
  slug: zerosettle-products-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Restore purchases for a user
  name: ZeroSettle Restore API
  slug: zerosettle-restore-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Sync and query StoreKit transactions
  name: ZeroSettle StoreKit API
  slug: zerosettle-storekit-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Manage subscription lifecycle (cancel, pause, resume)
  name: ZeroSettle Subscriptions API
  slug: zerosettle-subscriptions-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Query transaction status and history
  name: ZeroSettle Transactions API
  slug: zerosettle-transactions-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Subscription upgrade/downgrade offers
  name: ZeroSettle Upgrade Offers API
  slug: zerosettle-upgrade-offers-api
- baseURL: https://api.zerosettle.io/v1
  baseurl_source: declared
  description: Unified offer + subscription-state resolver (SDK 1.2+)
  name: ZeroSettle User Offer API
  slug: zerosettle-user-offer-api
artifact_total: 33
collections:
- collection_type: open
  name: ZeroSettle IAP Cancel Flow API
  slug: open-zerosettle-cancel-flow-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Checkout API
  slug: open-zerosettle-checkout-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Entitlements API
  slug: open-zerosettle-entitlements-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Events API
  slug: open-zerosettle-events-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Migration API
  slug: open-zerosettle-migration-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Products API
  slug: open-zerosettle-products-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Restore API
  slug: open-zerosettle-restore-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow StoreKit API
  slug: open-zerosettle-storekit-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Subscriptions API
  slug: open-zerosettle-subscriptions-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Transactions API
  slug: open-zerosettle-transactions-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow Upgrade Offers API
  slug: open-zerosettle-upgrade-offers-api
- collection_type: open
  name: ZeroSettle IAP Cancel Flow User Offer API
  slug: open-zerosettle-user-offer-api
common:
- group: agent
  href: https://artifacts.apis.io/zerosettle/mcp/zerosettle-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/zerosettle-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/zerosettle/plans/zerosettle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zerosettle-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zerosettle/capabilities/zerosettle-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zerosettle-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.zerosettle.io/
- group: agent
  href: https://artifacts.apis.io/zerosettle/mcp/zerosettle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zerosettle-mcp.yml
- group: other
  href: https://artifacts.apis.io/zerosettle/overlays/zerosettle-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zerosettle-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/zerosettle/security/zerosettle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerosettle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zerosettle/authentication/zerosettle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zerosettle-authentication.yml
- group: build
  href: https://artifacts.apis.io/zerosettle/packages/zerosettle-packages.yml
  title: ''
  type: Packages
  url: packages/zerosettle-packages.yml
- group: build
  href: https://artifacts.apis.io/zerosettle/packages/zerosettle-packages.yml
  title: ''
  type: SDKs
  url: packages/zerosettle-packages.yml
- group: agent
  href: https://artifacts.apis.io/zerosettle/well-known/zerosettle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerosettle-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zerosettle/llms/zerosettle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerosettle-llms.txt
- group: design
  href: https://artifacts.apis.io/zerosettle/conformance/zerosettle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerosettle-conformance.yml
- group: design
  href: https://artifacts.apis.io/zerosettle/lifecycle/zerosettle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zerosettle-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zerosettle/lifecycle/zerosettle-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zerosettle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zerosettle/conventions/zerosettle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zerosettle-conventions.yml
- group: operate
  href: https://artifacts.apis.io/zerosettle/changelog/zerosettle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zerosettle-changelog.yml
- group: start
  href: https://artifacts.apis.io/zerosettle/sandbox/zerosettle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zerosettle-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/zerosettle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zerosettle.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zerosettle.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zerosettle
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zerosettle.io/api-reference/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://docs.zerosettle.io/iap/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zerosettle.io/changelog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zerosettle.io/?mode=sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.zerosettle.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://zerosettle.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerosettle.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerosettle.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@zerosettle.io
- group: commercial
  href: https://artifacts.apis.io/zerosettle/terms/zerosettle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zerosettle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zerosettle/privacy/zerosettle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zerosettle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zerosettle/eligibility/zerosettle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zerosettle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zerosettle/data-license/zerosettle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zerosettle-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zerosettle/physical-iphone-use
created: '2026-07-17'
description: ZeroSettle is a Y Combinator-backed subscription revenue platform that lets iOS, Android, Flutter, and React Native app developers offer direct web billing as an alternative to App Store and Google Play in-app purchase — the pitch is "keep 85% of your revenue, not 70%." As Merchant of Record (on Stripe Connect, or BYOS), it handles web checkout, entitlements, subscription lifecycle, StoreKit transaction syncing, retention cancel flows, upgrade/migration offers, and compliance external-purchase reporting. The ZeroSettle IAP API (REST/JSON, X-ZeroSettle-Key auth) powers all of its client SDKs, with a free tier plus a $29/month Pro plan.
finops:
- has_sources: true
  method: derived
  name: ZeroSettle Finops
  primary_unit: account
  service_category: ''
  slug: zerosettle-finops
  template: false
image: https://zerosettle.io/images/favicon/favicon.ico
layout: provider
modified: '2026-07-21'
name: ZeroSettle
nav: Providers
network: true
overview: 'ZeroSettle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cancel Flow API, Checkout API, Entitlements API, and 9 more. Tagged areas include Company, Payments, In-App Purchase, Subscription, and Merchant of Record.


  The ZeroSettle catalog on APIs.io includes 1 Spectral governance ruleset.


  ZeroSettle''s developer surface includes authentication, changelog, sandbox, documentation, API reference, quickstart, signup flow, and 29 more developer resources.'
plans:
- name: ZeroSettle Plans Pricing
  plan_count: 6
  slug: zerosettle-plans-pricing
- name: ZeroSettle Price Estimates
  plan_count: 0
  slug: zerosettle-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: ZeroSettle API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 4
  slug: zerosettle-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.39
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -5.9
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 54.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zerosettle/zerosettle-2026-08-17T083101.png
security:
- kind: authentication
  name: ZeroSettle Authentication
  slug: zerosettle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ZeroSettle Domain Security
  slug: zerosettle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: create-web-checkout
  slug: create-web-checkout
- name: manage-subscription-retention
  slug: manage-subscription-retention
- name: verify-entitlement
  slug: verify-entitlement
slug: zerosettle
tags:
- Company
- Payments
- In-App Purchase
- Subscription
- Merchant of Record
- Billing
- Mobile
- Developer Tools
website: https://www.zerosettle.io/
---
