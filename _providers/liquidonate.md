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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: LiquiDonate Agentic Access
  operation_count: 10
  slug: liquidonate-agentic-access
  summary_line: 10 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.liquidonate.com
  baseurl_source: declared
  description: Bulky, multi-package and pickup-scheduled donations.
  name: LiquiDonate Donate API
  phrasing_intents:
  - id: donate
    intent: Donate a bulky or multi-package item
    question: How do I donate an oversized item that needs special handling?
  phrasing_ops: 1
  slug: liquidonate-donate-api
- baseURL: https://api.liquidonate.com
  baseurl_source: declared
  description: Match items to nonprofits.
  name: LiquiDonate Match API
  phrasing_intents:
  - id: estimateMatchAndShip
    intent: Estimate a nonprofit match and shipping rate
    question: What nonprofit will receive my returned items and what will shipping cost before I commit?
  - id: matchAndShip
    intent: Match items to a nonprofit and buy a shipping label
    question: How do I send returned items to a charity and buy the donation label in one step?
  - id: match
    intent: Match items to a nonprofit without shipping
    question: Can I find a charity for my items without buying a shipping label?
  phrasing_ops: 3
  slug: liquidonate-match-api
- baseURL: https://returns.liquidonate.com
  baseurl_source: contract
  description: Push order data into ReturnsDirect.
  name: LiquiDonate Orders API
  phrasing_intents:
  - id: pushExternalOrder
    intent: Push an order to ReturnsDirect
    question: How do I send an order from my system to ReturnsDirect?
  phrasing_ops: 1
  slug: liquidonate-orders-api
- baseURL: https://api.liquidonate.com
  baseurl_source: declared
  description: Retailer account setup and lookup.
  name: LiquiDonate Retailer API
  phrasing_intents:
  - id: setupRetailer
    intent: Register a retailer account
    question: How do I get an API key and secret for my retailer account?
  - id: getRetailer
    intent: Get the retailer account profile
    question: Which retailer profile belongs to my API key and secret?
  phrasing_ops: 2
  slug: liquidonate-retailer-api
- baseURL: https://api.liquidonate.com
  baseurl_source: declared
  description: Purchase donation shipping labels.
  name: LiquiDonate Ship API
  phrasing_intents:
  - id: matchAndShip
    intent: Match items to a nonprofit and buy a label
    question: How do I match a returned parcel to a nearby nonprofit and buy the donation shipping label in one step?
  - id: attachLabelsToMatch
    intent: Attach your own labels to a match
    question: How do I tell the nonprofit I bought the shipping labels myself?
  - id: ship
    intent: Ship a parcel between two fixed addresses
    question: How do I ship a returned parcel from my warehouse to a nonprofit without matching?
  phrasing_ops: 3
  slug: liquidonate-ship-api
- baseURL: https://returns.liquidonate.com
  baseurl_source: contract
  description: The ReturnsDirect By LiquiDonate (Beta) API from LiquiDonate — 0 operation(s) for returnsdirect by liquidonate (beta).
  name: LiquiDonate ReturnsDirect By LiquiDonate (Beta) API
  slug: liquidonate-returnsdirect-by-liquidonate-beta-api
artifact_total: 23
asyncapis:
- description: Outbound webhook event surface for ReturnsDirect by LiquiDonate. LiquiDonate POSTs return and refund status events to the webhook URL a retailer registers, so the retailer can update its own order man
  name: ReturnsDirect by LiquiDonate - Return and Refund Events
  slug: liquidonate-returnsdirect-asyncapi
collections:
- collection_type: open
  name: MagicMatch by LiquiDonate Donate API
  slug: open-liquidonate-donate-api
- collection_type: open
  name: MagicMatch by LiquiDonate Donate Match API
  slug: open-liquidonate-match-api
- collection_type: open
  name: MagicMatch by LiquiDonate Donate Orders API
  slug: open-liquidonate-orders-api
- collection_type: open
  name: MagicMatch by LiquiDonate Donate Retailer API
  slug: open-liquidonate-retailer-api
- collection_type: open
  name: MagicMatch by LiquiDonate Donate Ship API
  slug: open-liquidonate-ship-api
common:
- group: auth
  href: https://artifacts.apis.io/liquidonate/security/liquidonate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidonate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liquidonate/plans/liquidonate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquidonate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/liquidonate/capabilities/liquidonate-capability-edges.yml
  title: LiquiDonate Business Capability Map
  type: CapabilityMap
  url: capabilities/liquidonate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/liquidonate/mcp/liquidonate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/liquidonate-mcp.yml
- group: other
  href: https://artifacts.apis.io/liquidonate/overlays/liquidonate-magicmatch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquidonate-magicmatch-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/liquidonate/agentic-access/liquidonate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liquidonate-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.liquidonate.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.liquidonate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquidonate.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liquidonate.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.liquidonate.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://help.liquidonate.com
- group: company
  title: ''
  type: Blog
  url: https://www.liquidonate.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liquidonate.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.liquidonate.com/login
- group: start
  title: ''
  type: Login
  url: https://app.liquidonate.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquidonate.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquidonate.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.liquidonate.com/contact-us
- group: company
  title: ''
  type: About
  url: https://www.liquidonate.com/about
- group: company
  title: ''
  type: Press
  url: https://www.liquidonate.com/press
- group: other
  title: ''
  type: CaseStudies
  url: https://www.liquidonate.com/case-studies
- group: build
  title: ''
  type: Integrations
  url: https://www.liquidonate.com/integrations
- group: other
  title: ''
  type: Marketplace
  url: https://apps.shopify.com/liquidonate
