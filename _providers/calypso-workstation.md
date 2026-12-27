---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Calypso Workstation is the end-user desktop application for the Nasdaq Calypso platform. It delivers real-time market data, trade entry, order management, risk monitoring, P&L, scenario analysis, and '
  name: Calypso Workstation
  slug: calypso-workstation
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/calypso-workstation/plans/calypso-workstation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calypso-workstation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calypso-workstation/rate-limits/calypso-workstation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calypso-workstation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calypso-workstation/finops/calypso-workstation-finops.yml
  title: ''
  type: FinOps
  url: finops/calypso-workstation-finops.yml
- group: auth
  href: https://artifacts.apis.io/calypso-workstation/security/calypso-workstation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calypso-workstation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaq.com/products/fintech/calypso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nasdaq.com/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nasdaq.com/legal
- group: operate
  title: ''
  type: Support
  url: https://www.nasdaq.com/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nasdaq.com/trust-center
- group: auth
  href: https://artifacts.apis.io/calypso-workstation/security/calypso-workstation-trust-center.yml
  title: ''
  type: Compliance
  url: security/calypso-workstation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/calypso-workstation/security/calypso-workstation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/calypso-workstation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calypso-workstation/security/calypso-workstation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calypso-workstation-vulnerability-disclosure.yml
- group: learn
  title: ''
  type: Learning
  url: https://learncalypso.nasdaq.com/
- group: agent
  href: https://artifacts.apis.io/calypso-workstation/llms/calypso-workstation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calypso-workstation-llms.txt
- group: commercial
  href: https://artifacts.apis.io/calypso-workstation/terms/calypso-workstation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calypso-workstation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calypso-workstation/privacy/calypso-workstation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calypso-workstation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calypso-workstation/eligibility/calypso-workstation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calypso-workstation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calypso-workstation/ai-preferences/calypso-workstation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calypso-workstation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calypso-workstation/data-license/calypso-workstation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calypso-workstation-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Nasdaq publishes no API reference for Calypso at all — the product and Front Office Workstation pages contain zero mentions of an API — and the Calypso technical documentation reachable from them lives in the Okta-authenticated Nasdaq Customer Portal, where /client/resources 302s to /auth/login; the pre-acquisition calypso.com domain that once carried the developer surface now resolves to 72.167.45.186 and times out on both 80 and 443.
  evidence:
  - status: 302
    url: https://customerportal.nasdaq.com/client/resources
  - status: 200
    url: https://www.nasdaq.com/products/fintech/calypso
  - status: 404
    url: https://www.nasdaq.com/openapi.json
  - status: 0
    url: https://www.calypso.com/
  reason: customer-only-docs
  state: gated
created: '2024-01-15'
description: Nasdaq Calypso Workstation is the user-facing desktop component of the Nasdaq Calypso (formerly Adenza / Calypso Technology) capital markets platform. It gives capital markets professionals access to market data, trading operations, risk management, and portfolio analytics across asset classes. The Workstation is an integrated client application rather than a publicly documented REST API; programmatic integration is delivered through the broader Calypso platform interfaces used by banks, asset managers, central banks, and clearing houses.
finops:
- has_sources: false
  method: generated
  name: Calypso Workstation Finops
  primary_unit: request
  service_category: API
  slug: calypso-workstation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calypso-workstation.png
layout: provider
modified: '2026-04-23'
name: Calypso Workstation
nav: Providers
network: true
overview: 'Calypso Workstation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Capital Markets, Financial Technology, Market Data, Portfolio Management, and Risk Management.


  Calypso Workstation''s developer surface includes support and 18 more developer resources.'
plans:
- name: Calypso Workstation Plans Pricing
  plan_count: 0
  slug: calypso-workstation-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Calypso Workstation Rate Limits
  slug: calypso-workstation-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 20.6
      score: 28.9
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calypso-workstation/calypso-workstation-2026-06-20T173905.png
security:
- kind: domain-security
  name: Calypso Workstation Domain Security
  slug: calypso-workstation-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Calypso Workstation Vulnerability Disclosure
  slug: calypso-workstation-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Calypso Workstation Trust Center
  slug: calypso-workstation-trust-center
  summary_line: trust center published
slug: calypso-workstation
tags:
- Capital Markets
- Financial Technology
- Market Data
- Portfolio Management
- Risk Management
- Trading
website: https://www.nasdaq.com/products/fintech/calypso
---
