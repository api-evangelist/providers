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
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Grey Agentic Access
  operation_count: 12
  slug: grey-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://businessapi.grey.co
  baseurl_source: declared
  description: Manage API keys and webhooks for your integration.
  name: Grey Developer API
  slug: grey-developer-api
- baseURL: https://businessapi.grey.co
  baseurl_source: declared
  description: Look up supported payout methods, currency pairs, and Grey Tags.
  name: Grey Reference Data API
  slug: grey-reference-data-api
- baseURL: https://businessapi.grey.co
  baseurl_source: declared
  description: Sandbox-only helpers for testing your integration (not available in production).
  name: Grey Sandbox API
  slug: grey-sandbox-api
- baseURL: https://businessapi.grey.co
  baseurl_source: declared
  description: Create P2P transfers, currency swaps, payouts, and check exchange rates.
  name: Grey Transactions API
  slug: grey-transactions-api
- baseURL: https://businessapi.grey.co
  baseurl_source: declared
  description: Query business wallet balances.
  name: Grey Wallets API
  slug: grey-wallets-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/grey/agentic-access/grey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grey-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/grey/rate-limits/grey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grey/plans/grey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grey-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grey/rules/grey-rules.yml
  title: ''
  type: Spectral
  url: rules/grey-rules.yml
- group: design
  href: https://artifacts.apis.io/grey/json-ld/grey-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grey-context.jsonld
- group: design
  href: https://artifacts.apis.io/grey/vocabulary/grey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grey-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grey/data-model/grey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grey-data-model.yml
- group: design
  href: https://artifacts.apis.io/grey/conventions/grey-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/grey-conventions.yml
- group: design
  href: https://artifacts.apis.io/grey/conventions/grey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grey-conventions.yml
- group: start
  href: https://artifacts.apis.io/grey/sandbox/grey-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/grey-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/grey/lifecycle/grey-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/grey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grey/lifecycle/grey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grey/errors/grey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grey/conformance/grey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grey-conformance.yml
- group: other
  href: https://artifacts.apis.io/grey/overlays/grey-business-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/grey-business-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/grey/llms/grey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grey-llms.txt
- group: auth
  href: https://artifacts.apis.io/grey/well-known/grey-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grey-support-security.txt
- group: agent
  href: https://artifacts.apis.io/grey/well-known/grey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grey-well-known.yml
- group: other
  href: https://artifacts.apis.io/grey/hosts/grey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grey-hosts.yml
- group: other
  href: https://artifacts.apis.io/grey/vendors/grey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grey-vendors.yml
- group: auth
  href: https://artifacts.apis.io/grey/authentication/grey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grey-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grey/security/grey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grey.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grey.co/business/api
- group: docs
  title: ''
  type: Documentation
  url: https://businessapi.grey.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://businessapi.grey.co/docs
- group: operate
  title: ''
  type: Support
  url: https://support.grey.co/
- group: company
  title: ''
  type: Blog
  url: https://grey.co/blog
- group: company
  title: ''
  type: About
  url: https://grey.co/about
- group: company
  title: ''
  type: Newsroom
  url: https://grey.co/press-page
- group: company
  title: ''
  type: Careers
  url: https://grey.bamboohr.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grey.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grey.co/legal/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/greyfinance
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Grey_finance
created: '2026-12-16'
description: Grey (Grey Inc., formerly Aboki Africa, founded 2020) is a cross-border financial technology company that gives freelancers, remote workers, digital nomads and businesses in emerging markets foreign accounts in USD, GBP and EUR, international money transfers, currency conversion, virtual dollar cards and USDC stablecoin payments. Grey Business adds multi-currency business accounts, bulk payouts and a developer Business API for building payouts, accounts and USDC flows into products. US services are offered by Grey Inc. (regulated by FinCEN) and Canadian services by Grey Finance Inc. (regulated by FINTRAC); Grey is not a bank and banking services are provided by licensed partners. Backed by Y Combinator.
image: https://res.cloudinary.com/abokiafrica/image/upload/v1701096593/meta%20images/meta-web-app-home.jpg
json_schemas:
- name: CNY · Send to a bank account
  property_count: 6
  slug: grey-payout-request-cny-bank-account
- name: EGP · Send to a bank account
  property_count: 6
  slug: grey-payout-request-egp-bank-account
- name: INR · Send to a bank account
  property_count: 6
  slug: grey-payout-request-inr-bank-account
- name: USD · Fedwire · ACH
  property_count: 6
  slug: grey-payout-request-usd-bank-account-ach
- name: USD · Fedwire · FedNow
  property_count: 6
  slug: grey-payout-request-usd-bank-account-fednow
- name: USD · Fedwire · Wire
  property_count: 6
  slug: grey-payout-request-usd-bank-account-wire
jsonld:
- class_count: 65
  name: Grey Context
  property_count: 70
  slug: grey-context
layout: provider
modified: '2026-12-16'
name: Grey
nav: Providers
network: true
overview: 'Grey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Developer API, Reference Data API, Sandbox API, and 2 more. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Money Transfer.


  The Grey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grey''s developer surface includes sandbox, authentication, documentation, API reference, support, engineering blog, YouTube channel, and 29 more developer resources.'
plans:
- name: Grey Plans Pricing
  plan_count: 1
  slug: grey-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Grey Rate Limits
  slug: grey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Grey API Rules
  rule_count: 72
  severity_counts:
    error: 65
    hint: 0
    info: 4
    warn: 3
  slug: grey-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 19.5
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.69
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.2
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 83.6
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Grey Authentication
  slug: grey-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Grey Domain Security
  slug: grey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: grey-convert-currency
  slug: grey-convert-currency
  url: https://artifacts.apis.io/grey/skills/grey-convert-currency.md
- name: grey-reconcile-webhooks
  slug: grey-reconcile-webhooks
  url: https://artifacts.apis.io/grey/skills/grey-reconcile-webhooks.md
- name: grey-send-p2p
  slug: grey-send-p2p
  url: https://artifacts.apis.io/grey/skills/grey-send-p2p.md
- name: grey-send-payout
  slug: grey-send-payout
  url: https://artifacts.apis.io/grey/skills/grey-send-payout.md
slug: grey
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Money Transfer
- Multi-Currency Accounts
- Payouts
- Stablecoins
- Virtual Cards
- Africa
website: https://grey.co
---
