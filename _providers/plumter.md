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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-business.plumter.com/v2
  baseurl_source: declared
  description: 'REST API for Plumter''s business payments platform: read wallet balances and funding instructions, swap currencies, upload compliance documents, manage senders and beneficiaries, quote charges and rate'
  name: Plumter Business API
  slug: plumter-business-api
artifact_total: 12
asyncapis:
- description: ''
  name: Plumter Webhooks Catalog
  slug: plumter-webhooks-catalog
common:
- group: commercial
  href: https://artifacts.apis.io/plumter/plans/plumter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plumter-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plumter/rules/plumter-rules.yml
  title: ''
  type: Spectral
  url: rules/plumter-rules.yml
- group: design
  href: https://artifacts.apis.io/plumter/vocabulary/plumter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plumter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plumter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plumter/asyncapi/plumter-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/plumter-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/plumter/conventions/plumter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plumter-conventions.yml
- group: design
  href: https://artifacts.apis.io/plumter/conventions/plumter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plumter-conventions.yml
- group: start
  href: https://artifacts.apis.io/plumter/sandbox/plumter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plumter-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/plumter/authentication/plumter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plumter-authentication.yml
- group: design
  href: https://artifacts.apis.io/plumter/lifecycle/plumter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plumter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plumter/errors/plumter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plumter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plumter/conformance/plumter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plumter-conformance.yml
- group: other
  href: https://artifacts.apis.io/plumter/hosts/plumter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plumter-hosts.yml
- group: other
  href: https://artifacts.apis.io/plumter/vendors/plumter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plumter-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plumter/security/plumter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plumter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plumter.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plumter.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://plumter.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plumter.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plumter.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.plumter.com/en/
- group: build
  title: ''
  type: Postman
  url: https://docs.plumter.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plumter
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PlumterHQ
- group: operate
  title: ''
  type: Contact
  url: https://plumter.com/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plumter.com/privacy/
created: '2026-12-23'
description: Plumter (Plumter, Inc.) is a cross-border business payments platform that lets companies pay suppliers in more than 100 countries and 120+ currencies, with multi-currency wallets, currency swaps, real-time exchange rates, payment tracking with UETR/IMAD references and MT103 retrieval, and team roles. The Plumter Business API, documented as a public Postman collection, exposes wallets, senders, beneficiaries, payments, transactions, rates and webhooks for embedding global payouts in a business's own systems. Backed by Y Combinator.
image: https://storage.crisp.chat/users/helpdesk/website/e805d18c919ee800/play-store-feature-graphic_s9slv6.png
layout: provider
modified: '2026-12-23'
name: Plumter
nav: Providers
network: true
overview: 'Plumter is listed with 1 API on the [APIs.io](https://apis.io/) network: Business API. Tagged areas include Company, Payments, Cross-Border Payments, Foreign Exchange, and Fintech.


  The Plumter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Plumter''s developer surface includes sandbox, authentication, documentation, API reference, pricing, support, and 21 more developer resources.'
plans:
- name: Plumter Plans Pricing
  plan_count: 2
  slug: plumter-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Plumter Rate Limits
  slug: plumter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Plumter API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: plumter-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 33.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 7.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plumter Authentication
  slug: plumter-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plumter Domain Security
  slug: plumter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: plumter-create-and-track-payment
  slug: plumter-create-and-track-payment
  url: https://artifacts.apis.io/plumter/skills/plumter-create-and-track-payment.md
- name: plumter-create-payment-with-bank-account
  slug: plumter-create-payment-with-bank-account
  url: https://artifacts.apis.io/plumter/skills/plumter-create-payment-with-bank-account.md
- name: plumter-onboard-sender
  slug: plumter-onboard-sender
  url: https://artifacts.apis.io/plumter/skills/plumter-onboard-sender.md
- name: plumter-send-cross-border-payment
  slug: plumter-send-cross-border-payment
  url: https://artifacts.apis.io/plumter/skills/plumter-send-cross-border-payment.md
- name: plumter-swap-currency
  slug: plumter-swap-currency
  url: https://artifacts.apis.io/plumter/skills/plumter-swap-currency.md
slug: plumter
tags:
- Company
- Payments
- Cross-Border Payments
- Foreign Exchange
- Fintech
- Payouts
- Wallets
- B2B
website: https://plumter.com/
---
