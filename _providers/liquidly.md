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
  url: https://www.liquidly.com/
- group: start
  title: ''
  type: Login
  url: https://demo.liquidly.com/Account/Login
- group: operate
  title: ''
  type: Support
  url: https://www.liquidly.com/Contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquidly.com/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquidly.com/Privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.liquidly.com/Legal
- group: design
  href: https://artifacts.apis.io/liquidly/conformance/liquidly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquidly-conformance.yml
- group: auth
  href: https://artifacts.apis.io/liquidly/security/liquidly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/liquidly/llms/liquidly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidly-llms.txt
- group: commercial
  href: https://artifacts.apis.io/liquidly/terms/liquidly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liquidly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liquidly/privacy/liquidly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquidly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liquidly/eligibility/liquidly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liquidly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liquidly/ai-preferences/liquidly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liquidly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liquidly/data-license/liquidly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liquidly-data-license.yml
created: '2026-07-17'
description: 'Liquidly (Liquidly, Inc.) is a New York based financial technology company building infrastructure for illiquid assets — a permission-based secondary marketplace that lets holders of private fund interests transact without disrupting the fund. The platform serves three sides: fund managers, who get a streamlined and centrally supervised transfer process, market data, and the flexibility to structure longer lock-up vehicles; seller investors, who get a manager-approved selling process, access to a network of prospective buyers, and standardized commercial terms; and buyer investors, who get manager-granted asset permissions, standardized diligence materials, and technology-enabled execution. Liquidly targets the secondary market for the roughly $13.1 trillion invested in private funds across buyouts, venture capital, real estate, private debt, infrastructure, and growth. Broker-dealer services are offered through Liquidly IAS, LLC, registered with FINRA and a member of SIPC.
  Liquidly is backed by Anthemis, Portage Ventures, Village Global, and AmTrust Financial. As of this enrichment pass Liquidly publishes no public API, developer portal, SDKs, or technical documentation; the product is reached through an authenticated web application.'
image: https://www.liquidly.com/img/v2/logo.svg
layout: provider
modified: '2026-07-19'
name: Liquidly
nav: Providers
network: true
overview: 'Liquidly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Private Markets, and Secondary Market.


  Liquidly''s developer surface includes support and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 20.6
      score: 21.1
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquidly/liquidly-2026-07-25T225314.png
security:
- kind: domain-security
  name: Liquidly Domain Security
  slug: liquidly-domain-security
  summary_line: TLSv1.3
slug: liquidly
tags:
- Company
- Financial Services
- Fintech
- Private Markets
- Secondary Market
- Alternative Assets
- Private Equity
- Venture Capital
- Marketplace
- Broker-Dealer
website: https://www.liquidly.com/
---