- group: company
  title: ''
  type: Careers
  url: https://jobs.gusto.com/boards/liquidonate-inc-6984f107-b115-40e9-8c73-432c4902cff4
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liquidonate
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/liquidonate
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LiquiDonate
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/liquidonate
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/liquidonate
- group: build
  title: MagicMatch published Postman collection
  type: Postman
  url: https://documenter.getpostman.com/view/21205794/2sA3QteBZu
- group: design
  href: https://artifacts.apis.io/liquidonate/vocabulary/liquidonate-category-types.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquidonate-category-types.yml
- group: auth
  href: https://artifacts.apis.io/liquidonate/authentication/liquidonate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquidonate-authentication.yml
- group: design
  href: https://artifacts.apis.io/liquidonate/conventions/liquidonate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquidonate-conventions.yml
- group: design
  href: https://artifacts.apis.io/liquidonate/errors/liquidonate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liquidonate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liquidonate/lifecycle/liquidonate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquidonate-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liquidonate.com/
- group: design
  href: https://artifacts.apis.io/liquidonate/conformance/liquidonate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquidonate-conformance.yml
- group: design
  href: https://artifacts.apis.io/liquidonate/data-model/liquidonate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquidonate-data-model.yml
- group: start
  href: https://artifacts.apis.io/liquidonate/sandbox/liquidonate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liquidonate-sandbox.yml
- group: build
  href: https://artifacts.apis.io/liquidonate/packages/liquidonate-packages.yml
  title: ''
  type: Packages
  url: packages/liquidonate-packages.yml
- group: agent
  href: https://artifacts.apis.io/liquidonate/well-known/liquidonate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquidonate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/liquidonate/security/liquidonate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidonate-domain-security.yml
- group: design
  href: https://artifacts.apis.io/liquidonate/asyncapi/liquidonate-returnsdirect-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/liquidonate-returnsdirect-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/liquidonate/llms/liquidonate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidonate-llms.txt
- group: agent
  href: https://artifacts.apis.io/liquidonate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/liquidonate/terms/liquidonate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liquidonate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liquidonate/privacy/liquidonate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquidonate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liquidonate/eligibility/liquidonate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liquidonate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liquidonate/ai-preferences/liquidonate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liquidonate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liquidonate/data-license/liquidonate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liquidonate-data-license.yml
created: '2026-07-17'
description: 'LiquiDonate is a San Francisco based reverse-logistics and donation-disposition platform that turns retail returns, excess inventory and unsellable goods into local nonprofit donations instead of landfill or liquidation. Its matching engine pairs items with nearby nonprofits that want them, buys the shipping label, routes the parcel and generates the donation receipt, so retailers recover tax value and meet extended-producer-responsibility and sustainability obligations. The company sells three product lines - ReturnsDirect (customer-direct returns), WarehouseDirect (warehouse and 3PL excess inventory) and BoxDrop (donation boxes) - and exposes two public developer APIs: MagicMatch, a donation-as-a-service API that accepts parcel and item details and returns a nonprofit match plus a donation shipping label, and ReturnsDirect, a beta returns-management integration for non-Shopify ecommerce platforms built on pushed order data plus HMAC-signed return and refund webhooks. LiquiDonate
  integrates with Shopify, Loop, EasyPost, FedEx, Bungii, SendGrid and Rise AI, and has been recognized on TIME Best Inventions 2025 and Fast Company World Changing Ideas.'
finops:
- has_sources: true
  method: derived
  name: LiquiDonate Finops
  primary_unit: pound
  service_category: ''
  slug: liquidonate-finops
  template: false
image: https://cdn.prod.website-files.com/672dc2792e95c584b8beaaca/6739416b527eda8f246a7686_Liquidonate%20%20Webclip.png
layout: provider
modified: '2026-07-19'
name: LiquiDonate
nav: Providers
network: true
overview: 'LiquiDonate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Donate API, Match API, Orders API, and 3 more. Tagged areas include Reverse Logistics, Returns Management, Donations, Non-Profit, and Retail.


  The LiquiDonate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LiquiDonate''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 44 more developer resources.'
plans:
- name: LiquiDonate Plans Pricing
  plan_count: 4
  slug: liquidonate-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: LiquiDonate API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 7
  slug: liquidonate-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.1
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 17.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 33.3
    contract_quality: 63.7
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liquidonate/liquidonate-2026-07-25T225320.png
security:
- kind: authentication
  name: LiquiDonate Authentication
  slug: liquidonate-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: LiquiDonate Domain Security
  slug: liquidonate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Donate a bulky, multi-package or pickup-scheduled item
  slug: liquidonate-donate-bulky-item
  url: https://artifacts.apis.io/liquidonate/skills/liquidonate-donate-bulky-item.md
- name: Match a return to a nonprofit and ship it
  slug: liquidonate-match-and-ship-return
  url: https://artifacts.apis.io/liquidonate/skills/liquidonate-match-and-ship-return.md
- name: Onboard a retailer and issue API credentials
  slug: liquidonate-onboard-retailer
  url: https://artifacts.apis.io/liquidonate/skills/liquidonate-onboard-retailer.md
- name: Integrate ReturnsDirect order push and return webhooks
  slug: liquidonate-returnsdirect-integration
  url: https://artifacts.apis.io/liquidonate/skills/liquidonate-returnsdirect-integration.md
- name: Match a donation and attach your own shipping label
  slug: liquidonate-self-labeled-donation
  url: https://artifacts.apis.io/liquidonate/skills/liquidonate-self-labeled-donation.md
slug: liquidonate
tags:
- Reverse Logistics
- Returns Management
- Donations
- Non-Profit
- Retail
- E-Commerce
- Sustainability
- Circular Economy
- Shipping
- Supply Chain
- Excess Inventory
- Company
website: https://www.liquidonate.com
---
