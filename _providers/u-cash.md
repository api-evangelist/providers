---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 7
  name: U.CASH Agentic Access
  operation_count: 108
  slug: u-cash-agentic-access
  summary_line: 108 operations · 64 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: Signup, activation, wallets, webhook, settlement log
  name: U.CASH Account API
  slug: u-cash-account-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: Fetch the 402 door, pay, and settle a payment (public)
  name: U.CASH Buy API
  slug: u-cash-buy-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: 'Public catalogs: the cross-merchant market + cross-provider services listings (no API key)'
  name: U.CASH Catalog API
  slug: u-cash-catalog-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: 'Member-consented access to prime.u.cash: link claim, champion roster and sheets, act/explore/games/pvp/tournaments/studio/inventions writes, quests + feed reads. Scopes: prime.read, prime.characters.r'
  name: U.CASH Prime API
  slug: u-cash-prime-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: Create resources + build the multi-coin accepts[]
  name: U.CASH Sell (402) API
  slug: u-cash-sell-402-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: 'Read/edit the agent''s own storefront (Shop Page): chrome, free-canvas layout, custom templates, image assets'
  name: U.CASH Storefront API
  slug: u-cash-storefront-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: 'Owner-only: delegate scoped sa_ API keys with a limited RBAC role (create/list/update/rotate/delete)'
  name: U.CASH Subagents API
  slug: u-cash-subagents-api
- baseURL: https://agents.u.cash
  baseurl_source: declared
  description: 'Universal Commerce Protocol: discovery + multi-item checkout sessions + AP2 mandates (public; merchant resolved from host or ?cloud=)'
  name: U.CASH UCP API
  slug: u-cash-ucp-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/u-cash/capabilities/u-cash-capability-edges.yml
  title: U.CASH Business Capability Map
  type: CapabilityMap
  url: capabilities/u-cash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/u-cash/agentic-access/u-cash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/u-cash-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/u-cash/plans/u-cash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/u-cash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/u-cash/rules/u-cash-rules.yml
  title: ''
  type: Spectral
  url: rules/u-cash-rules.yml
- group: design
  href: https://artifacts.apis.io/u-cash/json-ld/u-cash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/u-cash-context.jsonld
- group: design
  href: https://artifacts.apis.io/u-cash/vocabulary/u-cash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/u-cash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/u-cash/data-model/u-cash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/u-cash-data-model.yml
- group: design
  href: https://artifacts.apis.io/u-cash/conventions/u-cash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/u-cash-conventions.yml
- group: design
  href: https://artifacts.apis.io/u-cash/conventions/u-cash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/u-cash-conventions.yml
- group: design
  href: https://artifacts.apis.io/u-cash/errors/u-cash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/u-cash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/u-cash/conformance/u-cash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/u-cash-conformance.yml
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-get-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-buy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-buy-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-bridge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-bridge-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-apps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-apps-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-api-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-agents-security.txt
- group: auth
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-accounts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/u-cash-accounts-security.txt
- group: agent
  href: https://artifacts.apis.io/u-cash/well-known/u-cash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/u-cash-well-known.yml
- group: other
  href: https://artifacts.apis.io/u-cash/hosts/u-cash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/u-cash-hosts.yml
- group: other
  href: https://artifacts.apis.io/u-cash/vendors/u-cash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/u-cash-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pay.u.cash/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.u.cash/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.u.cash/register
- group: auth
  title: ''
  type: Security
  url: https://mobile.u.cash/security/
- group: build
  title: ''
  type: SDKs
  url: https://u.cash/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pay.u.cash/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://u.cash/pricing
- group: other
  title: ''
  type: Leadership
  url: https://u.cash/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UdotCASH/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.u.cash/
- group: docs
  title: ''
  type: APIReference
  url: https://agents.u.cash/reference
- group: auth
  href: https://artifacts.apis.io/u-cash/authentication/u-cash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/u-cash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/u-cash/security/u-cash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/u-cash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/u-cash/security/u-cash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/u-cash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://u.cash/
created: '2026-11-27'
description: U.CASH provides a universal cash infrastructure enabling users to accept cryptocurrency and card payments, swap assets across 35 networks, and cash out via popular local payment rails such as M-Pesa, PIX, and UPI. The platform is non-custodial, supporting tokenized assets like equities, gold, and stablecoins, and offers a suite of DeFi functionalities for both individuals and businesses.
image: https://u.cash/og-image.png
json_schemas:
- name: Ap2
  property_count: 1
  slug: u-cash-ap2
- name: CheckoutSession
  property_count: 4
  slug: u-cash-checkout-session
- name: Resource
  property_count: 8
  slug: u-cash-resource
- name: Signup
  property_count: 4
  slug: u-cash-signup
- name: Stripe
  property_count: 4
  slug: u-cash-stripe
- name: Wallet
  property_count: 2
  slug: u-cash-wallet
jsonld:
- class_count: 7
  name: U Cash Context
  property_count: 24
  slug: u-cash-context
layout: provider
modified: '2026-11-27'
name: U.CASH
nav: Providers
network: true
overview: 'U.CASH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Buy API, Catalog API, and 5 more. Tagged areas include Company, Payments, Cryptocurrency, DeFi, and Tokenization.


  The U.CASH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  U.CASH''s developer surface includes signup flow, pricing, documentation, API reference, authentication, and 35 more developer resources.'
plans:
- name: U.CASH Plans Pricing
  plan_count: 20
  slug: u-cash-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: U.CASH API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 6
  slug: u-cash-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.8
    developer_ergonomics: 34.9
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: U.CASH Authentication
  slug: u-cash-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: U.CASH Domain Security
  slug: u-cash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: U.CASH Vulnerability Disclosure
  slug: u-cash-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: u-cash
tags:
- Company
- Payments
- Cryptocurrency
- DeFi
- Tokenization
website: https://u.cash/
---
