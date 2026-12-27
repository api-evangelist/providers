---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Account-holder trading API of Gotrade Securities Inc. Per Gotrade's own API Access Risk Disclosure (Version 01, October 2026), customers create an API Key that lets their own software or an AI tool pl
  name: Gotrade API
  slug: gotrade-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/gotrade/plans/gotrade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gotrade-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/gotrade/authentication/gotrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gotrade-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gotrade/lifecycle/gotrade-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gotrade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gotrade/lifecycle/gotrade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gotrade-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gotrade/llms/gotrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gotrade-llms.txt
- group: auth
  href: https://artifacts.apis.io/gotrade/well-known/gotrade-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gotrade-security.txt
- group: auth
  href: https://artifacts.apis.io/gotrade/well-known/gotrade-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gotrade-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gotrade/well-known/gotrade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gotrade-well-known.yml
- group: other
  href: https://artifacts.apis.io/gotrade/hosts/gotrade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotrade-hosts.yml
- group: build
  href: https://artifacts.apis.io/gotrade/integrations/gotrade-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gotrade-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gotrade/vendors/gotrade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotrade-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.heygotrade.com/
- group: auth
  href: https://artifacts.apis.io/gotrade/security/gotrade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gotrade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gotrade/security/gotrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotrade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heygotrade.com/
- group: operate
  title: ''
  type: Support
  url: https://help.heygotrade.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heygotrade.com/en/fee/
- group: company
  title: ''
  type: Blog
  url: https://www.heygotrade.com/en/learn/
- group: company
  title: ''
  type: News
  url: https://www.heygotrade.com/en/news/
- group: start
  title: ''
  type: Login
  url: https://ultra.heygotrade.com/
- group: auth
  title: ''
  type: Security
  url: https://www.heygotrade.com/security/
- group: commercial
  title: ''
  type: Legal
  url: https://www.heygotrade.com/legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heygotrade.com/legal/terms-and-conditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heygotrade.com/legal/privacy-policy-en.pdf
- group: company
  title: ''
  type: Twitter
  url: https://x.com/realheygotrade
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heygotrade
coverage:
  checked: '2026-12-16'
  detail: Gotrade's API Access Risk Disclosure PDF (October 2026) confirms account holders can create API Keys that place live orders, but no API reference, base URL or OpenAPI/AsyncAPI contract is published on heygotrade.com, its /developers and /api paths 404, and its Intercom help center (317 pages in llms.txt) has no API article.
  evidence:
  - status: 200
    url: https://www.heygotrade.com/legal/gotrade-api-access-risk-disclosure.pdf
  - status: 404
    url: https://www.heygotrade.com/developers/
  - status: 404
    url: https://www.heygotrade.com/api/
  - status: 200
    url: https://help.heygotrade.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Gotrade is a mobile brokerage, operated by Gotrade Securities Inc., that lets retail investors in over 150 countries buy and sell fractional shares of US stocks and ETFs starting from $1, through iOS and Android apps and a web trading app at ultra.heygotrade.com. Gotrade Securities Inc. is licensed as a Labuan Securities Licensee under the Labuan Financial Services and Securities Act; its site is published in English and Indonesian and carries investor-education content and US market news. Backed by Y Combinator.
image: https://www.heygotrade.com/images/open-graph/gtg.png
layout: provider
modified: '2026-12-16'
name: Gotrade
nav: Providers
network: true
overview: 'Gotrade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brokerage, Fintech, Investing, and Stock Trading.


  Gotrade''s developer surface includes authentication, documentation, support, pricing, engineering blog, product news, legal docs, and 19 more developer resources.'
plans:
- name: Gotrade Plans Pricing
  plan_count: 1
  slug: gotrade-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Gotrade Rate Limits
  slug: gotrade-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 20.6
      score: 33.3
      weight: 0.15
    base: 26.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.6
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gotrade Authentication
  slug: gotrade-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gotrade Domain Security
  slug: gotrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gotrade Vulnerability Disclosure
  slug: gotrade-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gotrade
tags:
- Company
- Brokerage
- Fintech
- Investing
- Stock Trading
- Fractional Shares
- US Stocks
website: https://www.heygotrade.com/
---
