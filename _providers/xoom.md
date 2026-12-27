---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.xoom.com
- group: operate
  title: ''
  type: Support
  url: https://help.xoom.com/s/?language=en_US
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xoom.com/en-us/usd/send-money/transfer/select-country
- group: start
  title: ''
  type: Login
  url: https://www.xoom.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xoom.com/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xoom.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.xoom.com/state-licensing
- group: design
  href: https://artifacts.apis.io/xoom/conformance/xoom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xoom-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xoom/llms/xoom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xoom-llms.txt
- group: auth
  href: https://artifacts.apis.io/xoom/security/xoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xoom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/xoom/terms/xoom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xoom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xoom/eligibility/xoom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xoom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xoom/ai-preferences/xoom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xoom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xoom/data-license/xoom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xoom-data-license.yml
created: '2026-07-17'
description: Xoom is PayPal's international money transfer (remittance) service, operating since 2001. Consumers use Xoom to send money to bank accounts, debit cards, mobile wallets, UPI, and PIX, send cash for pickup or delivery, and reload mobile phones in countries around the world, with up-front fees and exchange rates. U.S. transfers are provided by PayPal, Inc., a licensed money transmitter; UK/EEA service is provided by PayPal (Europe) S.a r.l., regulated by the Luxembourg CSSF. Xoom is a consumer service and publishes no public developer API on the xoom.com domain.
image: https://www.paypalobjects.com/xoom/static/img/open-graph-logo/xoom-og-en-US.png
layout: provider
modified: '2026-07-21'
name: Xoom
nav: Providers
network: true
overview: 'Xoom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Money Transfer, Remittances, and Cross-Border Payments.


  Xoom''s developer surface includes support, pricing, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 19.5
      score: 19.3
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xoom/xoom-2026-10-11T194713.png
security:
- kind: domain-security
  name: Xoom Domain Security
  slug: xoom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xoom
tags:
- Company
- Fintech
- Money Transfer
- Remittances
- Cross-Border Payments
- Payments
- PayPal
website: https://www.xoom.com
---
